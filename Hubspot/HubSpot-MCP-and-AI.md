# 🤖 HubSpot MCP & AI

> **🏢 AI Phoenix** — Internal Reference Documentation
> Prepared by the AI Phoenix team · 30 July 2026

*How to connect Claude — and Claude Code — to HubSpot, plus what HubSpot's own AI layer (Breeze) actually does. Companion to the [HubSpot Starterpack](./HubSpot-Starterpack.md).*

---

## 📑 Table of Contents

- [🧭 Two MCP Servers, Two Jobs](#-two-mcp-servers-two-jobs)
- [☁️ The Remote MCP Server — agent to CRM](#️-the-remote-mcp-server--agent-to-crm)
  - [Setting it up](#setting-it-up)
  - [Adding it to Claude Code](#adding-it-to-claude-code)
  - [The tool inventory](#the-tool-inventory)
  - [How the CRM tools actually behave](#how-the-crm-tools-actually-behave)
  - [`query_crm_data` — the SQL surface](#query_crm_data--the-sql-surface)
  - [Permissions decide what you can see](#permissions-decide-what-you-can-see)
  - [A working exploration order](#a-working-exploration-order)
- [💻 The Developer MCP Server — building HubSpot apps](#-the-developer-mcp-server--building-hubspot-apps)
- [⚖️ MCP or the REST API?](#️-mcp-or-the-rest-api)
- [🌬️ Breeze — HubSpot's own AI](#️-breeze--hubspots-own-ai)
- [🛡️ Things to Get Right Before Pointing an Agent at a Live CRM](#️-things-to-get-right-before-pointing-an-agent-at-a-live-crm)
- [📚 Sources](#-sources)

---

## 🧭 Two MCP Servers, Two Jobs

HubSpot ships **two** MCP servers and they are easy to confuse. They solve completely different problems.

| | **Remote MCP server** | **Developer MCP server** |
|---|---|---|
| **Endpoint** | `https://mcp.hubspot.com` | Local process, launched by the HubSpot CLI |
| **Purpose** | Let an agent read and write **CRM data** | Let an agent **build HubSpot apps and CMS assets** |
| **GA** | 13 April 2026 | 19 February 2026 |
| **Auth** | OAuth 2.0 + PKCE | Handled by the CLI (`hs` auth) |
| **Use it when** | "Which deals stalled this month?" | "Scaffold a UI extension card" |

If you want Claude to answer questions about your pipeline, you want the **remote** one. If you want Claude Code to write HubSpot app code, you want the **local developer** one. There's nothing stopping you running both.

> **MCP recap:** the Model Context Protocol is an open standard for exposing tools and data to an AI agent over a defined interface. Background in [`../Anthropic/Claude MCP Starterpack.md`](../Anthropic/Claude%20MCP%20Starterpack.md).

---

## ☁️ The Remote MCP Server — agent to CRM

**Read/write coverage:** contacts, companies, deals, tickets, line items, products, carts, orders, invoices, quotes, subscriptions, segments, and engagements (calls, emails, meetings, notes, tasks).

**Read-only:** users, teams, campaigns, landing pages, website pages, blog posts.

**Never exposed:** properties flagged as Sensitive Data, and Personal Health Information. That exclusion is enforced server-side — you cannot prompt your way past it, and you shouldn't want to.

### Setting it up

1. In HubSpot: **Development → MCP Auth Apps → Create**.
2. Set a redirect URL — `http://localhost:6274/oauth/callback/debug` works for local testing.
3. Note the **client ID**, **client secret** and **redirect URL**.
4. Give those to your MCP client. It must support **PKCE** — this is mandatory, not optional.
5. Authorise: pick the HubSpot account, review the permissions, confirm.

Scopes are derived automatically from the tools the server offers at install time plus the permissions of the authorising user — you don't enumerate them yourself. Read the consent screen properly; it is the clearest place the granted scope set is shown, and it's worth capturing for the audit trail.

**The important consequence:** the agent inherits the permissions of *the person who authorised it*. Authorise as a Super Admin and the agent can touch everything that admin can. Authorise as a scoped service user and it can't. Choose deliberately — see [Permissions decide what you can see](#permissions-decide-what-you-can-see).

### Adding it to Claude Code

```bash
claude mcp add --transport http hubspot https://mcp.hubspot.com
```

Then run `/mcp` inside Claude Code to trigger the OAuth flow and confirm the connection. `claude mcp list` shows what's registered.

Scope it to a project rather than installing it user-wide unless everyone genuinely needs CRM access from every repo.

Once connected, **run `/mcp` again and read the tool list**. Don't assume it matches any document, including this one — see below.

### The tool inventory

Tools observed on a live connection in **July 2026**:

| Tool | Does |
|------|------|
| `get_user_details` | Who the authenticated user is, what account they're in, which object types are available |
| `get_organization_details` | Portal / organisation metadata |
| `search_crm_objects` | Filtered search across CRM records, with association filters |
| `get_crm_objects` | Fetch by ID, up to 100 per request |
| `query_crm_data` | **SQL over the CRM** — filters, aggregates, grouping (see below) |
| `search_properties` | Find property definitions by keyword, or dump the full list for an object |
| `get_properties` | Full property definitions, including enumeration options |
| `search_owners` | Resolve record owners by name/email or by ID |
| `read_campaign_data` | Campaign records |
| `get_campaign_attribution_reports` | Campaign attribution reporting |
| `get_content_analytics_report` | Content / page analytics |
| `render_landing_page_ui` | Render a landing page preview |
| `tool_guidance` | Per-tool usage instructions, returned by the server itself |
| `submit_feedback` | Send feedback to HubSpot about the server |

⚠️ **The tool set is not fixed.** The connection above exposed **no write tool at all** — the `manage_crm_objects` tool described in earlier beta material was simply absent. What you get depends on the server release and on what the authorising user can do. Check `/mcp` and treat what it lists as the truth; a doc written last quarter is a hypothesis.

`tool_guidance` is worth calling early and unprompted. It's the server telling you how it wants to be used, and for `query_crm_data` it's effectively mandatory — the tool description says to call it first, and the guidance it returns carries the query examples you'd otherwise reverse-engineer by trial and error.

### How the CRM tools actually behave

The limits that matter, none of which are obvious from the tool names:

**`search_crm_objects`**
- At most **5 filter groups**, **6 filters per group**, **18 filters total**. Filters within a group are `AND`; groups are `OR` — same semantics as the REST search API.
- `limit` max **200**, default 100. Paging is an integer `offset`.
- Returns a **`total`** alongside the page. Always check it before concluding "there are only 12 of these" — you may be looking at page one.
- `associatedWith` filters find records related to specific objects ("contacts at company 123"), up to 100 object IDs per filter with the `IN` operator. It's a separate mechanism, not a pseudo-property — `associations.{objectType}` does not work as a `propertyName`.
- Free-text `query` searches a small per-object default set (contacts: `firstname`, `lastname`, `email`, `phone`, `company`). Common stop words may not be indexed — if a phrase returns nothing, drop them or switch to property filters.
- If you request a currency amount, request the matching currency-code property too (`deal_currency_code` for deals, `hs_currency` for quotes and invoices, `hs_currency_code` for commerce objects). Otherwise the figure can't be interpreted.

**`get_crm_objects`**
- 1–100 IDs per call.
- Calling it **without** a `properties` list returns the default property set. That's the fastest way to learn the shape of an object type you've never touched.

**`search_properties`**
- Up to **5 keywords** per call, and keywords should be *property-name guesses* (`assignee`, `owned_by`), not natural-language phrases.
- Omit the search terms entirely and it returns **every property for the object type**. That's your schema dump.

**`get_properties`**
- Where enumeration options live. Call it before filtering on any picklist — internal values are rarely what the UI shows.

**`search_owners`**
- Returns `ownerId` (what `hubspot_owner_id` wants), `name`, and `isActive`.
- **Owner IDs and user IDs are different numbers.** Lookups only work with owner IDs.
- `limit` max 100 with an `offset` — a portal with more than 100 seats needs paging.

### `query_crm_data` — the SQL surface

The most underrated tool on the server, and the one with no direct REST equivalent: a SQL dialect over CRM data, with aggregation. Questions that would be an export plus a spreadsheet against the REST API are one call here.

```sql
-- Monthly revenue trend
SELECT DATE_TRUNC(closedate, 'MONTH'), SUM(amount_in_home_currency)
FROM DEAL
WHERE closedate BETWEEN '2025-01-01' AND '2025-12-31'
GROUP BY DATE_TRUNC(closedate, 'MONTH')

-- Contacts at retail companies that have at least one deal
SELECT firstname, COMPANY.name
FROM CONTACT
WHERE COMPANY.industry = 'RETAIL' AND associations.DEAL IS NOT NULL
```

What it supports, and what it quietly doesn't:

| Clause | Works | Doesn't |
|---|---|---|
| `SELECT` | Internal property names; `hs_object_id` as the record ID; prefer `*_in_home_currency` for money | `DISTINCT`, `AS` aliases, `CASE WHEN`, `IF()`, string functions (`CONCAT`, `UPPER`…), `COALESCE` |
| `FROM` | Exactly **one** object type — `CONTACT`, `COMPANY`, `DEAL`, `TICKET`, … | `JOIN`, `UNION`, subqueries, CTEs |
| `WHERE` | List membership via `hs_crm_search.ilsListIds = 'LIST_ID'`; date ranges as `'2025-01-01'` **strings** | Combining list membership with aggregates or `GROUP BY` |
| `GROUP BY` | `DATE_TRUNC(prop, 'DAY'\|'WEEK'\|'MONTH'\|'QUARTER'\|'YEAR')`, `MEDIAN()` alongside the usual aggregates | `HAVING`, `COUNT(DISTINCT x)` — use `GROUP BY` + `COUNT(*)` |
| Cross-object | `OBJECT.property` in `SELECT`/`WHERE` (e.g. `COMPANY.name FROM CONTACT`), max **2** associated object types | `associations.OBJECT` anywhere except an `IS NULL` / `IS NOT NULL` existence check in `WHERE` |

Three things that catch people out:

1. **Dates are strings here, milliseconds there.** `query_crm_data` takes `'2025-01-01'`. The REST search API takes Unix **milliseconds**. Same platform, two conventions.
2. **`hs_object_id`, never `id`.** The record identifier is a property like any other.
3. **Resolve names first.** Confirm internal property names with `search_properties` and enum values with `get_properties` *before* composing the query. A query against a guessed property name fails without telling you which name was wrong.

Also note: "my deals", "my contacts" and similar first-person questions have to become an explicit `hubspot_owner_id` filter. Without one, the query silently returns the whole account.

### Permissions decide what you can see

This is the single biggest source of confusion when an object appears to be "missing".

Asking the server for the `LEAD` object's properties, on a connection whose HubSpot user lacked the leads permission, returned:

```json
{ "errorMessage": "User does not have permissions to view leads",
  "errorMetadata": { "errorType": "AUTHORIZATION_ERROR" } }
```

That's a **permissions** error, not an unsupported-object error — and the distinction matters, because the fix is a change to the HubSpot seat, not a change to your code. Before concluding the server doesn't support an object, check what the authorising user can actually see in the UI.

Two practical consequences:

- **Keep a service key alongside the MCP connection.** A REST call with its own scopes will happily reach objects the MCP seat cannot. When exploration hits an `AUTHORIZATION_ERROR`, that's the fallback — not a dead end. In practice this is a good default setup anyway: MCP for questions, service key for anything the seat can't see or that needs to be reproducible.
- **Schema *editing* is gated separately again.** Creating a property in the UI needs the **"Edit property settings"** permission, which plenty of otherwise-capable seats don't carry, and no MCP tool routes around it. Via the API it needs a `crm.schemas.*.write` scope on the key. Having one does not give you the other.

### A working exploration order

For a portal you've never seen, this gets you oriented in about five calls:

1. **`get_user_details`** — who am I, and which object types exist here?
2. **`search_properties`** with no keywords — full schema dump for the object you care about.
3. **`get_properties`** — enumeration options for the handful of fields you'll actually filter on.
4. **`search_crm_objects`** with `limit: 3` and no `properties` — what do real records look like, as opposed to what the schema claims?
5. **`query_crm_data`** — now that the names are confirmed, ask the actual question.

Steps 2 and 4 disagree more often than you'd expect. The schema is what someone intended; the records are what the business does.

---

## 💻 The Developer MCP Server — building HubSpot apps

This one runs locally and gives an agentic editor real knowledge of the HubSpot developer platform: project scaffolding, component config, CMS assets. It works with **Claude Code, VS Code, Cursor, OpenAI Codex, Gemini CLI** and other MCP-compatible tools.

```bash
npm install -g @hubspot/cli
hs init                # authenticate
hs mcp setup           # select your agentic tool and write its MCP config
```

Requires developer platform **v2025.2 or later** — on 2025.1 or older, upgrade the project first (and note 2025.1 loses support on **1 August 2026**).

What it's genuinely good for: generating correct `*-hsmeta.json` component config from a description, scaffolding App Cards and serverless functions with the current 2026.03 layout, and answering "how is this configured now" without you reading three doc pages. Which matters, because the config format changed in 2026.03 and a model working from memory will confidently produce the old shape.

---

## ⚖️ MCP or the REST API?

They aren't competitors. Different tools for different jobs.

| | **MCP** | **REST API / SDK** |
|---|---|---|
| Best for | Exploratory questions, ad-hoc analysis, agent workflows | Production integrations, scheduled syncs, anything deterministic |
| Access pattern | Natural language, model decides the calls | You decide the calls |
| Predictability | Varies by phrasing | Exact |
| Auditability | Harder — the model chose the actions | Straightforward |
| Throughput | Modest | Batch endpoints, 100 records/call |
| Aggregation | `query_crm_data` does `SUM` / `GROUP BY` server-side | Fetch and aggregate yourself |
| Object reach | Bounded by the authorising user's permissions | Bounded by the key's scopes |

**Rule of thumb:** if it runs on a cron and nobody reads the output, use the API. If a human is in the loop asking questions, use MCP.

Do not build a nightly data sync out of MCP tool calls. It'll be slower, less predictable and harder to debug than fifteen lines against the batch endpoints.

The genuinely good pattern is **both, at different phases of the same project**: MCP to explore the portal and settle the design — what properties exist, who the owners are, what the data actually looks like — then a service key and the REST API for the thing that runs in production. Discovery wants flexibility; production wants determinism.

---

## 🌬️ Breeze — HubSpot's own AI

Breeze is HubSpot's native AI layer, sold as part of the platform rather than as a developer product. Three pillars:

**Breeze Assistant** *(renamed from Breeze Copilot at INBOUND 2025)* — the in-app copilot. Answers questions grounded in CRM data, drafts on-brand content, summarises deals and tickets, researches contacts, suggests next steps, and can write back to records.

**Breeze Agents** — autonomous agents that run in the background, monitor data and take multi-step actions. As of early 2026 there are four supported "Core Agents", including the Customer Agent (support deflection), Prospecting Agent (outbound research and sequencing) and Content Agent.

**Breeze Intelligence** — data enrichment: filling in firmographic gaps on contacts and companies, buyer intent signals, form shortening.

### Where Breeze fits against what we build

Breeze is closed — it runs HubSpot's models on HubSpot's terms, inside HubSpot's UI. It's a good answer for standard CRM chores where nobody wants to own code.

It is **not** the answer when we need our own prompts, our own model choice, our own evaluation, or logic that spans HubSpot *and* other systems. That's what the MCP server and the REST API are for — Claude in the driving seat, HubSpot as one of several tools it can reach.

Pricing sits on top of the Hub subscriptions and changes regularly; check with HubSpot directly rather than trusting a number in a doc.

---

## 🛡️ Things to Get Right Before Pointing an Agent at a Live CRM

1. **Start read-only.** Authorise the MCP connection as a user with read scopes, watch what the agent actually does for a week, then decide about writes. A connection with no write tool at all is a perfectly good place to begin.
2. **The authorising user is the blast radius.** Not the agent, not the prompt — the human whose permissions it borrowed.
3. **Sensitive data is excluded by the server, not by your prompt.** Don't rely on instructions to keep an agent away from data; rely on scopes.
4. **CRM writes are visible to the whole business.** A mangled `dealstage` shows up in someone's forecast within minutes. Have the agent propose, and a human confirm, until trust is earned.
5. **Never let an agent call a destructive tool speculatively.** Delete, archive, merge and batch-update are not exploration. If a tool offers one, require explicit human sign-off for that specific action, every time — approval of something similar earlier does not carry over.
6. **Search lags writes.** An agent that creates a record then searches for it will report failure. Fetch by returned ID instead.
7. **Rate limits still apply.** MCP calls consume the same account quota as everything else.
8. **Check `total`, not the page.** An agent reporting "there are 12 matching contacts" off a single page is confidently wrong. The count is in the response — make sure it gets used.
9. **Log it.** Keep a record of what the agent changed — HubSpot's record history helps, but your own audit trail is better.

---

## 📚 Sources

- [HubSpot MCP Server](https://developers.hubspot.com/ai-tools/mcp) — overview of both servers
- [Integrate AI tools with the remote HubSpot MCP server](https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server)
- [Developer MCP server (local) now in GA](https://developers.hubspot.com/changelog/hubspot-developer-mcp-server-for-app-and-cms-development-now-in-ga) — 19 February 2026
- [The HubSpot MCP Server — Public Beta announcement](https://developers.hubspot.com/changelog/mcp-server-beta)
- [Spring 2026 Spotlight](https://developers.hubspot.com/changelog/spring-2026-spotlight)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- The tool inventory, limits and error behaviour above were observed directly against a live portal in July 2026. The server's own `tool_guidance` responses are the most current reference.

---

*Last updated: 30 July 2026. MCP tool lists change between releases — run `/mcp` in Claude Code and call `tool_guidance` to see what the server actually offers today.*
