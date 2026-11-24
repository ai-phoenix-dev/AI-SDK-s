# Anthropic Platform Data and Admin API Guide

*A practical reference for getting usage, cost and member data out of the Anthropic platform. Covers the two separate systems Anthropic runs, what the Console Admin API exposes, what is gated behind Enterprise, and how to fall back on the Analytics CSV exports when the API cannot reach the data you need. Written for anyone building an internal AI-operations dashboard, a chargeback model, or an adoption report.*

**Last updated:** 10 August 2026

---

## Table of Contents

- [Why This Is Harder Than It Looks](#why-this-is-harder-than-it-looks)
- [The Two Systems](#the-two-systems)
- [Getting an Admin Key](#getting-an-admin-key)
- [What the Console Admin API Gives You](#what-the-console-admin-api-gives-you)
- [What Is Gated Behind Enterprise](#what-is-gated-behind-enterprise)
- [The CSV Exports: The Team Plan's Real Data Source](#the-csv-exports-the-team-plans-real-data-source)
- [Which Exports Are Actually Worth Keeping](#which-exports-are-actually-worth-keeping)
- [Traps When Parsing the Exports](#traps-when-parsing-the-exports)
- [Data That Exists Only in the UI](#data-that-exists-only-in-the-ui)
- [Navigation Reference](#navigation-reference)
- [Field Maps](#field-maps)
- [Building a Probe Script](#building-a-probe-script)
- [Choosing a Collection Strategy](#choosing-a-collection-strategy)
- [Coverage Summary](#coverage-summary)

---

## Why This Is Harder Than It Looks

The obvious assumption — "Anthropic has an admin API, so I can pull our usage from it" — is only half true, and the half that is false is the half most dashboards need.

Anthropic runs **two separate systems**. They share a `/v1/organizations/` URL prefix, which makes them look like one API, but the data behind that prefix depends entirely on which key you authenticate with and which plan you are on. Get this wrong and you will build a dashboard that confidently reports near-zero usage for an organisation that is spending thousands a month, because you queried the wrong system.

The second surprise is plan gating. A large share of the per-user analytics endpoints exist, are documented, and return **403 or 404 on a Team plan**. They are Enterprise features. On Team, the richest data is not in the API at all — it is in the CSV exports behind the Analytics dashboard.

> 💡 **The short version.** On Enterprise, build against the API. On Team, build against the CSV exports and use the Console Admin API only for the API-key side of the house.

---

## The Two Systems

### System 1 — Claude Console (the platform side)

| | |
|---|---|
| **URL** | `platform.claude.com` (also `console.anthropic.com`) |
| **Governs** | API keys, workspaces, programmatic API usage, pay-per-token billing |
| **Key type** | `sk-ant-admin01-...`, created at Console → Settings → Admin Keys |
| **Who can create one** | Any org member with the `admin` role |
| **Members visible** | Only users explicitly added to the **API organisation** |

### System 2 — claude.ai Team/Enterprise (the subscription side)

| | |
|---|---|
| **URL** | `claude.ai` |
| **Governs** | Seats, claude.ai chat usage, Claude Code on subscription, Cowork, Claude Design, Office Agents, Claude in Chrome, Claude Tag, Research |
| **Key type** | Created at claude.ai → Organisation settings → API. The **Compliance Access Key** (`sk-ant-api01-…`) unlocks the full Compliance API; an **Analytics API key** from the same screen serves the Enterprise Analytics API. Created by a primary owner or an organisation owner |
| **Team plan limitation** | There is no API section in Organisation settings at all |
| **Members visible** | The full seat roster with roles and tiers |

### The trap: the two member lists are different

This is the single most common modelling error. The Console organisation contains only the people who were explicitly added to it — typically a couple of engineers who needed API keys. The claude.ai organisation contains everyone with a seat.

So `/v1/organizations/users` might return **2 people** for a company whose claude.ai roster shows **30**. Both numbers are correct; they are counting different things. If your dashboard treats the Console list as "our users", it will under-report by an order of magnitude.

⚠️ **Corollary for Claude Code.** If your developers run Claude Code on personal Max or team subscriptions rather than through an API key, their usage is invisible to the Console Admin API. `/v1/organizations/usage_report/claude_code` will return empty and nothing is broken — the traffic simply never touched an API key. That usage shows up on the subscription side, in the CSV exports.

---

## Getting an Admin Key

1. Sign in at `platform.claude.com` with an account holding the `admin` role in the API organisation.
2. Go to **Settings → Admin Keys**.
3. Create a key. It is shown once — store it immediately.
4. Put it in your environment, never in source control:

```bash
# .env  (git-ignored)
ANTHROPIC_ADMIN_KEY=sk-ant-admin01-...
```

Calls use the same header shape as the Messages API, with the admin key in `x-api-key`:

```bash
curl "https://api.anthropic.com/v1/organizations/me" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2023-06-01"
```

🚨 **An admin key is not a normal API key.** It can enumerate members, keys and spend across the whole organisation. Treat it as a privileged credential: no committing, no sharing in chat, no baking into a container image, and rotate it when anyone with access leaves.

---

## What the Console Admin API Gives You

Everything below works with a Console Admin key on a Team plan. All of it covers **API-side usage only** — traffic that authenticated with an API key.

### Organisation and members

| Endpoint | Method | Returns |
|---|---|---|
| `/v1/organizations/me` | GET | `id`, `name`, `type` |
| `/v1/organizations/users` | GET | `id`, `email`, `name`, `role`, `added_at` — **API-org members only** |
| `/v1/organizations/invites` | GET | `id`, `email`, `role`, `status`, `invited_at`, `expires_at`, `accepted_at` |

### Workspaces

| Endpoint | Method | Returns |
|---|---|---|
| `/v1/organizations/workspaces` | GET | `id`, `name`, `created_at`, `data_residency`, `display_color`, `inference_data_retention` |
| `/v1/organizations/workspaces/{workspace_id}/members` | GET | `user_id`, `workspace_id`, `workspace_role` |

Workspace IDs look like `wrkspc_01XXXXXXXXXXXXXXXXXXXXXX`. Workspaces are the natural unit for per-team chargeback on the API side — give each team its own workspace and its own keys, and the usage and cost reports will split cleanly along that boundary without any further tagging.

### API keys

| Endpoint | Method | Returns |
|---|---|---|
| `/v1/organizations/api_keys` | GET | `id`, `name`, `created_at`, `created_by`, `status`, `partial_key_hint`, `workspace_id`, `expires_at` |

Useful beyond inventory: `created_by` plus `status` gives you an orphaned-key audit — keys created by people who have since left, or keys with no usage in the last 90 days.

### Usage report

| Endpoint | Group by | Bucket widths |
|---|---|---|
| `/v1/organizations/usage_report/messages` | `model`, `api_key_id`, `workspace_id`, `service_tier`, `context_window`, `inference_geo` | `1h`, `1d` |

Fields per result:

```
uncached_input_tokens                     → input tokens not served from cache
output_tokens                             → completion tokens
cache_read_input_tokens                   → tokens read from prompt cache
cache_creation.ephemeral_5m_input_tokens  → 5-minute cache write tokens
cache_creation.ephemeral_1h_input_tokens  → 1-hour cache write tokens
server_tool_use.web_search_requests       → web search invocations
model | api_key_id | workspace_id | service_tier | context_window | inference_geo
```

**Multi-dimension grouping is supported** — you can group by model *and* workspace *and* API key in one call, which is what makes cross-referenced analysis possible without stitching several queries together client-side.

⚠️ **`request_count` may return 0.** This has been observed on the Team plan. Do not build a "requests per day" tile on it without checking that your own organisation returns a non-zero value first. Token counts are reliable; the request counter may not be.

### Cost report

| Endpoint | Returns |
|---|---|
| `/v1/organizations/cost_report` | `amount` (USD), `cost_type`, `currency`, `description`, `model`, `token_type`, `workspace_id` |

This is API spend only. On an organisation where most work happens on subscription products, this figure can be a rounding error next to the real bill — a few dollars against a five-figure subscription spend. Label it clearly in any dashboard so nobody reads it as total cost.

### Rate limits

| Endpoint | Description |
|---|---|
| `/v1/organizations/rate_limits` | Org-level limits by model group |
| `/v1/organizations/rate_limits?workspace_id={workspace_id}` | Workspace-level overrides |

### Claude Code analytics (API-side)

| Endpoint | Description |
|---|---|
| `/v1/organizations/usage_report/claude_code` | Daily Claude Code metrics per user |

Returns data only for Claude Code sessions authenticated with an API key. Subscription-authenticated sessions do not appear here — see the trap noted above.

---

## What Is Gated Behind Enterprise

These endpoints return **403 or 404** on a Team plan. They exist; you simply cannot reach them.

| Endpoint | What it would provide |
|---|---|
| `/v1/organizations/analytics/user_activity` | Per-user daily activity |
| `/v1/organizations/analytics/activity_summary` | Aggregated activity metrics |
| `/v1/organizations/analytics/user_cost_report` | Per-user cost breakdown |
| `/v1/organizations/analytics/projects` | Project-level analytics |
| `/v1/organizations/analytics/skills` | Skills usage analytics |
| `/v1/organizations/analytics/connectors` | Connector usage analytics |
| `/v1/organizations/compliance/*` | Activity feed, content, org data |
| `/v1/organizations/spend_limits` | Per-member spend limits |
| `/v1/organizations/admin_api_keys` | Admin key management |
| `/v1/organizations/service_accounts` | Service account management |
| `/v1/organizations/federation_*` | SSO and federation management |

### What upgrading unlocks

- Full member management API — list, invite, remove, change roles
- Groups and role-based access control, plus custom roles
- Spend Limits API — read *and set* per-user limits programmatically
- Enterprise Analytics API — per-user daily activity, engagement, adoption, cost
- Compliance API — full audit trail, conversation content, activity feed
- Scoped admin keys with granular permissions

> 💡 **The honest build-vs-upgrade test.** If you only need monthly aggregates, the CSV exports get you there and the engineering is a day's work. If you need per-user daily granularity, real-time figures, or an audit trail, you are rebuilding an Enterprise feature out of manually downloaded spreadsheets — price the upgrade before you price the build. Anthropic does not publish Enterprise pricing; it is a sales conversation.

---

## The CSV Exports: The Team Plan's Real Data Source

On a Team plan these exports are where the useful data lives. They cover **subscription-side usage** — every seat, across every product — which is precisely the part the Console Admin API cannot see.

All are manual downloads from the claude.ai Analytics dashboard. There is no export API on Team, so automation means either a scheduled human task or a headless browser job.

### Members export (basic)

- **Where:** claude.ai → Organisation settings → Members → Export CSV
- **Filename:** `members-{org_uuid}-{date}.csv`
- **Fields:** 5

| Field | Values |
|---|---|
| Name | Display name |
| Email | Login email |
| Role | `Primary Owner` \| `Owner` \| `Membership Admin` \| `User` |
| Status | Account status, e.g. `Active` |
| Seat Tier | `Premium` \| `Standard` |

Seat tier is what drives fixed monthly cost. Multiply each tier count by its current per-seat rate from Anthropic's pricing page — the rates change, so read them at build time rather than hard-coding them.

### Members analytics export (the best single file)

- **Where:** claude.ai → Analytics → Chat (or Cowork) → any "Top members by…" card → **See all** → Download
- **Filename:** `members-analytics-{org_uuid}-{start_date}-to-{end_date}.csv`
- **Date filter:** adjustable range
- **Fields:** 17

| Field | Type | Description |
|---|---|---|
| Name | string | Display name |
| Email | string | Login email |
| Role | string | Org role |
| Seat Tier | string | `Premium` or `Standard` |
| Last Active | date | Most recent activity — empty string if never active |
| Days Active | int | Active days in the period |
| Chats | int | Chat conversations |
| Messages | int | Total messages sent |
| Projects Created | int | Projects created in period |
| Projects Used | int | Projects used in period |
| Pull Requests | int | PRs via Claude Code |
| Code sessions | int | Claude Code sessions |
| File Edits | int | Files edited via Claude Code |
| Cowork Sessions | int | Cowork sessions started |
| Cowork Messages | int | Messages in Cowork |
| Artifacts Created | int | Artifacts generated |
| Estimated Spend (USD) | float | Estimated spend for the period |

**Why this one matters.** It is the closest thing to a per-user dashboard summary available without Enterprise: identity, activity across every product, productivity signals, and a cost estimate, in one file with a configurable date range. If you build only one panel, build it on this.

⚠️ **The same file is offered from four places.** "Top members by chats", "by project usage", "by artifacts created" and "by Cowork sessions" all download the identical schema and identical data — **only the sort order differs**. Your browser will name them `… (1).csv`, `… (2).csv`, `… (3).csv`. Download one; make your parser reject the rest as duplicates.

### Spend report (the richest dataset)

- **Where:** claude.ai → Analytics → Overview → "How much is Claude costing?" → Export spend report → pick a UTC date range
- **Filename:** `spend-report-{org_uuid}-{start_date}-to-{end_date}.csv`
- **Grain:** one row per user × product × model

| Field | Type | Description |
|---|---|---|
| `user_email` | string | Member's email |
| `account_uuid` | uuid | Account identifier |
| `user_id` | string | Anthropic user ID, `user_XXXXXXXXXXXXXXXXXXXXXX` |
| `product` | string | Claude product used |
| `model` | string | Model identifier |
| `total_requests` | int | Requests made |
| `total_prompt_tokens` | int | All input tokens (uncached + cached) |
| `total_completion_tokens` | int | Output tokens |
| `total_uncached_input_tokens` | int | Input tokens not from cache |
| `total_cache_read_tokens` | int | Tokens served from prompt cache |
| `total_cache_write_5m_tokens` | int | Tokens written to 5-minute cache |
| `total_cache_write_1h_tokens` | int | Tokens written to 1-hour cache |
| `total_web_search_count` | int | Web searches performed |
| `total_net_spend_usd` | float | Charged amount, after subscription allowance |
| `total_gross_spend_usd` | float | Full calculated cost, before allowance |
| `slack_channel_id` | string | Populated for Claude Tag usage only |

**Products that can appear:** Chat, Claude Code, Cowork, Claude Design, Office Agents, Research, Claude in Chrome. Note the export dialog's own warning that some products now appear as their own line items rather than being grouped under Claude Code and Chat — if you have historical files, the product breakdown is not comparable across that change.

**Models that can appear:** whatever your organisation actually used in the window, across the Claude families. Do not hard-code a model list; derive it from the data, or a new release will silently fall out of your charts.

The net-vs-gross split is the useful one for chargeback. Gross is what the usage would have cost at list price; net is what you were actually billed after the subscription allowance absorbed part of it. Show gross to make the case for the subscription, net to reconcile against the invoice.

### Spend forecast

- **Filename:** `analytics-spend-forecast.csv`

| Field | Type | Description |
|---|---|---|
| `product` | string | Product category |
| `period_to_date_usd` | float | Spend so far this period |
| `projected_month_end_usd` | float | Estimated month-end spend |

Frequently just one aggregate line under an opaque category. Low value; check yours before wiring it in.

### Claude Code usage report

- **Where:** claude.ai → Analytics → Claude Code → **Usage** tab → Download CSV
- **Filename:** `claude-code-usage-{start}-to-{end}-{timestamp}.csv`
- **Format:** **multi-section CSV, not a flat table** — your parser must handle section breaks

| Section | Columns |
|---|---|
| Period header | organisation id, start date, end date |
| Usage overview | `skills_in_use`, `known_mcp_servers` |
| Top skills | `name`, `users`, `invocations`, `trend` (daily sparkline, semicolon-delimited) |
| Top MCP servers | `name`, `server_type` (`sdk`/`http`), `users`, `invocations` |
| Tool usage | `tool_name`, `invocations`, `success_count`, `error_count` |
| Feature adoption | `name`, `users`, `pct_of_active`, `total_active_users` |

Features tracked under adoption: MCP servers, Plugins, Skills, Sub-agents, Claude Code on the Web, Plan mode, Hooks. This is the best available answer to "is anyone actually using the extensibility features we rolled out?", and the tool `error_count` column is an underrated signal — a tool with a high error rate usually means a misconfigured MCP server rather than a struggling user.

### Claude Code PR attribution

- **Where:** claude.ai → Analytics → Claude Code → **Productivity** tab → leaderboard → Export all users
- **Filename:** `claude_code_pr_attribution_{start}_to_{end}.csv`

| Field | Type | Description |
|---|---|---|
| User | string | **GitHub username** |
| Lines with CC | int | Lines written with Claude Code assistance |
| Total Lines | int | Total lines in PRs |
| PRs with CC | int | PRs that involved Claude Code |
| Total PRs | int | Total PRs submitted |

⚠️ **Keyed on GitHub username, not email.** It will not join to any other export without a manually maintained GitHub-username-to-email mapping. Check whether the "with CC" columns are actually populated for your organisation before investing in that mapping — if attribution is not wired up, they will all be zero, and the members-analytics export already gives you PRs per person keyed on email.

---

## Which Exports Are Actually Worth Keeping

Six exports are available. Most pipelines only need three.

| File | Verdict | Why |
|---|---|---|
| `members-analytics-…` (any **one** copy) | ✅ **Keep** | The dashboard file — roster, role, seat tier, last active, activity per product, estimated spend. The only per-person tier source on a Team plan. |
| `spend-report-…` | ✅ **Keep** | The depth file — per person × product × model, full token breakdown, net and gross USD. Also retains ex-members the roster has dropped. |
| `claude-code-usage-…` | ✅ **Keep** (optional) | Skills, MCP servers, tool success/error rates, feature adoption. Good for drill-down; secondary to the two above. |
| `members-…` (basic) | ➖ Redundant | Every field except `Status` is already in members-analytics. |
| `claude_code_pr_attribution_…` | ❌ **Drop** unless attribution is confirmed working | Joins to nothing without a GitHub mapping, and the CC columns are often all zero. |
| `analytics-spend-forecast.csv` | ❌ **Drop** | Usually one aggregate line under an opaque category. |

---

## Traps When Parsing the Exports

These are the things that will break a naive importer. Handle them **in the parser** — do not hand-edit the downloaded files, or your pipeline stops being reproducible.

1. **The two spend figures disagree by design.** Members-analytics "Estimated Spend" is a rolling window; the spend report's net USD is a calendar month. For the same person in the same batch they can differ substantially. **Never reconcile them.** Show each with its own window labelled, or pick one and drop the other.

2. **Every file carries its own period.** A single download session can easily yield a calendar-month file, a rolling-30-day file, and a custom-range file. Track the period **per file**, never per upload batch.

3. **Members-analytics and the spend report contain no dates in their content.** The window exists only in the download filename. **Keep the original filenames.** A renamed file will import fine and report no period at all — a silent, expensive failure.

4. **UTF-8 BOM** appears on some files. Open with `encoding="utf-8-sig"` or your first column header will come through with a stray prefix and every lookup on it will miss.

5. **Trailing whitespace in name fields.** Strip on read, or `"Jane Doe "` and `"Jane Doe"` become two people.

6. **Quoted thousands separators.** Numeric columns can arrive as `"5,492"`. Strip commas before casting or the row fails to parse.

7. **Non-person rows.** The spend report can contain an `(org service usage)` pseudo-row that is not a member. Filter it out of per-person aggregates or it will show up as your top consumer.

8. **Ex-members persist in the spend report** but not in the roster. This is a feature — it is how you account for spend by people who have since left — but any join from spend to roster must be a left join with an "unknown member" bucket, not an inner join that silently drops the rows.

9. **Field-name spelling.** Prose in this guide uses British spelling; **CSV headers and API fields use American spelling** (`organization_id`, `/v1/organizations/`). Key your parser on the literal header text, not the spelling used in documentation.

---

## Data That Exists Only in the UI

The Usage page at `claude.ai/admin-settings/usage` shows figures that appear in no export and no API on a Team plan.

| Data point | In an export? |
|---|---|
| Total month-to-date org spend | Partially — spend report has USD |
| Monthly spend limit | ❌ No |
| Current balance | ❌ No |
| Billing cycle reset date | ❌ No |
| Auto-reload status | ❌ No |
| Per-seat price by tier | ❌ No |
| Seat counts by tier | Derivable from members CSV |
| **Per-user custom spend limits** | ❌ No |
| Per-user MTD spend in billing currency | ❌ No — spend report is USD totals |
| Services list with per-service spend and limits | ❌ No |

Per-user spend limits are the painful gap: they are a real governance control, they are set in the UI, and on Team there is no way to read them programmatically. Either screenshot them into a quarterly review, maintain them by hand in your own config, or treat it as an argument for Enterprise.

Note also the **currency split**: the Usage page bills in your local currency while the spend report is in USD. Do not add them together.

---

## Navigation Reference

### Finding the admin areas

The organisation menus are behind the **logo/avatar at the bottom-left** of the claude.ai sidebar. Make sure you are on the team plan and not a personal plan — the switcher is at the top of that popup, and everything below is scoped to whichever is selected.

### Organisation settings — `claude.ai/admin-settings/…`

| Section | Path |
|---|---|
| Notifications | `/admin-settings/notifications` |
| Organisation and access | `/admin-settings/organization` |
| Billing | `/admin-settings/billing` |
| **Usage** — spend limits, MTD, seat config | `/admin-settings/usage` |
| Data and privacy | `/admin-settings/data-privacy-controls` |
| Capabilities | `/admin-settings/capabilities` |
| Cloud environments | `/admin-settings/cloud-environments` |
| **Members** — CSV export lives here | `/admin-settings/members` |
| Claude Code | `/admin-settings/claude-code` |
| Claude in Chrome | `/admin-settings/browser-extension` |
| Claude Tag | `/admin-settings/claude-tag` |
| Cowork | `/admin-settings/cowork` |
| Claude Design | `/admin-settings/claude-design` |
| Office Agents | `/admin-settings/office-agents` |
| Claude Science | `/admin-settings/claude-science` |
| Plugins | `/admin-settings/plugins` |
| Connectors | `/admin-settings/connectors` |
| Skills | `/admin-settings/skills` |
| GitHub | `/admin-settings/github` |
| Directory | `/admin-settings/directory/submissions` |
| API access | `/admin-settings/api-access` — **Enterprise only** |

### Analytics — `claude.ai/analytics/…`

| Page | Path | Exports available |
|---|---|---|
| Overview | `/analytics/overview` | Spend report |
| Chat | `/analytics/usage` | Members analytics (×3 cards, identical data) |
| Claude Code | `/analytics/claude-code` | PR attribution (Productivity tab), usage CSV (Usage tab) |
| Claude Design | `/analytics/claude-design` | Check — may be visual only |
| Cowork | `/analytics/cowork` | Members analytics (same file again) |
| Claude Tag | `/analytics/claude-tag` | Check — may be visual only |
| Code Review | `/analytics/code-review` | Check — may be visual only |

The Claude Code page has three tabs — **Productivity**, **Usage**, **Value** — plus a month-range filter. The Value tab is typically visual only. "Projects" on the Chat page opens a "See all" popup with **no download button**, unlike the member cards next to it.

### Console — `platform.claude.com`

| Purpose | Path |
|---|---|
| Create admin keys | `/settings/admin-keys` |
| Organisation and API-side members | `/settings/organization` |
| Workspaces | Workspaces section |

---

## Field Maps

### Spend report

```
user_email                    → string  — "alice@example.com"
account_uuid                  → uuid    — "00000000-0000-0000-0000-000000000000"
user_id                       → string  — "user_XXXXXXXXXXXXXXXXXXXXXX"
product                       → string  — "Chat" | "Claude Code" | "Cowork" | "Claude Design"
                                          | "Office Agents" | "Research" | "Claude in Chrome"
model                         → string  — a Claude model id; derive, do not hard-code
total_requests                → integer
total_prompt_tokens           → integer — all input tokens (uncached + cached)
total_completion_tokens       → integer — output tokens
total_uncached_input_tokens   → integer
total_cache_read_tokens       → integer
total_cache_write_5m_tokens   → integer
total_cache_write_1h_tokens   → integer
total_web_search_count        → integer
total_net_spend_usd           → float   — charged, after allowance
total_gross_spend_usd         → float   — list price, before allowance
slack_channel_id              → string  — Claude Tag usage only
```

### Members export (basic)

```
Name       → string
Email      → string
Role       → string — "Primary Owner" | "Owner" | "Membership Admin" | "User"
Status     → string — e.g. "Active"
Seat Tier  → string — "Premium" | "Standard"
```

### Members analytics export

```
Name                  → string
Email                 → string
Role                  → string
Seat Tier             → string  — "Premium" | "Standard"
Last Active           → date    — empty string if never active
Days Active           → integer
Chats                 → integer
Messages              → integer
Projects Created      → integer
Projects Used         → integer
Pull Requests         → integer — via Claude Code
Code sessions         → integer — Claude Code sessions
File Edits            → integer
Cowork Sessions       → integer
Cowork Messages       → integer
Artifacts Created     → integer
Estimated Spend (USD) → float
```

⚠️ This export **omits the `Status` field** that the basic members export carries, and adds everything else. If you need active-vs-deactivated state, you need both files or another source.

### API usage report results

```
uncached_input_tokens                     → integer
output_tokens                             → integer
cache_read_input_tokens                   → integer
cache_creation.ephemeral_5m_input_tokens  → integer
cache_creation.ephemeral_1h_input_tokens  → integer
server_tool_use.web_search_requests       → integer
model | api_key_id | workspace_id | service_tier | context_window | inference_geo
                                          → string, present when grouped by that dimension
```

---

## Building a Probe Script

Before designing any dashboard, run a probe against your own organisation. Plan gating, empty endpoints and zeroed counters differ between organisations, and the only reliable way to know what you can actually reach is to call everything once and record the status codes.

```python
"""Probe every Anthropic Admin API endpoint and record what this org can reach."""
import os, json, requests

BASE = "https://api.anthropic.com/v1/organizations"
HEADERS = {
    "x-api-key": os.environ["ANTHROPIC_ADMIN_KEY"],
    "anthropic-version": "2023-06-01",
}

ENDPOINTS = [
    ("org info",        "/me",                          {}),
    ("api-org members", "/users",                       {}),
    ("invites",         "/invites",                     {}),
    ("workspaces",      "/workspaces",                  {}),
    ("api keys",        "/api_keys",                    {}),
    ("rate limits",     "/rate_limits",                 {}),
    ("usage by model",  "/usage_report/messages",       {"group_by[]": "model",
                                                         "bucket_width": "1d"}),
    ("cost report",     "/cost_report",                 {"bucket_width": "1d"}),
    ("claude code",     "/usage_report/claude_code",    {}),
    # Expected to fail on Team — confirm rather than assume:
    ("user activity",   "/analytics/user_activity",     {}),
    ("spend limits",    "/spend_limits",                {}),
    ("service accts",   "/service_accounts",            {}),
]

for label, path, params in ENDPOINTS:
    r = requests.get(BASE + path, headers=HEADERS, params=params, timeout=30)
    if r.ok:
        body = r.json()
        rows = len(body.get("data", [])) if isinstance(body, dict) else "-"
        print(f"✅ {label:<16} {r.status_code}  rows={rows}")
    else:
        print(f"❌ {label:<16} {r.status_code}  {r.text[:120]}")
```

Read the output for three things, not one:

- **403/404** — plan-gated. Confirms what you must work around.
- **200 with zero rows** — reachable but empty. Usually means the activity is happening on the subscription side, not through API keys. This is the finding that reshapes the architecture.
- **200 with a suspicious zero** in a specific field, such as a request counter. Reachable, populated, but one column is not measuring.

> 💡 Add the date the probe was run to its output and keep the results in version control. Plan gating and endpoint availability change; a dated probe log tells you whether a broken dashboard is your bug or a platform change.

---

## Choosing a Collection Strategy

| Source | Method | Sensible frequency | What you get |
|---|---|---|---|
| Console Admin API | Direct calls, scheduled job | Hourly or daily | API usage by model/key/workspace, API costs, rate limits, key inventory |
| Members analytics CSV | Manual or headless-browser download | Weekly | Roster, tiers, per-user activity and estimated spend |
| Spend report CSV | Manual or headless-browser download | Monthly, aligned to billing | Per-user × product × model tokens and spend |
| Claude Code usage CSV | Manual download | Monthly | Tool, skill and MCP adoption |
| Usage page figures | Manual capture | Quarterly review | Spend limits, balance, seat pricing |

**On automating the downloads.** There is no export API on Team, so automation means driving the UI with a headless browser against an authenticated session. That is legitimate for your own organisation's data, but it is fragile — dashboard markup changes without notice, and a broken scraper that fails silently is worse than a calendar reminder. Start with a scheduled manual download and an upload endpoint, and only invest in automation once the dashboard has proven it earns its keep.

**Design for the periods, not the totals.** Because each file carries its own window, the durable model is one row per (file, period, person, metric) with the period attached at import. Aggregating on read is easy; recovering a period you never stored is not.

---

## Coverage Summary

What an internal dashboard can show on a **Team plan**, using the Console Admin API plus the CSV exports:

| Capability | Source | Status |
|---|---|---|
| Full member roster with roles | Members or members-analytics CSV | ✅ |
| Seat tiers per member | Members or members-analytics CSV | ✅ |
| Fixed seat cost | Members CSV + current pricing | ✅ Calculable |
| Per-user estimated spend | Members-analytics CSV | ✅ |
| Per-user last active and days active | Members-analytics CSV | ✅ |
| Per-user activity by product | Members-analytics CSV | ✅ |
| Per-user tokens by product and model | Spend report CSV | ✅ |
| Per-user net and gross spend | Spend report CSV | ✅ |
| Cache efficiency per user or product | Spend report CSV | ✅ |
| Web search usage per user | Spend report CSV | ✅ |
| API usage by model, key and workspace | Console Admin API | ✅ |
| API cost reports | Console Admin API | ✅ |
| API key inventory and ownership | Console Admin API | ✅ |
| Rate limits, org and workspace | Console Admin API | ✅ |
| Claude Code tool, skill and MCP adoption | Claude Code usage CSV | ✅ |
| GitHub PR attribution | PR attribution CSV | ⚠️ Only if attribution is wired up |
| Per-user spend limits | Usage page | ⚠️ Manual capture only |
| Org billing balance and limits | Usage page | ⚠️ Manual capture only |
| Real-time per-user activity | Enterprise Analytics API | ❌ |
| Compliance and audit logs | Enterprise Compliance API | ❌ |
| RBAC groups and custom roles | Enterprise User Management API | ❌ |

---

## Caveats on This Guide

The endpoint paths, export schemas and plan-gating behaviour above were established by probing a live **Team plan** organisation and downloading the full export set. They reflect what that organisation could reach on the date at the top of this document.

Two things follow. First, **behaviour observed on one plan is not a documented guarantee** — verify against Anthropic's current API documentation before making a commitment to a client or building a billing-critical dependency. Second, the platform moves: products get their own line items, endpoints leave preview, dashboards get redesigned. Re-run the probe script before trusting anything here for a new build, and update the date stamp when you do.
