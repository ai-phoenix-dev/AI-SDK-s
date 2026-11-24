# Developer Package — Course 7: Administration and Measurement

*Course 7 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 10 August 2026

---

## Table of Contents

- [Lesson 7.1: The Pre-Kickoff Checklist](#lesson-71-the-pre-kickoff-checklist)
  - [The Four Steps, In Order](#the-four-steps-in-order)
  - [Step 1: Configure Identity](#step-1-configure-identity)
  - [Step 2: Seats and Spend Limits](#step-2-seats-and-spend-limits)
  - [Step 3: Deploy managed-settings.json](#step-3-deploy-managed-settingsjson)
  - [Step 4: Verify Developer Authentication](#step-4-verify-developer-authentication)
  - [The Role Matrix, Corrected](#the-role-matrix-corrected)
  - [Simulation: Pre-Kickoff Under Pressure](#simulation-pre-kickoff-under-pressure)
  - [What Lesson 7.1 Leaves Out](#what-lesson-71-leaves-out)
  - [Exam Focus: Pre-Kickoff Distinctions](#exam-focus-pre-kickoff-distinctions)
- [Lesson 7.2: Measuring Adoption and Running the Day 30 Readout](#lesson-72-measuring-adoption-and-running-the-day-30-readout)
  - [The Measurement Stack](#the-measurement-stack)
  - [The Claude Code Analytics API](#the-claude-code-analytics-api)
  - [Deploying OTel](#deploying-otel)
  - [The Four Scorecard Metrics](#the-four-scorecard-metrics)
  - [The Super-User Pattern](#the-super-user-pattern)
  - [The Day 30 Readout](#the-day-30-readout)
  - [Simulation: Day 28 Champion Readout Prep](#simulation-day-28-champion-readout-prep)
  - [The Course Artefact: Dashboard Panels](#the-course-artefact-dashboard-panels)
  - [What Lesson 7.2 Leaves Out](#what-lesson-72-leaves-out)
  - [Exam Focus: Measurement Distinctions](#exam-focus-measurement-distinctions)
- [Lesson 7.3: The Compliance API for Audit and Oversight](#lesson-73-the-compliance-api-for-audit-and-oversight)
  - [What It Captures](#what-it-captures)
  - [Who Can Actually Access It](#who-can-actually-access-it)
  - [Scopes and the Blast Radius](#scopes-and-the-blast-radius)
  - [The Four Use Cases](#the-four-use-cases)
  - [The Five-Surface Observability Stack](#the-five-surface-observability-stack)
  - [Enabling It, and Why the Date Matters](#enabling-it-and-why-the-date-matters)
  - [Simulation: Routing Compliance Asks](#simulation-routing-compliance-asks)
  - [What Lesson 7.3 Leaves Out](#what-lesson-73-leaves-out)
  - [Exam Focus: Compliance API Distinctions](#exam-focus-compliance-api-distinctions)
- [Lesson 7.5: Audit Logs and Querying](#lesson-75-audit-logs-and-querying)
  - [What Audit Logs Capture](#what-audit-logs-capture)
  - [The CSV Export Is Not an Instant Download](#the-csv-export-is-not-an-instant-download)
  - [Three Access Patterns](#three-access-patterns)
  - [The OTel Admin-Equivalent Events](#the-otel-admin-equivalent-events)
  - [Simulation: Access Pattern Decisions](#simulation-access-pattern-decisions)
  - [What Lesson 7.5 Leaves Out](#what-lesson-75-leaves-out)
  - [Exam Focus: Audit Log Distinctions](#exam-focus-audit-log-distinctions)
- [Lesson 7.6: Cost Monitoring, Attribution and Spend Controls](#lesson-76-cost-monitoring-attribution-and-spend-controls)
  - [Three Visibility Layers](#three-visibility-layers)
  - [The Cost Metric](#the-cost-metric)
  - [Attribution Attributes](#attribution-attributes)
  - [Custom Labels via OTEL_RESOURCE_ATTRIBUTES](#custom-labels-via-otel_resource_attributes)
  - [The Estimate Caveat](#the-estimate-caveat)
  - [Spend Limits: Per User, Not Per Workspace](#spend-limits-per-user-not-per-workspace)
  - [The Increase-Request Workflow](#the-increase-request-workflow)
  - [Simulation: Cost Architecture Decisions](#simulation-cost-architecture-decisions)
  - [The Completed Course Artefact](#the-completed-course-artefact)
  - [Exam Focus: Cost Distinctions](#exam-focus-cost-distinctions)
- [Course 7 Wrap-Up](#course-7-wrap-up)
- [Course 7 Progress](#course-7-progress)

---

## Lesson 7.1: The Pre-Kickoff Checklist

**Objective:** know which seat type unlocks Claude Code access, which role controls SSO and seat provisioning, and what must be configured before the first developer authenticates.

> 💡 **Framing.** These are the settings that generate escalations if they're missing on Day 1. The IT team executes most of it; **your job is to confirm the right people hold the right roles and know what's expected before kickoff week starts.** That distinction — you own the *sequencing and the role check*, they own the *clicks* — is what the whole lesson is about.

### The Four Steps, In Order

| # | Step | Who |
|---|---|---|
| 1 | Configure identity — SSO, domain capture, SCIM | Owner or Primary Owner *(see correction below)* |
| 2 | Assign seats and set spend limits | Primary Owner *(see correction below)* |
| 3 | Deploy `managed-settings.json` | **Owner or Primary Owner** |
| 4 | Verify developer authentication | The developers |

The order matters and is not arbitrary: identity must exist before seats mean anything, seats and spend must exist before a developer can make a call, and policy must land **before** developers install — because it cannot be applied retroactively.

### Step 1: Configure Identity

Set up **SAML 2.0 or OIDC** SSO and **test with a small pilot group before broad rollout**. Enable **domain capture** to route all users on the organisation's domain automatically. For larger orgs, configure **SCIM** to auto-provision from the IdP and de-provision on offboarding. JIT is simpler but offers less control.

This is Lesson 6.4 restated as a checklist item, and everything flagged there applies — most importantly that **enforcing SSO locks existing personal accounts out**, so the export-deadline communication belongs on the same 14-day timeline.

⚠️ **The course's SCIM threshold ("more than 20 developers") doesn't match Course 6.** Lesson 6.4 gave manual provisioning for pilots of **20–50**, a SCIM rollout starting at **50–100**, and a decision rule that ignores size entirely: **SCIM whenever automated deprovisioning or group sync is a requirement.** The rule is the better guide; treat "20" as a rough floor for when manual starts hurting rather than a documented threshold. Note also that **SCIM is Enterprise/Console only** — not available on Team.

### Step 2: Seats and Spend Limits

Settings → Organization → Members, and assign the appropriate seat type. On usage-based plans, set the org-level spend limit **before any developer attempts an API call**, and per-user limits if finer control is needed.

🚨 **The "$0 default" claim does not match the documented behaviour.** The course's Decision 3 rests on it: *"The default org-level spend limit for usage-based Claude Enterprise plans is $0. No API calls succeed until a limit is set. This is the most common cause of a same-day failure."*

The documented spend-limit hierarchy resolves per-user override → group → seat tier → organisation default, and states the fallback plainly:

> *"No limit anywhere = no limit. If a member has no individual limit and none of their groups have a limit, their spend isn't capped."*

That is the **opposite** of a $0 block. The guide does not state a factory default for a newly provisioned organisation, so I can't rule out a provisioning-time default that differs from the fallback rule — but the mechanism the scenario describes is contradicted by the only documented behaviour I could find.

**How to hold this:** answer the exam with the course's framing, because *"check the spend limit"* is still the right instinct for "every API call fails immediately for everyone at once" — a spend cap is one of the few controls with exactly that blast radius. But **don't tell a client their new org ships blocked at $0**, and if you're debugging a real Day 1 failure, check spend limits *alongside* seat assignment, authentication and network reachability rather than as a known default.

> 💡 **The consumption guide's own advice refines step 2:** start with **RBAC group-level limits** rather than relying on an org-level cap. That gives you per-team attribution — the chargeback pattern from Course 3 — instead of a single ceiling that tells you nothing about who consumed what.

### Step 3: Deploy managed-settings.json

The org-level policy file sits above user and project settings and cannot be overridden by individual developers. Use it to lock permissions, enforce the auth method, pin the version floor, and configure MCP allowlists. **Deploy it before developers install Claude Code.**

Everything from Lesson 6.1 applies — the delivery-mechanism choice, the no-merge rule between managed sources, and the fact that this is a client-side control rather than a security boundary.

⚠️ **"It cannot be applied retroactively to sessions already in progress" is too strong.** Server-managed settings are fetched at startup **and polled hourly during active sessions**, and *"Claude Code applies settings updates automatically without a restart"* — with advanced settings such as OpenTelemetry configuration the exception that does need one. The practical advice survives and is worth keeping: deploy before install, because a developer who starts unmanaged has already had an unpoliced session, and because the **first launch has an unenforced window** before settings load (Lesson 6.1's `forceRemoteSettingsRefresh`). The reason is *the gap before enforcement*, not an inability to update a running session.

### Step 4: Verify Developer Authentication

Developers run `claude`, select **"Claude account with subscription"**, and authenticate through Enterprise SSO. Run **`/status`** inside Claude Code to confirm the seat and auth provider are linked correctly. **A developer who previously authenticated with a personal account must run `/logout` first.**

> 💡 **The `/logout` step is the one that generates tickets**, and it connects to a trap Course 2 already flagged: **`ANTHROPIC_API_KEY` in the environment overrides subscription login when set.** So "I logged out and it still isn't using my corporate seat" usually means an environment variable, not a login problem. `/status` is the diagnostic for both — it shows the login method, the organisation, and whether an API key is in use.

Worth adding to a client runbook: `/status` also shows **which managed settings source is active**, which is how you confirm step 3 actually landed on the machine rather than assuming the MDM push worked.

### The Role Matrix, Corrected

🚨 **This is the lesson's load-bearing fact and the documentation contradicts it.** The course states:

> *"Admin can invite members and view analytics on Enterprise, but SSO, audit logs, and data retention controls require Owner or Primary Owner. Seat provisioning is Primary Owner only."*

The roles documentation says otherwise on **both** halves:

| Action | User | **Admin** | Owner | Primary Owner |
|---|---|---|---|---|
| Invite / remove members | — | ✅ | ✅ | ✅ |
| **Provision new seats** | — | ✅ | ✅ | ✅ |
| Add / modify billing methods | — | ✅ | ✅ | ✅ |
| **Manage SSO / auth** *(Enterprise)* | — | ✅ | ✅ | ✅ |
| **Request audit logs** *(Enterprise)* | — | ✅ | ✅ | ✅ |
| **Manage data retention controls** *(Enterprise)* | — | ✅ | ✅ | ✅ |
| Modify roles | — | ❌ | ✅ | ✅ |
| **View / edit managed settings** | — | ❌ | ✅ | ✅ |
| Download the audit log CSV export | — | ❌ | ✅ | ✅ |

So per the documentation, **an Admin can configure SSO and can provision seats.** Seat provisioning is *not* Primary Owner only, and SSO is *not* Owner-gated.

**But there is a genuine role gap, and it's in step 3.** Lesson 6.1 confirmed independently that server-managed settings require **Owner or Primary Owner** — *"Admin and other non-Owner roles can't view or edit managed settings."* The audit log CSV export is likewise owners-only. So Priya-as-Admin really would be blocked before kickoff — just on **deploying `managed-settings.json`**, which is step 3 of this very checklist, rather than on steps 1 and 2.

> 💡 **The right takeaway survives the wrong details.** *"Confirm the role before you build the plan"* is correct, and *"an Admin will hit a wall before kickoff"* is correct. The wall is in a different place than the course says. On a real engagement, the role question to ask Priya is: **"can you see Admin Settings → Claude Code → Managed settings?"** If that page redirects her, she needs elevating — and that is a far more precise pre-kickoff test than asking which of four labels her role carries.

⚠️ One tension I could not resolve: the roles article lists *"request audit logs"* as an Admin capability, while the Compliance API documentation says the audit log **export** *"lets owners and primary owners download a CSV."* These are plausibly two different things — asking Anthropic for logs versus the self-serve export — but don't promise a client that an Admin can pull audit data without checking their console.

### Simulation: Pre-Kickoff Under Pressure

*Fourteen days, one IT contact, four decisions.*

| # | Decision | Course's answer | Status |
|---|---|---|---|
| **1** | First call with IT — what do you confirm first? | **A** · Her role in the admin console | ✅ **Correct.** The role is the gating question. An IT contact who can't provision or configure blocks pre-kickoff regardless of how many developers are waiting. Headcount and IDE choice are planning inputs; the role is a *dependency* |
| **2** | Her role shows **Admin**. You need SSO configured and 30 seats provisioned | **B** · Both tasks are blocked, elevate the role now | ⚠️ **Contradicted.** Per the docs an Admin can do **both**. The real blocker is `managed-settings.json` (step 3), which is Owner-gated |
| **3** | Kickoff morning: every API call fails immediately | **B** · The org-level spend limit, defaults to $0 | ⚠️ **Right instinct, unverified mechanism.** A spend cap does have exactly that blast radius — but the documented fallback is *no limit*, not $0 |
| **4** | Security flags unauthorised MCP servers before the pilot expands | **B** · Configure MCP allowlists in `managed-settings.json` | ✅ **Correct**, and consistent with Lesson 6.1 |

**On Decision 1**, the reasoning generalises past this scenario: with a fixed deadline, resolve **dependencies** before **inputs**. Developer count and IDE mix change *what* you build; the role determines *whether anyone can build it*. Same discipline as Course 3's lead-time items.

**On Decision 4**, the debrief line is the transferable one: **"removing access developers already have is harder than setting limits from the start."** That is the political argument for front-loading policy, and it is why option A (document it in the onboarding guide) and option C (case-by-case approval by Priya) both fail — A is guidance rather than enforcement, which Course 4 established never satisfies a "must" requirement, and C makes one person a permanent bottleneck for a class of risk that a single setting closes. It is the same category-over-instance reasoning as Lesson 6.2's scenario.

⚠️ **On Decision 2, answer B on the exam.** The scenario is internally consistent and B is what it rewards. Just don't carry the underlying matrix into a client conversation — telling an IT lead that their Admin can't configure SSO, when the documentation says they can, is the kind of error that costs you the room on the first call.

### What Lesson 7.1 Leaves Out

**The other Day 1 failure modes.** The lesson names two — role mismatch and spend limits at zero — as the most common. From the rest of the track, the field is wider and every one of these produces "it doesn't work" on kickoff morning:

| Symptom | Cause | From |
|---|---|---|
| Auth silently uses the wrong account | `ANTHROPIC_API_KEY` set in the environment | Course 2 |
| Every request fails at the network layer | Firewall rules not raised early enough — days of lead time | Course 2 |
| TLS errors behind the corporate proxy | Corporate root CA not trusted via `NODE_EXTRA_CA_CERTS` | Course 3 |
| Policy silently absent | MDM file discarded because server-managed settings deliver keys | Lesson 6.1 |
| Sandbox silently not running | Missing Linux packages or native Windows — fails open with a warning | Lesson 6.3 |
| Project allow rules not applying | Workspace trust dialog not yet accepted | Lesson 6.2 |

**Seat types are named but not defined.** The lesson says to "assign the appropriate seat type" and the objective promises you'll know "which seat type unlocks Claude Code access", but the material never states which one that is. Confirm it in the client's console during setup rather than from memory — and note from the Course 6 work that **Premium and Standard seats carry very different costs**, so seat-type assignment is a budget decision as well as an access one.

**Nothing here is Bedrock-shaped.** The whole checklist assumes a claude.ai Enterprise deployment. On a cloud-native path much of it moves: server-managed settings become unavailable, identity enforcement shifts to cloud IAM, and spend controls live with the cloud provider. For an AWS-native client, run this checklist against **their** console as well as Anthropic's.

---

### Exam Focus: Pre-Kickoff Distinctions

- **Four steps, in this order: identity → seats and spend → managed settings → verify auth.** The ordering is examinable, not decorative.
- **Confirm the role before building the plan.** With a fixed deadline, resolve dependencies before inputs. An IT contact who can't provision blocks everything regardless of headcount.
- **Deploy `managed-settings.json` before developers install.** Policy applied after the fact leaves an unpoliced window, and removing access is harder than never granting it.
- **`/status` is the verification step**, and `/logout` is the fix for a developer previously signed in with a personal account.
- **"Every API call fails immediately, for everyone" points at an org-wide control** — spend limit, seat assignment, or auth — not at a per-developer problem like a stale version.
- **Enforcement beats documentation.** An MCP problem is solved in `managed-settings.json`, never in an onboarding guide or a manual approval queue.
- 🚨 **Client-facing:** per the documented matrix an **Admin can configure SSO and provision seats**; what an Admin *cannot* do is **view or edit managed settings**. And **don't tell a client their org ships blocked at $0** — the documented fallback is no limit at all.

---

## Lesson 7.2: Measuring Adoption and Running the Day 30 Readout

**Objective:** pull adoption data, score the deployment against four standard metrics, and run a Day 30 readout that holds up in the room.

*If you can't measure it, you can't defend it.*

### The Measurement Stack

The course presents **two** tools. There are **three**, and the one it omits is the best fit for most Day 30 readouts.

| Tool | Setup | Answers |
|---|---|---|
| **Admin Console** | None — available to Owners immediately | *"Is it working?"* |
| **Claude Code Analytics API** | An Admin API key | *"Which developer, which model, what did it cost?"* |
| **OTel pipeline** | Environment variables + a backend | *"Is it working for the business, in our own dashboards, in real time?"* |

**Admin Console** — Settings → Analytics. Daily and weekly active users, sessions per user over time, org-level spend, seat assignment and utilisation. No environment variable, no backend, no config file. Best for Day 7, 14 and 30 readouts, champion briefings, and any time you need adoption data in five minutes.

**OTel pipeline** — programmatic telemetry exported to Prometheus, Grafana or any OTLP-compatible backend. Best for engineering metrics, ROI models, and large deployments.

> 💡 **The working rule the course gives is good and worth keeping:** the Admin Console answers *"is it working?"*; the OTel pipeline answers *"is it working for the business?"* Add a third: **the Analytics API answers "who, and how much?" without asking anyone to install anything.**

🚨 **"Per-developer cost tracking requires OTel" is wrong, and it's stated three times.** It appears in the stack description, in the Admin Console bullet list, and in the scorecard's cost metric. Two other sources give per-developer cost with no pipeline at all:

1. **The Claude Code Analytics API** returns `estimated_cost.amount` per user per model per day — see below.
2. **The claude.ai analytics CSV exports** carry an "Estimated Spend (USD)" column per member, and the spend report breaks cost down per user × product × model.

This matters because it changes the Day 28 answer. A consultant who believes per-developer cost needs OTel will either skip the cost breakdown or scramble to deploy a pipeline 48 hours before a readout. Neither is necessary.

⚠️ **"Analytics Chat" is unverified.** The course describes a conversational query interface in the Admin Console surfacing the same data as the dashboard. Plausible, but I found no documentation for it. Don't promise it in a scoping call.

### The Claude Code Analytics API

🚨 **The lesson's closing data-source note asserts this doesn't exist:** *"the Anthropic Analytics API surfaces aggregate usage data for general Claude (claude.ai). For Claude Code deployments specifically, session and cost metrics come via the OTel pipeline or the Admin Console — **not the Analytics API**."*

There is a dedicated **Claude Code Analytics API**, documented as providing *"more detail than the basic Analytics dashboard without the complexity of the OpenTelemetry integration"* — which is precisely the gap the lesson claims is unfillable.

```bash
curl "https://api.anthropic.com/v1/organizations/usage_report/claude_code?starting_at=2026-08-09" \
  -H "anthropic-version: 2023-06-01" \
  -H "x-api-key: $ADMIN_API_KEY"
```

**One record per user per day**, containing:

| Group | Fields |
|---|---|
| Dimensions | `date`, `actor` (email or API key name), `organization_id`, `customer_type` (`api` / `subscription`), `terminal_type` (`vscode`, `iTerm.app`, `tmux`) |
| Core metrics | `num_sessions`, `lines_of_code.added` / `.removed`, `commits_by_claude_code`, `pull_requests_by_claude_code` |
| Tool actions | accepted / rejected counts for `edit_tool`, `multi_edit_tool`, `write_tool`, `notebook_edit_tool` |
| Model breakdown | per model: `tokens.input` / `.output` / `.cache_read` / `.cache_creation`, `estimated_cost.amount` (**cents USD**) |

**It is free**, daily-aggregated with about a **1-hour delay**, and cursor-paginated (default 20 records, max 1000).

Four caveats that decide whether it fits a given engagement:

1. **Admin API key required** — not a standard API key.
2. **Claude Enterprise organisations use a different API.** *"Claude Code activity for claude.ai users is reported by the Claude Enterprise Analytics API, which uses an Analytics API key instead of an Admin API key."* Two APIs, two key types — check which shape the client is before promising a dashboard.
3. 🚨 **It only tracks Claude Code on the Claude API.** Usage through **Bedrock, Foundry, Vertex or Claude Platform on AWS is not included.** For an AWS-native client on Bedrock this API returns nothing, and the Console Usage page is the documented fallback.
4. **No real-time.** Daily aggregates only — *"for real-time monitoring, consider using the OpenTelemetry integration."*

> 💡 **Tool acceptance rate is the metric none of the three course tools surfaces, and it's the most diagnostic number available.** `accepted / (accepted + rejected)` per tool tells you whether developers *trust* the output, which is a different question from whether they're *using* it. High sessions with a low edit-acceptance rate is a deployment that looks healthy on the scorecard and isn't — exactly the failure the four metrics can't see. Worth adding to any readout you run.

### Deploying OTel

Three exporter paths. The course's first two are broadly right; the third would deploy as a no-op.

⚠️ **"Exports to console by default" is wrong.** The documented exporter values are `console`, `otlp`, `prometheus` and `none`, and **there is no default exporter**. Setting `CLAUDE_CODE_ENABLE_TELEMETRY=1` alone produces nothing. The verification step the course recommends — check that metrics appear in the terminal — therefore fails by design unless you also set the exporter explicitly:

```bash
# Console path — for verifying the pipeline works
CLAUDE_CODE_ENABLE_TELEMETRY=1
OTEL_METRICS_EXPORTER=console
```

```bash
# Prometheus path — for teams already running Grafana
CLAUDE_CODE_ENABLE_TELEMETRY=1
OTEL_METRICS_EXPORTER=prometheus
OTEL_EXPORTER_PROMETHEUS_PORT=9464
```

🚨 **The `managed-settings.json` block in the course is not a real schema.** It gives:

```json
{ "telemetry": { "enabled": true, "otlpEndpoint": "https://otel.your-backend.com" } }
```

There is no `telemetry` object, no `enabled` key and no `otlpEndpoint` key. **Telemetry is configured through the `env` block** — the same environment variables, set as strings in managed settings:

```json
{
  "env": {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
    "OTEL_METRICS_EXPORTER": "otlp",
    "OTEL_LOGS_EXPORTER": "otlp",
    "OTEL_EXPORTER_OTLP_PROTOCOL": "grpc",
    "OTEL_EXPORTER_OTLP_ENDPOINT": "http://collector.example.com:4317",
    "OTEL_EXPORTER_OTLP_HEADERS": "Authorization=Bearer example-token"
  }
}
```

The course's version is also **invalid JSON** — it carries a `//` comment, the same error class as the hook configuration in Course 5. A client who copies it gets a file that either fails to parse or silently does nothing.

Two details the course misses that are worth having:

- **`OTEL_EXPORTER_OTLP_PROTOCOL` has no default.** *"Claude Code has no default protocol, so set this or the signal-specific protocol variable for each `otlp` exporter you enable."* Omitting it is the second-most-likely reason a pipeline appears dead.
- **Managed `OTEL_EXPORTER_OTLP_*` variables displace developer-set ones** — *"Claude Code removes conflicting developer-set variables at startup."* That is the enforcement property that makes the org-wide path trustworthy, and it is a better argument for it than "consistency".

⚠️ **The metric names are missing their prefix.** Every Claude Code metric carries **`claude_code.`**:

| Course's name | Actual name |
|---|---|
| `session.count` | `claude_code.session.count` |
| `active_time.total` | `claude_code.active_time.total` |
| `lines_of_code.count` | `claude_code.lines_of_code.count` |
| `commit.count` | `claude_code.commit.count` |
| `pull_request.count` | `claude_code.pull_request.count` |
| `cost.usage` | `claude_code.cost.usage` |
| `token.usage` | `claude_code.token.usage` |
| *(omitted)* | `claude_code.code_edit_tool.decision` |

A dashboard query written against the unprefixed names returns nothing. Recognise them on the exam; type the prefix in a client's Grafana.

### The Four Scorecard Metrics

| Metric | Target | Watch for | Source |
|---|---|---|---|
| **DAU** | 60% by Week 3 | A plateau below 50% in Week 2 is an early warning. Below **40% at Week 4 is a change-management problem, not a product problem** | Admin Console → Analytics → Active users |
| **Sessions / user** | 2–3 per day | Below 1.5/day means developers open Claude Code but haven't built it into the workflow. Pair with `active_time.total` | Admin Console, or OTel `claude_code.active_time.total` |
| **Week 2 retention** | 80%+ | First-week drop-off is common and usually novelty wearing off. Below 80% past Week 2 **predicts churn at expansion** | Admin Console cohort view |
| **Cost / developer** | Track weekly | Spikes without matching sessions or output mean runaway usage or a misconfigured limit | Admin Console → Billing, OTel `claude_code.cost.usage`, **or the Analytics API** |

> ⚠️ **These four targets are consulting heuristics, not Anthropic-published benchmarks.** I found no documentation defining 60% DAU or 80% Week-2 retention as product benchmarks. They're reasonable and internally consistent, and the exam will use them — but present them to a client as *"the thresholds we're managing to"*, not *"Anthropic's targets"*. The diagnostic framing behind each is the durable part: the number is the trigger, the interpretation is the value.

**The interpretation column is what makes the scorecard worth building.** "DAU below 40% at Week 4 is a change-management problem, not a product problem" is the sentence that changes what happens next — it routes the remediation to enablement and comms rather than to configuration. A scorecard that only reports colours has done half the job.

### The Super-User Pattern

In most deployments **10 to 15 developers drive a disproportionate share of cost and output.**

> **If cost spikes without a matching increase in adoption, look at the per-developer breakdown first — not the aggregate.**

The lever is **model matching**: workflows that don't need frontier-model capability can route to a lighter model. And the timing advice is the real point — *that conversation belongs in the Week 4 readout, not after a billing surprise.*

> 💡 **This connects straight back to Course 1.** Model selection is an architecture decision and effort tuning is a performance lever; here they become a **cost** lever, and the trigger for pulling them is a per-developer breakdown rather than an org-level number. The Analytics API's `model_breakdown` gives you exactly this per user per day, which is another reason the "per-developer cost needs OTel" claim costs you something real.

### The Day 30 Readout

The readout is not a data dump. It is a structured conversation answering one question: **does the deployment justify expansion?**

**1 · Lock baselines (Day 1 or pre-kickoff).** Capture velocity before deployment: tickets closed per sprint, PRs per developer, self-reported time on repetitive tasks. Miss the window and note it as a recommendation for the next rollout. *A readout without a baseline can still make the case — it just cannot make the before/after case.*

**2 · Pull Week 4 data.** DAU, sessions per user, and the Week 2 retention cohort for the four-week period. Export to CSV if the client needs to distribute it. Cross-reference cost from OTel or the Analytics API.

**3 · Structure the scorecard.** Rate each metric **Green** (at or above target), **Amber** (within 15%), or **Red** (below threshold). Write **one sentence per metric** explaining what the number means and what drives it. *"A champion who sees 'DAU: 52%' without context will not know if that is good or bad."*

**4 · Brief the champion.** Lead with the headline colour. Follow with the metric that most directly supports the expansion decision. Hold detail for questions. **If any metric is Red, come with a remediation plan, not just a number.** *The champion needs to leave the room knowing what happens next, not just what happened.*

> 💡 **Step 1 is the one that gets skipped and the one that can't be recovered.** Every other step happens at Day 28 when someone is paying attention. The baseline has to be captured before anyone is thinking about readouts — which makes it a pre-kickoff task, and it belongs on Lesson 7.1's four-step checklist rather than here.

### Simulation: Day 28 Champion Readout Prep

| # | Decision | Answer | Status |
|---|---|---|---|
| **1** | Adoption numbers needed, OTel not deployed. Where first? | **A** · Admin Console → Analytics | ✅ Correct. Available to every Owner with no pipeline, and the readout is 48 hours away |
| **2** | DAU 48%, sessions 1.6, retention 84%, cost $3.10/dev/day | **A** · Amber on DAU and sessions, Green on retention and cost, with a push plan | ✅ Correct |
| **3** | No pre-deployment baseline; champion wants before/after | **A** · Present absolute progress, flag the gap, recommend capturing it next time | ✅ Correct |
| **4** | *"How do I justify the annual cost to the CFO?"* | **A** · Anchor cost per session against fully loaded developer cost | ✅ Correct |

**Decision 2 is the one worth internalising.** B (Green overall) and C (Red, extend the pilot) are both defensible readings of the same numbers, and both lose the room for opposite reasons: B looks like advocacy, C looks like an admission of failure. **The honest scorecard names the gaps and comes with a plan — that is what earns the next meeting.** Note also that the Amber band is doing real work here: 48% against a 60% target is 20% off, outside the "within 15%" rule, yet the course still scores it Amber. Treat the bands as judgement guides rather than arithmetic.

**Decision 3's wrong answers are the instructive ones.** B (ask developers to estimate their pre-deployment velocity) is the tempting one, and the debrief line is worth quoting verbatim: **"presenting invented estimates as baselines is worse than having no baseline at all."** A number with a false provenance contaminates every conclusion built on it, and the champion cannot tell which numbers are which. C (delay a week so developers work without Claude Code to build a retrospective baseline) fails a different test — it asks the client to give up a week of value to produce a metric, which inverts the point of the deployment.

**Decision 4 is a communication principle, not a finance one.** Under $2 per AI-assisted session against a fully loaded developer day rate of roughly $400–800. *"Give them the inputs. The math is simple enough that they will do it themselves, which is more persuasive than you doing it for them."* C (it's too early to make a cost argument) reads as rigour and lands as a lack of conviction — and the data to make the argument is already in the room.

### The Course Artefact: Dashboard Panels

The Lesson 7.2 contribution to the OTel config and dashboard spec:

1. **Two panels — sessions per developer and active developer count.** For each: data source, grouping attribute, reporting window (daily or weekly).
2. **A third panel — token volume by model.** Note which model attribute the metric carries and what it says about workload distribution.
3. **Flag which panels need OTel and which are available from the Admin Console on Day 1**, so the client knows before kickoff whether a data gap exists.

⚠️ **Amend step 3 to a three-way split**, given the correction above: Admin Console on Day 1, **Analytics API with an Admin API key and no client-side deployment**, or OTel. The middle column is the one that changes the conversation, because it needs no developer machines touched — and for token volume by model it is the most direct source, since `model_breakdown` carries exactly that.

### What Lesson 7.2 Leaves Out

**Metrics vs logs are separate exporters.** `OTEL_METRICS_EXPORTER` and `OTEL_LOGS_EXPORTER` are configured independently, and the events/logs stream is where per-tool and per-prompt detail lives. A pipeline configured for metrics only will look oddly thin.

**Telemetry is off by default on cloud providers.** From Course 6's data-usage work: metrics default **off** on Bedrock, Vertex, Foundry and Claude Platform on AWS, and require the matching `CLAUDE_CODE_USE_*` variable to be set. Combined with the Analytics API not covering those platforms, **an AWS-native client has neither of the two per-developer sources working by default** — worth establishing at pre-kickoff, not at Day 28.

**The `env` block merges per key across managed sources** (v2.1.223+, from Lesson 6.1). That is the exception to the no-merge rule, and it means an MDM-delivered telemetry endpoint can coexist with a server-managed payload — useful, and the only part of managed settings that behaves this way.

---

### Exam Focus: Measurement Distinctions

- **The Admin Console answers "is it working?"; the OTel pipeline answers "is it working for the business?"** That split decides most tool-choice questions.
- **The Admin Console needs no setup and is available to Owners immediately.** When a readout is 48 hours away, it is always the first stop — standing up a pipeline to answer a question you can already answer is the classic wrong move.
- **Four metrics: DAU (60% by Week 3), sessions/user (2–3/day), Week 2 retention (80%+), cost/developer (weekly).**
- **DAU below 40% at Week 4 is a change-management problem, not a product problem.** The interpretation, not the number, is what the exam tests.
- **Name the gaps and bring a plan.** Overstating (all Green) and catastrophising (Red, extend the pilot) both lose the room. The honest Amber scorecard earns the next meeting.
- **Never invent a baseline.** *"Presenting invented estimates as baselines is worse than having no baseline at all."* Flag the gap and recommend capturing it next time.
- **Give the CFO the inputs, not the conclusion** — cost per session against fully loaded developer cost. They'll do the math, and that's more persuasive.
- **Cost spike without an adoption increase → look at the per-developer breakdown**, and the lever is model matching. Week 4 readout, not after the invoice.
- 🚨 **Client-facing:** metric names carry the **`claude_code.`** prefix; **there is no default exporter**, so set `OTEL_METRICS_EXPORTER` explicitly; telemetry goes in the **`env` block**, not a `telemetry` object; and **a Claude Code Analytics API does exist** — per-developer cost does not require OTel.

---

## Lesson 7.3: The Compliance API for Audit and Oversight

**Objective:** explain what the Compliance API covers, who can access it, and how to enable it when a client's legal or security team asks.

### What It Captures

The Compliance API is the only surface in the stack that captures **content** rather than metadata.

> **The analogy the lesson uses, and it's a good one.** Audit logs are the call records — who called whom and when. OTel is which buttons were pressed. Analytics is how many calls were made this week. **The Compliance API is the recording.**

What you get: the full text of chat inputs and outputs, file uploads, and activity feed events — programmatically.

✅ **The central distinction is correct and is the thing to carry into every security review.** If a client's legal team asks about conversation content, they need the Compliance API. Point them at Analytics and they get entirely the wrong answer, because Analytics covers adoption signals — DAU, seat utilisation, spend — and never content.

⚠️ **But "only the Compliance API has conversation content" is a statement about *defaults*, not capability.** OTel spans redact user prompt text, tool input details and tool content **by default**, and three environment variables switch them on:

```bash
OTEL_LOG_USER_PROMPTS=1     # user prompt text
OTEL_LOG_TOOL_DETAILS=1     # tool input arguments and parameters
OTEL_LOG_TOOL_CONTENT=1     # tool content
```

That matters architecturally, not just pedantically: OTel data goes **only to the endpoint you configure, never to Anthropic**. So a client who wants content-level monitoring *without* that content sitting in Anthropic's retention has a second path. The Compliance API remains the right answer for retrieval of content **at rest** — eDiscovery, legal hold, retrospective review — because OTel only captures what streams past while it's running.

### Who Can Actually Access It

🚨 **The lesson's most emphatic claim is wrong.** It states — twice, and flagged as *"critically important"* — that access is **"Primary Owner only — not even Owners can access this"**, requiring *"the highest level of authorisation in the entire role hierarchy."*

The documentation:

> **Required role:** organization admin (Claude Console), or **primary owner or organization owner** (claude.ai).

> *"**Primary owners and organization owners** create Compliance Access Keys in claude.ai; these keys unlock the full Compliance API."*

The distinction between the two roles is **scope, not access**:

| Role | Can do |
|---|---|
| **Primary owner** | Enables the Compliance API for an Enterprise tenant; creates a key covering **every organisation under the parent** |
| **Organization owner** | Creates a Compliance Access Key covering **their own organisation only** |
| **Console org admin** *(standalone Console orgs)* | Turns the toggle on at Console → Settings → Security; creates an **Admin API key** reaching the **Activity Feed only** |

So the lesson's enablement step 2 — *"An Owner who tries to complete this step will not see the option in their settings"* — is wrong. An Owner **will** see it and can create an org-scoped key.

**What survives, and it's still worth saying:** for a Claude Enterprise tenant, **enablement itself is described as a primary-owner action** at the parent organisation level, cascading to every linked organisation. So the "get the Primary Owner on the call" advice holds for *enabling*; it doesn't hold for *key creation*, and it's wrong as a statement about who can access the data.

> 💡 **Don't overstate role gates to a client.** Telling a security team that only one person in the company can ever touch this makes the control sound more restrictive than it is — and when their Owner discovers they can create a key, your description of the permission model is the thing they stop trusting.

### Scopes and the Blast Radius

The lesson's advice to create a separate key per integration is right, and understates the real control. Access is set by **four scopes, chosen at creation and immutable afterwards**:

| Scope | Grants |
|---|---|
| `read:compliance_activities` | The Activity Feed |
| `read:compliance_user_data` | Chats, messages, files, projects, Cowork remote sessions and transcripts, users, group members |
| `delete:compliance_user_data` | **Permanently delete** chats, files and projects |
| `read:compliance_org_data` | Organisation metadata, roles, groups, and the **effective settings** in force |

🚨 **The warning the lesson omits, and it belongs in any client conversation:**

> *"A Compliance Access Key with `read:compliance_user_data` can read every chat, file, project, and Cowork session transcript in every linked organization, **including content the primary owner has not seen**. A key with `delete:compliance_user_data` can permanently delete chats, files, and projects. **Treat Compliance Access Keys like production database credentials:** store them in a secrets manager, never in source control or SIEM forwarder configuration."*

"Never in SIEM forwarder configuration" is a specific and easily-violated instruction, given that wiring a SIEM is use case number one. And the documented pattern for a read-and-delete workflow is **two keys with separate scopes, so a leaked read key cannot delete data.** Scopes cannot be changed after creation — to alter them you create a new key and delete the old one.

Key prefixes are worth recognising: a **Compliance Access Key** is `sk-ant-api01-`, an **Admin API key** is `sk-ant-admin01-`. Compliance Access Keys **do not expire**, and deleting one takes effect on the next request with no grace period.

> 💡 **This retroactively vindicates a claim I'd doubted.** The `Anthropic Platform Data and Admin API Guide` originally described `sk-ant-api01-` as an Enterprise key created at *claude.ai → Organisation settings → API*. That looked like a confusion with the ordinary API key prefix, so the detail was dropped when the guide was genericised. It was not a confusion — that is precisely the **Compliance Access Key**, created at precisely that path. The detail has been restored there.

### The Four Use Cases

| # | Use case | What it means | Availability |
|---|---|---|---|
| **1** | **SIEM integration** | Route activity events into Splunk, Microsoft Sentinel or similar so Claude usage sits alongside the rest of the security estate | Enterprise **and** Platform |
| **2** | **DLP / CASB** | Nightfall, Microsoft Purview, Symantec scanning conversations for credentials, PII or confidential data | Enterprise only |
| **3** | **eDiscovery** | Targeted retrieval by user or conversation ID, for review in Relativity or Exterro | Enterprise only |
| **4** | **AI security posture** | Newer tools assessing usage patterns over time and flagging behavioural risk | — |

The model is a **shared interface**: the client's security team and their vendors call the same endpoints, surfaced inside tools the client already operates. The course cites **28+ security vendor integrations** across the four categories — I could not verify that number, so treat it as directionally right rather than a figure to quote.

⚠️ **The endpoint paths in the lesson don't exist.** It gives `GET /v1/organizations/{id}/audit-events` and `GET /v1/organizations/{id}/conversations`. Every Compliance API endpoint lives under **`/v1/compliance/*`** — the Activity Feed is `GET /v1/compliance/activities`, with separate content endpoints for chats, files and projects. Recognise the *shape* on the exam; don't hand those paths to an integration engineer.

### The Five-Surface Observability Stack

| Surface | Answers | Content? | Access | Retention |
|---|---|---|---|---|
| **Compliance API** | *What was discussed?* | ✅ Full content | Primary owner **and org owners**; Console admins get the Activity Feed only | **6 years** for the Activity Feed and remote sessions; chat/file/project content follows the **org retention policy** |
| **Audit logs** | *What admin events happened?* | ❌ | Owners + Primary Owner | Course says 180-day rolling — ⚠️ **unverified**, docs say only "a capped lookback window" |
| **OTel** | *What was executed?* | ❌ by default — ⚠️ **yes with the three `OTEL_LOG_*` toggles** | Admin-configured | Real-time stream, retained wherever you send it |
| **Analytics** | *Is it being adopted?* | ❌ | Owners + Primary Owner | Daily snapshots |
| **Admin API** | *How is the org managed?* | ❌ | Owners + Primary Owner | Programmatic |

⚠️ **Two retention corrections carried from Course 6.** "Enterprise plans default to indefinite retention" applies to the **organisation's retention policy** governing claude.ai chat, file and project content — it is not a property of the Compliance API. The **6-year** figure is specific to the **Activity Feed and remote session transcripts**. Keeping those separate matters, because a client asking "how long do you keep the conversations?" and a client asking "how long is the audit trail?" get different numbers.

Also from Lesson 6.6: the **audit log export** is CSV-only, owners-only, with **no conversation content and no SIEM export** — SIEM correlation is a Compliance API capability. The course's audit-log card is consistent with that on content, and the 180-day number remains the open question.

### Enabling It, and Why the Date Matters

The Compliance API is **off by default**.

**Claude Enterprise:** the primary owner enables it at *claude.ai → Organization settings → API*. Enablement happens **at the parent organisation level and cascades to every linked organisation**, both claude.ai and Console. Then create keys from the same screen, scoped per integration.

**Standalone Claude Console:** an organisation admin turns on the **Compliance API** toggle at *Console → Settings → Security*. Self-service for eligible organisations, effective immediately. If the section isn't visible: wrong role, the org is linked to a parent (enable from the parent instead), or the org isn't eligible for self-service.

**Console orgs linked to a parent:** nothing to turn on — ask the parent's primary owner.

🚨 **The argument for the pre-launch checklist is much stronger than the lesson makes it.** The course says skipping it means *"the slower remediation path of pulling historical data after an incident."* The documentation says something far more serious:

> *"**Turning the Compliance API off stops activity recording.** While the Compliance API is off, no activity events are recorded for your organization... **Activity that is not recorded while the Compliance API is off cannot be recovered later.** Turning the Compliance API back on resumes recording from that point forward."*

Since it is **off by default**, every day between go-live and enablement is a **permanent hole in the audit trail**. There is no historical data to pull slowly — there is no historical data at all. For a regulated client like FinCo that is not an inconvenience, it is a gap they will have to disclose. **Enable before the first developer logs in**, alongside SSO and provisioning.

One more consequence: if the organisation is enrolled in **Access Transparency**, turning the Compliance API off **also stops Access Transparency event delivery**.

**The pre-launch checklist**, which stands as written:

- Compliance API enabled and access key created
- Audit log access confirmed via Organization settings → Data and Privacy
- Data retention policy documented and configured
- Legal hold process agreed with legal and compliance teams
- DLP or SIEM integration wired if required by security policy

### Simulation: Routing Compliance Asks

| # | Ask | Answer | Status |
|---|---|---|---|
| **1** | Legal wants a specific employee's conversations from the last 90 days | **B** · Compliance API by user ID | ✅ Correct. The only surface with conversation content |
| **2** | Real-time alerts when a developer runs a bash command | **B** · OTel with `OTEL_LOG_TOOL_DETAILS=1`, routed to SIEM | ✅ Correct, and the env var is **verified**. The Compliance API is a **pull model, not a stream** |
| **3** | Preserve one employee's conversations for a three-year legal hold | **B** · Targeted legal hold via the Compliance API | ⚠️ **Reasoning sound, mechanism unverified** |
| **4** | Monitor conversations for PII being shared | **A** · Connect a DLP tool via the Compliance API | ✅ Correct for content-level DLP at rest |

**Decision 2 is the cleanest distinction in the lesson.** Pull model versus stream is the property that decides it — not what each surface *contains*. The Compliance API could theoretically be polled every five minutes (option A) and would still be the wrong architecture, because you'd be rebuilding a stream out of a batch interface.

⚠️ **On Decision 3, I could not confirm that a customer-triggered legal hold exists in the Compliance API.** The setup documentation lists four scopes — read activities, read user data, delete user data, read org data — and no hold capability. Elsewhere, "legal holds" appear as something *Anthropic* applies where required by law, which is a different thing. **The reasoning the question tests is correct and worth keeping**: a targeted hold on specific users is categorically different from changing the org-wide retention window, and option A (set org retention to three years) genuinely doesn't create a hold. Answer B on the exam. Before promising a client a legal-hold workflow, confirm the mechanism with the account team.

**On Decision 4**, option B scores +1 with the reasoning that *"OTel event attributes include user identity and session context but not conversation content."* With `OTEL_LOG_USER_PROMPTS=1` and `OTEL_LOG_TOOL_CONTENT=1` it can carry prompt and tool content, so B is more viable than the scoring allows. **A is still the better answer** — DLP over content at rest needs retrieval, and OTel only sees what streams past — but the stated reason for marking B down is a default rather than a limit.

### What Lesson 7.3 Leaves Out

**The Compliance API can delete, not just read.** `delete:compliance_user_data` permanently removes chats, files and projects. That is a GDPR right-to-erasure and data-subject-request capability the lesson never mentions, and for a European client it may be the reason they want the API at all.

**Key compromise has a documented playbook.** If a Compliance Access Key leaks: delete it immediately, then audit the Activity Feed for `compliance_api_accessed` events by that key — filter `activity_types[]=compliance_api_accessed` and match on the actor's API key ID. Worth having in a runbook, because the API that reads everything is itself the highest-value credential in the deployment.

**Rotation is a four-step, zero-downtime procedure:** create a new key with the same scopes, update the integration, verify, delete the old one. Pagination cursors survive rotation because they're scoped to the organisation, not the key.

---

### Exam Focus: Compliance API Distinctions

- **The Compliance API is the only surface with conversation content.** Everything else is metadata. This distinction appears in every enterprise security review.
- 🚨 **Do not conflate the Analytics API with the Compliance API.** Analytics = adoption, seats, spend. Compliance = what was said. Routing a legal team to Analytics gives them completely the wrong answer.
- **Compliance API = pull. OTel = real-time stream.** Real-time alerting is always OTel, whatever the content question. Polling a batch API is not an architecture.
- **A targeted legal hold is not an org-wide retention change.** Retention settings move the default for everyone; a hold preserves specified content regardless of it.
- **Four use cases: SIEM (Enterprise + Platform), DLP/CASB, eDiscovery, AI security posture.** Note SIEM is the one also available on Platform.
- **Enable in the pre-launch phase**, alongside SSO and provisioning — and **create a key per integration** to limit blast radius.
- **Up to 6 years** — the longest retention window in the stack, and the reason it fits financial services.
- 🚨 **Client-facing:** **organization owners can create Compliance Access Keys too** (scoped to their own org) — it is not primary-owner-only; the endpoints live under **`/v1/compliance/*`**; and because it is **off by default and records nothing while off**, every day before enablement is a **permanent** hole in the audit trail.

---

## Lesson 7.5: Audit Logs and Querying

**Objective:** explain what audit logs capture, distinguish them from OTel and the Compliance API, and pick the right access pattern for each client scenario.

*Audit logs answer a different question.*

### What Audit Logs Capture

Audit logs record the **administrative life of the organisation**: who joined, who changed settings, who created a project. Nothing at the conversation or tool-call level.

> **The working rule, and it is the cleanest three-way split in the track.** Audit logs answer *"what changed in the org."* OTel answers *"what was executed."* The Compliance API answers *"what was discussed."*

| | |
|---|---|
| **Event categories** | Sign-ins, project and file events, member additions and removals, admin setting changes. The course counts **33 event types** — ⚠️ unverified |
| **Retention** | ✅ **180-day rolling window** — now confirmed |
| **Access** | Owners and Primary Owners, no API key or setup |
| **Location** | Organization settings → Data and Privacy |
| **Not included** | No conversation text, no tool-call detail, no bash commands, no prompt or response text |

✅ **The 180-day figure is confirmed** — *"all audit logs for the organization within the past 180 days will be aggregated."* This resolves an open question carried since Lesson 6.6, where the Compliance API documentation described only *"a capped lookback window"* without stating a number. Both earlier flags are now closed: **180 days is right**, and the course has been consistent about it throughout.

⚠️ **Chat and project *titles* aren't in the export either — only their unique identifiers.** So an audit log entry tells you a project was created and gives you its ID; resolving that ID to something human-readable is a separate lookup through the Compliance API. Worth setting expectations before a client opens the CSV expecting names.

### The CSV Export Is Not an Instant Download

🚨 **The course's framing — *"the fastest path… an Owner downloads a full 180-day CSV… nothing to configure"* — understates the flow.** The documented mechanism is asynchronous:

1. An Owner or Primary Owner clicks **Export logs** in Organization settings → Data and Privacy.
2. Logs are **aggregated**, and *"there may be a delay between triggering the export and receiving the email."*
3. The requester receives an **email with a download link, active for 24 hours**.

So it is a request-and-wait flow with an expiring link, not a click-and-save. Two practical consequences: **don't promise a security reviewer a CSV "in five minutes"** on a live call, and note that the link lands in *one person's inbox* — the Owner who requested it — which is awkward if the person who needs the data is in legal.

🚨 **The hard blocker the lesson never mentions:** *"You can't export data using the 'Export logs' button if your organization uses **customer-managed encryption keys** on an Enterprise plan."*

CMEK is exactly the control a security-conscious regulated client asks for. So a client can adopt a security posture that **removes their own self-serve audit export**, leaving the Compliance API as the only route to their audit trail. That is a genuine architectural interaction to raise during pre-kickoff — not something to discover when legal asks for a log pull.

### Three Access Patterns

One source, three ways to reach it. The right one depends on whether the ask is one-off, targeted, or real-time.

| Pattern | Use when | Stops at |
|---|---|---|
| **CSV export** | A security review wants sign-in history; a one-off governance question; an ad-hoc check on who changed what | No date/user/type filtering — the export is the **full 180 days**, so targeted queries mean parsing locally. Blocked entirely under CMEK |
| **Compliance API** | Legal needs 18 months of a specific user's activity; sign-in failures by date range; confirming who changed a setting | Requires the Compliance API enabled and a Compliance Access Key |
| **OTel / SIEM** | Real-time alerting on permission-mode changes; the SIEM is already receiving OTel; unified execution-plus-admin visibility | **No backfill** — only captures from the moment the pipeline was enabled |

⚠️ **"Requires a Primary Owner access key" is wrong**, and it is the third time Course 7 has overstated this gate. As established in Lesson 7.3: **organization owners create Compliance Access Keys too**, scoped to their own organisation; a primary owner's key covers every linked organisation. The role difference is *scope*, not access.

> 💡 **The "no backfill" property is the one that changes engagement sequencing.** It applies to OTel *and*, per Lesson 7.3, to the Compliance API — which records nothing while disabled and cannot recover it. Only the **audit log CSV** is retrospective, and only for 180 days. That gives a clean rule for pre-kickoff: **the audit log is the only surface that will have data about a period you didn't plan for.** Everything else is opt-in from the moment you switch it on.

### The OTel Admin-Equivalent Events

The course says OTel streams "permission mode changes, MCP server connections, auth events" alongside tool execution. ✅ **Confirmed, and the exact event names are worth having** — a SIEM rule needs the literal string:

| Event | Fires when | Key attributes |
|---|---|---|
| `claude_code.permission_mode_changed` | The permission mode changes | `from_mode` / `to_mode` (`default`, `plan`, `acceptEdits`, `auto`, `bypassPermissions`), `trigger` (`shift_tab`, `exit_plan_mode`, `auto_gate_denied`, `auto_opt_in`) |
| `claude_code.mcp_server_connection` | A server connects, disconnects or fails | `status`, `transport_type` (`stdio`/`sse`/`http`), `server_scope` (`user`/`project`/`local`), `duration_ms`, `error_code`, `is_plugin` |
| `claude_code.auth` | `/login` or `/logout` completes | `action`, `success`, `auth_method`, `error_category`, `status_code` |
| `claude_code.tool_decision` | A tool permission decision is made | `tool_name`, `decision` (`accept`/`reject`), `tool_source` (`builtin`/`mcp`/…), `source` (`config`, `hook`, `user_permanent`, `user_temporary`, `user_abort`, `user_reject`) |

All carry standard attributes including `session.id`, `user.id`, `organization.id` and `user.email`.

> 💡 **Three of these are governance gold and none appear in the audit log.** `permission_mode_changed` with `to_mode: "bypassPermissions"` is the alert every security team in Course 6 wanted and couldn't get from managed settings alone. `mcp_server_connection` with `server_scope: "user"` is the detection half of Lesson 6.1's unauthorised-MCP scenario — the allowlist prevents, this observes. And `tool_decision` with `source: "user_reject"` is the trust signal from Lesson 7.2, in real time rather than as a daily aggregate.

⚠️ **Two attributes are redacted by default:** `server_name` on MCP connections and `plugin.name` (shown as `"third-party"`) both require `OTEL_LOG_TOOL_DETAILS=1`. So a default OTel pipeline tells you *an* MCP server connected at user scope, but not *which one* — which is exactly the detail the security team wants. Same redaction-by-default pattern as the conversation-content toggles from Lesson 7.3.

### Simulation: Access Pattern Decisions

| # | Ask | Answer | Status |
|---|---|---|---|
| **1** | A week of bash commands run via Claude Code | **B** · OTel SIEM with `OTEL_LOG_TOOL_DETAILS=1` | ✅ Correct. Audit logs are org-level; command detail is execution data |
| **2** | 18 months of a specific employee's conversations for a regulatory audit | **B** · Compliance API with user and date filters | ✅ Correct surface — ⚠️ but see the retention nuance |
| **3** | Slack alerts within 60 seconds when a developer switches to bypass mode | **C** · SIEM rule on `claude_code.permission_mode_changed` | ✅ Correct, and the event name and `bypassPermissions` value are both verified |

**Decision 1's wrong answers are both "right data, wrong grain".** Audit logs have the user and the timeframe but stop above the tool call; the Compliance API has activity events but is a pull model. The lesson is that **grain matters as much as coverage** — three surfaces can all "contain user activity" and only one contains the row you need.

⚠️ **Decision 2 needs a precision the course doesn't give, and this is the third time it has come up.** The answer says the Compliance API *"supports up to six-year retention"*, implying 18 months of conversations is safe. The **6-year figure applies to the Activity Feed and remote session transcripts**. **claude.ai chat, file and project content follows the organisation's own retention policy** — so whether 18 months of conversations exists depends entirely on what that policy was set to, and Lesson 6.5 established the default may be indefinite or may not. Right surface, but *"we can pull 18 months"* is a promise you cannot make without checking the client's retention configuration first.

**Decision 3 is the cleanest architecture question in Course 7.** All three options would eventually detect the change; only one meets the 60-second requirement. A (daily review) is off by three orders of magnitude, and B (poll the Compliance API every minute) is the instructive failure — it *would* technically meet the latency target while being the wrong architecture, because you'd be reconstructing a stream from a batch interface and paying rate-limit cost for it. **When the requirement contains a latency figure, the answer is a stream.**

### What Lesson 7.5 Leaves Out

**The three surfaces have three different retention owners.** Audit logs: 180 days, fixed by Anthropic. Compliance API: 6 years for activity, org policy for content. OTel: **whatever the client's SIEM keeps**, because the data lives in their infrastructure. That last one is the answer to "can we keep this for seven years?" — with OTel, yes, and it is their storage bill.

**Nothing here is per-developer cost or spend.** That is Lesson 7.6's territory, and the surfaces split differently again: spend attribution comes from the Analytics API, the `claude_code.cost.usage` metric, or the console — not from any of the three discussed here.

---

### Exam Focus: Audit Log Distinctions

- **Three surfaces, three questions: audit logs = what changed in the org; OTel = what was executed; Compliance API = what was discussed.** Every scenario in this lesson resolves on that sentence.
- **Audit logs: 180-day rolling window, CSV, Owners and Primary Owners, no setup, no API key.** Confirmed.
- **Audit logs contain no conversation content and no tool calls.** If the ask involves a bash command or a prompt, it is not an audit log question.
- **When the requirement names a latency, the answer is a stream — OTel.** Polling a batch API to hit a latency target is the recurring wrong answer.
- **OTel has no backfill.** Only the audit log CSV is retrospective, and only 180 days. Everything else starts recording when you switch it on.
- **`claude_code.permission_mode_changed`** is the event for bypass-mode alerting; `bypassPermissions` is the mode value.
- 🚨 **Client-facing:** the CSV export is an **asynchronous email with a 24-hour link**, not an instant download; it is **blocked entirely under customer-managed encryption keys**; **organization owners can create Compliance Access Keys**, not just the primary owner; and **"six-year retention" covers the Activity Feed, not chat content** — conversation history follows the org's retention policy.

---

## Lesson 7.6: Cost Monitoring, Attribution and Spend Controls

**Objective:** identify the three visibility layers for spend data, explain how `cost.usage` enables per-team attribution, and configure spend limits.

*Cost without attribution is just a number.*

### Three Visibility Layers

| Layer | What it gives | Fits |
|---|---|---|
| **Admin dashboard** | Spend by model and feature, visual, updated daily, no API access | Executives who need a summary, not a breakdown |
| **Analytics API** | Aggregated spend and usage, daily snapshots, date-range queries, BI export. Covers **all** Claude usage, not just Claude Code | Building internal cost reports |
| **OTel `claude_code.cost.usage`** | Spend in USD, real-time, and **the only surface supporting per-team attribution** via `OTEL_RESOURCE_ATTRIBUTES` | Charge-back across teams |

Most clients use all three: the dashboard for daily awareness, the Analytics API for reports, and the OTel metric for charge-back.

⚠️ **"Authentication requires an admin API key" is only half right for the Analytics layer.** Course 7.2 and 7.3 already established two families: the **Claude Code Analytics API** takes an **Admin API key**, while the **Claude Enterprise Analytics API** takes a separate **Analytics API key** with the `read:analytics` scope. The per-member endpoint this lesson's workflows need — `GET /v1/organizations/analytics/user_cost_report` — is the Enterprise one and uses the **Analytics key**. Provision the right one or the first call 403s.

### The Cost Metric

`claude_code.cost.usage` reports **estimated spend in USD**, covering input tokens, output tokens, cache reads and cache creation.

🚨 **It is emitted per API request, not per session.** The course states the opposite explicitly and builds guidance on it:

> *"emits a running USD spend value **at the end of each Claude Code session**… The metric is emitted **per session, not per request**. A long session accumulates as it runs. Query your SIEM for the session total, not individual data points."*

The documentation: **"Per API request (incremented after each API request)."** It is a counter incremented on every request.

The practical advice survives — you do sum to get a total — but the mechanism matters for dashboard design. There is no end-of-session emission to wait for, so a long-running session contributes continuously rather than landing as one data point at the end. A panel built on the course's model would under-report in-flight sessions and mis-window any dashboard keyed on session boundaries.

**The companion metric, `claude_code.token.usage`**, breaks the same spend into token counts via a `type` attribute: `input`, `output`, `cacheRead`, `cacheCreation` — carrying the same model and custom labels. ✅ Confirmed exactly as the course describes.

> 💡 **The course's point about cache ratios is the useful one.** `cacheRead` versus `cacheCreation` tells you whether session design is efficient — a high creation-to-read ratio means the cache is being rebuilt rather than reused, which is a prompt-structure problem showing up as a cost problem.

### Attribution Attributes

Every `cost.usage` data point carries:

| Attribute | Values |
|---|---|
| `model` | Model identifier |
| `query_source` | **`main`, `subagent`, `auxiliary`** |
| `speed` | `"fast"` when fast mode is active; absent otherwise *(course omits)* |
| `effort` | `low`, `medium`, `high`, `xhigh`, `max`; absent when unsupported *(course omits)* |
| `agent.name`, `skill.name`, `plugin.name` | Set when the session used them |
| `marketplace.name` | Official marketplace only *(course omits)* |
| `mcp_server.name`, `mcp_tool.name` | Set when MCP was used |

⚠️ **`query_source` values are wrong in the course.** It gives *"human, subtask, or tool_use"*. The documented values are **`main`, `subagent`, `auxiliary`**. This one matters because the course's own artefact instructions tell you to use `query_source` as a secondary attribute on the cost panel — a dashboard filtering on `human` returns nothing.

🚨 **The attribution limitation the lesson never mentions: your own names are redacted.** For `agent.name`, `skill.name` and `plugin.name`, *"built-in and official marketplace names appear verbatim; **user-defined names replaced with `"custom"`**"*. For `mcp_server.name` and `mcp_tool.name`, *"built-in and official registry names verbatim; **user-configured replaced with `"custom"`**"*.

So a client who built an in-house `pr-review` skill and connected their own Jira MCP server sees both reported as `"custom"`. **You cannot attribute cost to a specific bespoke skill or internal MCP server** — precisely the components a Course 5 engagement spends its time building. Team-level attribution via `OTEL_RESOURCE_ATTRIBUTES` still works fine; *feature*-level attribution to custom components does not.

> 💡 **This is the third redaction-by-default finding in Course 7**, after conversation content (7.3) and `server_name` on connection events (7.5). The pattern is worth naming: **OTel tells you the shape of what happened, and redacts the identifiers that would make it specific, unless you opt in.** For the metric attributes here there is no documented opt-out — unlike the event-level `OTEL_LOG_TOOL_DETAILS` toggle — so plan the attribution model around team labels rather than component names.

### Custom Labels via OTEL_RESOURCE_ATTRIBUTES

```bash
OTEL_RESOURCE_ATTRIBUTES="department=engineering,team.id=platform,cost_center=eng-123"
```

Set it per team scope in the MDM managed-settings profile and every metric from devices in that scope carries the label. ✅ Confirmed, and additive — custom labels sit alongside the built-in ones, not instead of them.

Two caveats the course omits, both of which will bite:

⚠️ **No spaces are allowed in values.** The format is strict: comma-separated `key=value`, US-ASCII only, excluding control characters, whitespace, quotes, commas, semicolons and backslashes; anything else must be percent-encoded. So `department=Platform Engineering` is invalid — use `Platform_Engineering` or `platformEngineering`.

⚠️ **High-cardinality labels cost money in the SIEM.** Custom attributes are included in all metrics and events, and with `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES=true` (the default) they become **queryable labels on every datapoint**. Setting it to `false` keeps them in the OTLP resource block only. A `user.email` label would give per-developer attribution and a storage bill to match — which is the trade-off to raise before someone adds it.

### The Estimate Caveat

✅ **Confirmed and correctly emphasised.** `cost.usage` is an *estimated* USD figure — a client-side approximation from published pricing applied to token counts. The authoritative number comes from the provider: Anthropic Console, Amazon Bedrock, or Google Cloud billing.

The course is right that this belongs in **every** cost briefing, and the framing is good: **use OTel for allocation, budgeting and trend monitoring; use the provider's billing for the invoice.** Never quote the OTel figure as the billable amount.

> 💡 **Corroborating signal from Lesson 7.2:** the Claude Code Analytics API names its own field `estimated_cost.amount`. Even the platform's own reporting surface labels this as an estimate, which is a useful thing to point at when finance asks why two numbers differ.

### Spend Limits: Per User, Not Per Workspace

🚨 **The implementation guidance is wrong on scope, path and capability.** The course says:

> *"The Admin API `/organizations/{id}/spend-limits` endpoint sets monthly hard caps **per workspace**… Set limits **per team workspace**, not at the org level, for granular enforcement."*

The documented API:

- **Path:** `/v1/organizations/spend_limits` — underscore, and **no `{id}` segment**.
- **Scope:** *"This endpoint accepts **only `scope.type: "user"`**."* Seat-tier, group and organisation-level defaults are **configured in claude.ai settings, not through the API.**
- **There is no workspace level.** The hierarchy `source` values are `user`, `seat_tier`, `rbac_group`, `organization`.

So "set limits per team workspace via the API" is not achievable as described. The nearest real equivalent is an **RBAC group** limit, set in claude.ai settings — which matches the consumption guide's advice from Lesson 7.1 to start with group-level limits.

The rest of the API, worth knowing:

| | |
|---|---|
| **Availability** | **Claude Enterprise only** — explicitly *not* available to Claude Platform (Console) organisations |
| **Auth** | A **scoped Admin API key** with `read:spend_limits` (GET) or `write:spend_limits` (POST/DELETE) |
| **Prerequisite** | **Usage credits must be turned on** by the primary owner in claude.ai billing settings |
| **Period** | `monthly` only; resets 00:00 UTC on the 1st |
| **Amounts** | Strings in **minor units** — `"50000"` is 500.00 USD. `null` = **unlimited**; `"0"` = included usage only |
| **Rate limit** | 60 requests per minute per organisation |

✅ **This confirms the Lesson 7.1 correction a second time:** *"If no default exists at any level, the member is unlimited."* The "$0 default blocks everything" claim is contradicted by two independent documents now.

> 💡 **`null` versus `"0"` is a trap worth flagging in any script you write.** On a member's effective row `null` means unlimited and `"0"` means they cannot spend beyond included usage — opposite ends of the scale, and a naive `if (!amount)` treats them identically. The docs also warn that on a *configured* row `null` only means no numeric limit is set, so you must read the **effective** row to distinguish the two.

### The Increase-Request Workflow

An entire governance workflow the lesson omits. Members click **Request more usage** in claude.ai, which creates a request an admin resolves through the API:

| Endpoint | Does |
|---|---|
| `GET /v1/organizations/spend_limit_increase_requests` | List requests, filterable by `status[]` and `actor_ids[]` |
| `POST .../{id}/approve` | Writes a per-user limit at the **admin-supplied** amount and resolves the request |
| `POST .../{id}/deny` | Declines; claude.ai hides the member's request button for **30 days** |

Two details that matter operationally: a pending request carries a live `spend_summary` with the member's current cap and period-to-date spend, so an admin can decide without a second lookup; and **setting a limit directly does *not* resolve a pending request** — you must use the approve endpoint. Pass `suppress_notification: true` when your own system notifies the member.

> 💡 **This is the missing half of the spend-control story.** The course gives the hard stop (limits) and the early warning (SIEM alerts), but not the **release valve**. Without an increase-request process, a hard cap turns every budget question into a support ticket. The documented pattern is a scheduled job that auto-approves below a threshold and routes larger caps to manual review — worth proposing as part of the operational rhythm rather than leaving the client to discover the queue.

### Simulation: Cost Architecture Decisions

| # | Ask | Answer | Status |
|---|---|---|---|
| **1** | CTO wants a monthly spend summary by model, no per-team breakdown | **B** · Admin dashboard | ✅ Correct. Right-sized — the OTel dashboard works but needs infrastructure the ask doesn't justify |
| **2** | Finance wants monthly charge-back across eight engineering teams | **B** · `OTEL_RESOURCE_ATTRIBUTES` team labels via MDM, grouped in the SIEM | ✅ Correct |
| **3** | SIEM figure is 3% below the Console invoice | **B** · The OTel figure is an estimate; the Console is authoritative | ✅ Correct |

**Decision 1 is a right-sizing question, not a data question.** All three options can produce spend by model. The dashboard wins because it needs no setup and the ask has no per-team requirement — reaching for the SIEM here is the same instinct 7.2's Decision 1 penalised, standing up a pipeline to answer a question already answered.

**On Decision 2**, option A (eight workspaces, spend per workspace from the Analytics API) is weaker than it looks *for a different reason than the scoring gives*. On Claude Enterprise, `analytics/user_cost_report` returns cost **per member**, which you could map to teams through your own directory — so the data exists without eight workspaces. The real argument for B is that **`OTEL_RESOURCE_ATTRIBUTES` tags at source**: the label travels with the metric, needs no external mapping table, and stays correct when someone changes team.

**Decision 3 is the one that protects the relationship.** A 3% variance is expected, and the instinct to escalate (option A) burns credibility with both finance and the engineering team chasing a phantom pipeline bug. Note the direction, though: the estimate reading *low* is the benign case. If the OTel figure ever reads **above** the invoice, that is worth investigating rather than waving off as approximation.

### The Completed Course Artefact

The finished OTel config and dashboard spec — four panels plus a config block, ready for a Day 1 DevOps handoff:

| Panel | Metric | Grouping |
|---|---|---|
| Sessions per developer | `claude_code.session.count` | user, daily/weekly |
| Active developer count | `claude_code.session.count` distinct users | daily/weekly |
| Token volume by model | `claude_code.token.usage` | `model`, `type` |
| **Cost by team** | `claude_code.cost.usage` | custom team label, with `model` and `query_source` secondary |

Plus a **spend alert threshold** — the per-user monthly cap that should trigger a notification before the invoice arrives — noting whether it is set via the Admin API (per-user override) or claude.ai settings (group, seat tier, organisation).

⚠️ Two corrections carried into the artefact: metric names need the **`claude_code.`** prefix (7.2), and `query_source` values are **`main` / `subagent` / `auxiliary`**.

---

### Exam Focus: Cost Distinctions

- **Three layers: Admin dashboard (overview), Analytics API (programmatic reports), OTel `cost.usage` (attribution).** Match the surface to the stakeholder — the dashboard for an executive summary, OTel for charge-back.
- **`cost.usage` is the only surface supporting per-team attribution**, via `OTEL_RESOURCE_ATTRIBUTES` labels deployed per team scope through MDM. That is the charge-back architecture.
- **`token.usage` breaks cost into `input`, `output`, `cacheRead`, `cacheCreation`** — use it when a client needs the *composition* of spend, not the total. Cache read-to-creation ratio is a session-design signal.
- 🚨 **The OTel cost figure is an estimate, never the invoice.** Allocation and trends from OTel; the billable number from Anthropic Console, Bedrock or Google Cloud billing. A few percent variance is expected. **Disclose this in every cost briefing.**
- **Right-size the surface to the ask.** Building a SIEM dashboard for a summary an executive could read off the console is the recurring wrong answer.
- **Spend limits are the hard stop; SIEM alerts are the early warning.** They are complementary, not alternatives.
- 🚨 **Client-facing:** `cost.usage` is emitted **per API request**, not per session; `query_source` is **`main`/`subagent`/`auxiliary`**; the Spend Limits API is **`/v1/organizations/spend_limits`, per *user* only, Enterprise only** — group and seat-tier defaults are set in claude.ai settings, and **there is no workspace scope**; and **custom skill, agent, plugin and MCP names all report as `"custom"`**.

---

## Course 7 Wrap-Up

Six lessons covering how a Claude Code deployment is observed, governed and controlled once it is live.

**The five surfaces, and the question each owns:**

| Surface | Question | Content? | Retention |
|---|---|---|---|
| Admin Console / Analytics | *Is it being adopted? What did it cost?* | ❌ | Daily snapshots |
| **Claude Code Analytics API** | *Which developer, which model, what cost?* | ❌ | Historical, no stated deletion |
| Audit logs | *What changed in the org?* | ❌ | **180 days**, fixed |
| OTel | *What was executed?* | ❌ by default | **Whatever your SIEM keeps** |
| Compliance API | *What was discussed?* | ✅ | 6 years activity; org policy for content |

**The three things this course is actually for:**

1. **Sequencing.** The pre-kickoff checklist exists because most Day 1 failures are configuration that had to happen *before* anyone logged in — and because **only the audit log is retrospective**. OTel doesn't backfill and the Compliance API records nothing while disabled, so every observability decision deferred is a permanent gap.
2. **Routing.** Every client ask maps to exactly one surface, and the cost of getting it wrong is a week spent pulling the wrong data. *Audit logs = what changed. OTel = what ran. Compliance API = what was said. Analytics = whether it's landing.*
3. **Defensibility.** A Day 30 readout, a charge-back model and a compliance answer are all the same move: **name the number, name its provenance, and name what you'd do about it.**

> 🚨 **The pattern across Course 7, and the one to carry into a client room: the documentation is more precise than the course, and the gap is always in the same direction — the course overstates what a surface can do.** Per-developer cost "requires OTel" (it doesn't). The Compliance API is "Primary Owner only" (it isn't). Spend limits are "per workspace" (they're per user). Audit logs are a "download" (they're an emailed link that CMEK can block). Each is small; together they are the difference between a design document that survives implementation and one that doesn't.

**Three claims to soften**, alongside Course 6's three:

- *"We can pull 18 months of conversations"* → depends on the client's **retention policy**, not on the Compliance API's 6-year activity window.
- *"We'll attribute cost per skill and per MCP server"* → **custom components report as `"custom"`**; attribute by team label instead.
- *"The dashboard shows your spend"* → it shows an **estimate**; the invoice comes from the provider.

**Where the FinCo thread lands.** On Bedrock, three of the five surfaces change or disappear: the Claude Code Analytics API doesn't cover Bedrock at all, OTel metrics default **off** and need `CLAUDE_CODE_USE_BEDROCK`, and billing attribution moves to **AWS**. The Compliance API and audit logs still work, because those are claude.ai-side. **Establish which surfaces survive the deployment path at pre-kickoff** — that is the single highest-value thing Course 7 offers an AWS-native client.

---

## Course 7 Progress

| Lesson | Status |
|---|---|
| 7.1 The pre-kickoff checklist | ✅ Filed |
| 7.2 Measuring adoption and the Day 30 readout | ✅ Filed |
| 7.3 The Compliance API for audit and oversight | ✅ Filed |
| 7.4 OpenTelemetry pipeline setup | ⏳ Not filed *(skipped — 7.2 covers the exporter paths, the corrected `managed-settings.json` schema and the `claude_code.` metric prefix; 7.6 covers the cost and token metrics)* |
| 7.5 Audit logs and querying | ✅ Filed |
| 7.6 Cost monitoring, attribution and spend controls | ✅ Filed |

**Course 7 complete** (5 of 6 lessons filed; 7.4's notes never arrived and its material is covered across 7.2 and 7.6).

**Next course — Delivery Methodology:** scoping the engagement, running a productive pilot, managing rollout, and structuring the handoff so the client keeps going after the engagement closes.
