# Developer Package — Course 5: Extensibility

*Course 5 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 30 July 2026

---

## Table of Contents

- [Lesson 5.1: MCP Connects Claude Code to the Client's Systems](#lesson-51-mcp-connects-claude-code-to-the-clients-systems)
  - [The Connection Model](#the-connection-model)
  - [Installation and Scope](#installation-and-scope)
  - [Transports: The Detail the Scenario Turns On](#transports-the-detail-the-scenario-turns-on)
  - [Three Engagement Archetypes](#three-engagement-archetypes)
  - [The Framing That Lands With Clients](#the-framing-that-lands-with-clients)
  - [What Security and Platform Teams Actually Ask](#what-security-and-platform-teams-actually-ask)
  - [What the Lesson Leaves Out](#what-the-lesson-leaves-out)
  - [Exam Focus: MCP Connection Distinctions](#exam-focus-mcp-connection-distinctions)
  - [Scenario Question: The Platform Team's Constraint](#scenario-questions-the-platform-teams-constraint)
- [Lesson 5.2: Approved-Server Governance and the MCP Allowlist](#lesson-52-approved-server-governance-and-the-mcp-allowlist)
  - [Defence in Depth: Where MCP Governance Sits](#defence-in-depth-where-mcp-governance-sits)
  - [Two Control Planes](#two-control-planes)
  - [The Day 0 Allowlist Configuration](#the-day-0-allowlist-configuration)
  - [Engagement Rhythm: A Standing Review Process](#engagement-rhythm-a-standing-review-process)
  - [Exam Focus: MCP Governance Distinctions](#exam-focus-mcp-governance-distinctions)
  - [Check Your Understanding: Four True/False Statements](#check-your-understanding-four-truefalse-statements)
  - [Applied Scenarios: Three Moments in an Engagement](#applied-scenarios-three-moments-in-an-engagement)
- [Lesson 5.3: Reaching Systems the Laptop Can't](#lesson-53-reaching-systems-the-laptop-cant)
  - [The Last-Mile Problem](#the-last-mile-problem)
  - [What the Pattern Actually Is](#what-the-pattern-actually-is)
  - [When to Use It — and When Not To](#when-to-use-it--and-when-not-to)
  - [Configuration](#configuration)
  - [Authentication to an Internal Endpoint](#authentication-to-an-internal-endpoint)
  - [What the Platform Team Needs to Hear](#what-the-platform-team-needs-to-hear)
  - [Exam Focus: Relay Pattern Distinctions](#exam-focus-relay-pattern-distinctions)
  - [Scenario Questions: Which Case, and the Pushback](#scenario-questions-which-case-and-the-pushback)
- [Lesson 5.4: Skills — Expertise Claude Loads Only When Relevant](#lesson-54-skills--expertise-claude-loads-only-when-relevant)
  - [The Concept: Two Categories](#the-concept-two-categories)
  - [Skill Anatomy](#skill-anatomy)
  - [Progressive Disclosure: How Claude Decides What to Load](#progressive-disclosure-how-claude-decides-what-to-load)
  - [Anthropic's Skills Library — Check Before You Build](#anthropics-skills-library--check-before-you-build)
  - [Three Skill Patterns on an Engagement](#three-skill-patterns-on-an-engagement)
  - [Worked Example: One Client, Three Opportunities](#worked-example-one-client-three-opportunities)
  - [Exam Focus: Skill Distinctions](#exam-focus-skill-distinctions)
  - [Check Your Understanding: Three True/False Statements](#check-your-understanding-three-truefalse-statements)
  - [Scenario Questions: Identifying the Pattern](#scenario-questions-identifying-the-pattern)
- [Lesson 5.5: Authoring a Skill Claude Actually Loads](#lesson-55-authoring-a-skill-claude-actually-loads)
  - [The Description Is the Trigger](#the-description-is-the-trigger)
  - [Five Authoring Principles](#five-authoring-principles)
  - [Worked Example: A TypeScript Documentation Skill](#worked-example-a-typescript-documentation-skill)
  - [The Skill-Creator Shortcut](#the-skill-creator-shortcut)
  - [Diagnosing a Skill That Won't Load](#diagnosing-a-skill-that-wont-load)
  - [Exam Focus: Authoring Distinctions](#exam-focus-authoring-distinctions)
  - [Check Your Understanding: Which Description Triggers?](#check-your-understanding-which-description-triggers)
  - [Scenario Question: Mostly Working, Consistently Wrong](#scenario-question-mostly-working-consistently-wrong)
- [Lesson 5.6: Hooks — The Enforcement Layer](#lesson-56-hooks--the-enforcement-layer)
  - [Hooks Are System Triggers, Not Instructions](#hooks-are-system-triggers-not-instructions)
  - [The Four Use Cases](#the-four-use-cases)
  - [Lifecycle Events](#lifecycle-events)
  - [Configuration Format](#configuration-format)
  - [Exit Codes: The Enforcement Mechanism](#exit-codes-the-enforcement-mechanism)
  - [The Security Caveat](#the-security-caveat)
  - [When to Build Hooks on an Activation](#when-to-build-hooks-on-an-activation)
  - [Exam Focus: Hook Distinctions](#exam-focus-hook-distinctions)
  - [Check Your Understanding: Three True/False Statements](#check-your-understanding-three-truefalse-statements-1)
  - [Scenario Questions: Blocking and Notification Timing](#scenario-questions-blocking-and-notification-timing)
- [Lesson 5.7: Subagents and Parallel Orchestration](#lesson-57-subagents-and-parallel-orchestration)
  - [Two Patterns, Commonly Confused](#two-patterns-commonly-confused)
  - [Subagent Anatomy](#subagent-anatomy)
  - [The Three-Agent Security Audit](#the-three-agent-security-audit)
  - [Context Isolation: What the Subagent Sees](#context-isolation-what-the-subagent-sees)
  - [Failure Handling: Design for It Upfront](#failure-handling-design-for-it-upfront)
  - [Exam Focus: Subagent Distinctions](#exam-focus-subagent-distinctions)
  - [Check Your Understanding: Two Statements on Failure](#check-your-understanding-two-statements-on-failure)
  - [Scenario Questions: The Proxy Objection and the Parse Error](#scenario-questions-the-proxy-objection-and-the-parse-error)
- [Lesson 5.8: Packaging It All Into a Plugin](#lesson-58-packaging-it-all-into-a-plugin)
  - [What a Plugin Is](#what-a-plugin-is)
  - [The Fitness Test: What Earns a Place](#the-fitness-test-what-earns-a-place)
  - [Two Distribution Scopes](#two-distribution-scopes)
  - [The Day 1 Governance Pitch](#the-day-1-governance-pitch)
  - [Versioning and the Handoff Document](#versioning-and-the-handoff-document)
  - [Exam Focus: Plugin Distinctions](#exam-focus-plugin-distinctions)
  - [Check Your Understanding: Two Statements on Boundaries](#check-your-understanding-two-statements-on-boundaries)
  - [Scenario Question: The Day 28 Packaging Review](#scenario-question-the-day-28-packaging-review)
  - [Course Wrap-Up: Extensibility](#course-wrap-up-extensibility)

---

## Lesson 5.1: MCP Connects Claude Code to the Client's Systems

*Lesson 1 of 8 · Extensibility*

Claude Code ships with tools for reading files, running code and searching the web. **MCP (Model Context Protocol) is the open standard that lets you add more** — specific to the client's environment, specific to the engagement. The model doesn't change; what it can reach does.

### The Connection Model

Installing an MCP server gives Claude three new categories of capability. ✅ **All three are documented and all three are surfaced in Claude Code** — worth confirming, because plenty of MCP coverage treats it as a tools-only story.

| Category | What it is | How it's reached |
|---|---|---|
| **Tools** | Actions Claude can take in the external system — create a ticket, query a database, trigger a pipeline. The model decides which to call and what to pass | Claude invokes them directly |
| **Resources** | Data Claude can read — open tickets, recent error logs, API schemas. Loaded **on demand**, not constantly | **`@` mentions**, like files: `@server:protocol://resource/path` |
| **Prompts** | Reusable context templates the server exposes — e.g. a preamble that loads the client's API docs before any coding task | **Slash commands**: type `/` and they appear as `/mcp__servername__promptname` |

💡 **The invocation syntax is the part the course omits**, and it's what makes resources and prompts real rather than theoretical. If a client asks "how would a developer actually *use* the API schema the server exposes?", the answer is an `@` mention — the same muscle memory they already have for files.

**Scoping** is the fourth dimension: servers can be project-level (one repo), user-level (one developer) or org-level (all developers). Which one depends on whether this is personal setup or a team deployment.

### Installation and Scope

The install pattern is consistent; **where the config lands is what changes.**

```bash
# Browser automation and end-to-end testing (stdio transport)
claude mcp add --transport stdio playwright -- npx @playwright/mcp@latest

# Verify the server loaded and see what tools it exposed
/mcp
```

✅ **The documented syntax**, which is worth learning as a shape rather than memorising per server:

```bash
claude mcp add --transport http <name> <url>     # remote HTTP server
claude mcp add --transport sse  <name> <url>     # remote SSE server
claude mcp add [options] <name> -- <command>     # local stdio subprocess
```

⚠️ **Fact-check — `claude mcp add linear` on its own couldn't be confirmed.** The course gives it as a one-liner for the ticketing example, but every documented form of `claude mcp add` takes **either a URL (with `--transport http`/`sse`) or a command after `--` (for stdio)**. The docs do note that directory-connector servers can be added with `claude mcp add`, so a shorthand may well exist — it just isn't documented in a form I could verify. **Learn the explicit forms**; they always work, and a bare name may not.

**Scope and file placement** — confirmed exactly as the course describes:

| Scope | Flag | File | Reach |
|---|---|---|---|
| **Local** *(default)* | *(none)* | `~/.claude.json` | **This project only** — stored under a `projects` key indexed by path |
| **Project** | `--scope project` | `.mcp.json` | The repo, shared via git |
| **User** | `--scope user` | `~/.claude.json` | All of that developer's projects |

💡 **Local and user scope share a file but not a section.** Both write to `~/.claude.json`; local nests the server under the current project's path, user stores it at the top level. That's why a locally-scoped server "disappears" in another repo — it's still in the file, just keyed elsewhere.

🚨 **Fact-check — org-level deployment does *not* go through `managed-settings.json`.** The course says it does. The documented mechanism is a **standalone `managed-mcp.json`**:

| OS | Path |
|---|---|
| macOS | `/Library/Application Support/ClaudeCode/managed-mcp.json` |
| Linux / WSL | `/etc/claude-code/managed-mcp.json` |
| Windows | `C:\Program Files\ClaudeCode\managed-mcp.json` |

`managed-settings.json` is still involved, but in a different role: it carries the **allowlist/denylist keys** (`allowedMcpServers`, `deniedMcpServers`, `allowManagedMcpServersOnly`) that govern *which* servers may run. **The fixed org-wide server set lives in `managed-mcp.json`; the policy about servers lives in `managed-settings.json`.** Same split as [Lesson 4.3](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#scenario-simulation-permission-architecture-at-apex): definitions in one file, control in the other. Get this wrong on a client call and IT deploys a file that does nothing.

**`/mcp` does more than list servers.** ✅ Confirmed: it shows connected servers with a tool count, flags servers that advertise tools but expose none, toggles servers on and off, reports health (`✔ Connected`, `! Needs authentication`, `✘ Failed to connect`) — **and it's how you complete OAuth login** for remote servers that require it.

### Transports: The Detail the Scenario Turns On

The course only names stdio. The documented set is wider, and one entry carries a warning:

| Transport | Use |
|---|---|
| **HTTP** | **Recommended for remote servers** |
| **stdio** | Local subprocess on the developer's machine |
| **SSE** | Server-Sent Events — **deprecated** |
| **WebSocket** | Persistent bidirectional |

⚠️ **SSE is deprecated**, which matters because a lot of existing MCP documentation and client-side tutorials still lead with it. If a client's platform team proposes an SSE server, HTTP is the current recommendation.

✅ **The stdio claim in the scenario is accurate**: a stdio server runs as a local process and **inherits the machine's own network stack**, including VPN routes. If the laptop can reach an internal Jira, so can the server.

### Three Engagement Archetypes

The Activation Plan's pre-kickoff checklist asks *what MCP servers does this client already use?* These are the categories to inventory:

1. **Ticketing systems** — Jira, Linear, GitHub Issues. Claude pulls ticket context before writing a fix: no copy-paste, no context loss. The "Ticket to PR" pattern starts here. Without it, developers hand-copy ticket descriptions into the session.
2. **Error logs and observability** — OTel, Datadog, Sentry. Claude reads recent traces directly when debugging, compressing the loop between *"error appeared in production"* and *"fix is underway"*. High signal for modernisation work.
3. **Internal systems** — private APIs, internal databases, service catalogues, Confluence, proprietary tooling. These need a custom or client-built server, or a tunnel when the system isn't reachable from the laptop.

⚠️ **"MCP tunnel" — the course uses two names for one thing, and neither is a documented feature.** It says *"MCP tunnel"* here, *"remote MCP relay"* in Lessons 5.2 and 5.3, and the 5.3 body switches between them. **Neither term appears in the documentation**, because what the course describes is standard remote-MCP-server deployment rather than a named feature — see [Lesson 5.3](#lesson-53-reaching-systems-the-laptop-cant), which unpicks this properly.

**Separately, a real feature called MCP Tunnels does exist** (research preview) — an **outbound-only reverse tunnel** requiring no inbound firewall rules. It is **not** what this course teaches, and confusing the two in front of a network team would be an expensive mistake: the course's pattern needs VPN and inbound access; MCP Tunnels exists precisely to avoid needing them.

### The Framing That Lands With Clients

> **MCP is a context amplifier, not a data integration project.**

The business case isn't "Claude can read Jira". It's the workflow: today a developer opens the ticket, reads it, switches to the editor, opens the relevant files, *then* starts typing. **MCP collapses the first two steps** — the ticket context is already in the session, so the developer starts with Claude already oriented.

That framing matters commercially. "Data integration project" invites a procurement cycle and an architecture review. "Fewer context switches per bug fix" is a productivity claim the sponsor can evaluate in a week.

### What Security and Platform Teams Actually Ask

The honest answer depends on **how the server authenticates** — and this is the part to get right, because it's the question that decides whether MCP clears the security review.

| Auth method | What Claude can reach |
|---|---|
| **OAuth-scoped** | Claude acts with **the user's own permissions** — the server surfaces what that user could already access, nothing more. Usually resolves "what can Claude see?" outright |
| **Static API keys / service accounts** | Whatever the *credential* can reach — **which may be broader than the user's own access** |
| **`headersHelper`** | Dynamic headers generated at connection time; scope depends entirely on what the helper mints |

✅ **`headersHelper` is a real configuration key** — documented for servers using *"an authentication scheme other than OAuth, such as Kerberos, short-lived tokens, or an internal SSO."* That makes it directly relevant to the enterprise clients from [Course 3](./Developer%20Package%20-%20Course%203%20Deployment%20Architecture.md#lesson-33-a-proxy-passes-traffic-a-gateway-understands-it), where Kerberos and NTLM already came up as proxy constraints.

> **The line for the client conversation:** *a properly scoped MCP server should not grant access beyond what the user or the configured credential can already reach; it reduces how many context switches developers make to get there.* **Always confirm how the server authenticates and what tools it exposes before deploying to a team** — the qualifier "properly scoped" is doing real work in that sentence.

### What the Lesson Leaves Out

Four documented behaviours that matter on a real deployment:

- **MCP tool output is capped at ~25,000 tokens by default**, with a warning at 10,000, tunable via `MAX_MCP_OUTPUT_TOKENS`. A server that returns large query results will be truncated — the first thing to check when a client says "Claude only sees part of our data".
- **Timeouts are configurable per server** via a `timeout` field in `.mcp.json`, plus `MCP_TOOL_TIMEOUT` and `CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT`. Slow internal APIs need this.
- **MCP tools are deferred by default** — only names and server instructions load at startup, with on-demand discovery via tool search. This is why adding servers doesn't linearly consume context.
- **There's no fixed per-server tool cap** — *"the practical limit is your context window budget."* Useful when a client asks how many servers is too many: the answer is measured in context, not count.

### Exam Focus: MCP Connection Distinctions

- **Three primitives: tools, resources, prompts.** Resources come in by `@` mention; prompts appear as `/mcp__server__prompt` slash commands.
- **The scope determines the file**: project → `.mcp.json`; local (default) and user → `~/.claude.json`, keyed differently. **Org-wide → `managed-mcp.json`, not `managed-settings.json`.**
- **stdio inherits the laptop's network path.** This is the answer whenever a question involves an internal system, a VPN or a no-external-calls policy.
- **OAuth means Claude inherits the user's permissions**; static keys and service accounts may not. Any question about "what can Claude see?" resolves on the auth method.
- **`/mcp` is both the inventory command and the OAuth login path.**
- **MCP is a context amplifier, not an integration project** — the framing, and the likely "best client explanation" answer.

### Scenario Question: The Platform Team's Constraint

**The setup:** Day 3 of the activation. The platform team says *"our security policy blocks external network calls from developer laptops — all traffic stays on the corporate network. We still want Claude Code to reach the internal Jira instance."*

| Option | Verdict | Why |
|---|---|---|
| A · Cloud-hosted MCP server proxying Jira | ✗ | **Still makes an external call from the laptop** — to the proxy. It violates the stated policy while appearing to solve it. |
| B · Skip MCP; developers copy-paste ticket context | ✗ | **Treats a solvable configuration problem as a blocker** and burns the team's first week on manual work. |
| **C · A local stdio MCP server calling Jira over the corporate network** | ✓ **Correct** | The server runs **as a subprocess on the developer's machine**, so it uses whatever network path the laptop already has. If the laptop reaches Jira over the corporate network or VPN, so does the server — **no external calls and no new firewall exceptions.** |

> **The transferable lesson: the transport type is the architectural decision.** A constraint phrased as "no external network calls" sounds like it rules MCP out; it only rules out *remote* transports. Recognising that turns a blocker into a config choice — which is the same instinct Course 3 rewarded when a proxy or gateway turned an apparent dead end into a settings question.

---

## Lesson 5.2: Approved-Server Governance and the MCP Allowlist

*Lesson 2 of 8 · Extensibility*

The CISO's question is always the same: **can developers install any MCP server they want?** The answer is a configuration, not a conversation about trust — and by default, the answer is *yes*, which is why this is Day 0 work.

### Defence in Depth: Where MCP Governance Sits

The course places MCP allowlisting inside a five-layer security model:

| Layer | Contents | Owner |
|---|---|---|
| 01 · Identity & environment | SSO, SCIM provisioning, RBAC, network access controls | The client's own infrastructure |
| **02 · Platform & runtime** ← *this lesson* | Surfaces, sandboxes, egress, connector consent. **MCP allowlisting lives here** | Joint — Anthropic runs the platform, your org sets the policy |
| 03 · Runtime safety | Classifiers, per-surface system prompts, usage policy enforcement | Anthropic |
| 04 · Model safety | Safety trained into the weights — Constitutional AI, RLHF, trained-in refusal. **The layer no system prompt can undo** | Anthropic |
| 05 · Observability & audit | Audit logs, Compliance API, OpenTelemetry, analytics | Cuts across all layers; feeds the client's SIEM |

⚠️ **Fact-check — this five-layer model isn't a documented Anthropic framework.** It doesn't appear in the security documentation, which organises the same ground differently (permission architecture, built-in protections, specific threat mitigations). **Treat it as course/GTM framing, not Anthropic doctrine** — useful for structuring a security conversation, but don't attribute it to Anthropic's published security model in front of a client's security team who may go looking for it.

The framing itself is genuinely useful, though, and worth keeping: **you're not asking the client to trust Claude with ungoverned connector access.** You're showing them where their policy levers sit within a stack whose other four layers run regardless of what any developer installs.

### Two Control Planes

Most clients conflate these, which is exactly why the CISO's question has a nuanced answer. There are **two separate mechanisms**, and they do different jobs.

| | **Deployment** | **Filtering** |
|---|---|---|
| **File** | `managed-mcp.json` | `allowedMcpServers` in `managed-settings.json` |
| **What it does** | Pushes a **fixed set** of servers to every user automatically — no user action required | Controls which servers developers may add **themselves** |
| **Strength** | **Exclusive control**: *"Claude Code loads only the servers that file defines. Users cannot add, modify, or use any other MCP servers"* | Permissive within a boundary |

🚨 **Deploying `managed-mcp.json` is the stronger control by a wide margin** — it doesn't filter what developers add, it removes their ability to add anything at all. The course presents the two as parallel options; they're better understood as *"decide the whole set for them"* versus *"let them choose within a list"*. For a regulated client, that distinction is the conversation.

⚠️ **On restricting user installs, the course's terminology is wrong.** It says the admin *"sets the override policy to deny in `managed-settings.json`"*. **There is no "override policy" key.** The three documented mechanisms:

1. **Deploy `managed-mcp.json`** → exclusive control, users can use nothing else.
2. **Set `allowManagedMcpServersOnly: true`** → user, project and local *allowlists are ignored*, so developers can't broaden what you permit.
3. **Use `deniedMcpServers`** → block specific servers by URL or command.

### The Day 0 Allowlist Configuration

The 30-Day Activation Plan lists MCP allowlist setup as a **minimum org-level Day 0 prerequisite**, alongside SSO/SCIM and spend reporting. Not optional.

✅ **The course's config block is correct in every structural detail** — verified, so it's safe to hand to a client's platform team:

```json
{
  "allowManagedMcpServersOnly": true,
  "allowedMcpServers": [
    { "serverUrl": "https://api.github.com/*" },
    { "serverUrl": "https://linear.app/mcp/*" },
    { "serverCommand": ["npx", "-y", "@playwright/mcp@latest"] },
    { "serverUrl": "https://*.client-internal.com/*" }
  ]
}
```

- ✅ **Entries must be objects, not bare strings** — the course flags this and it's right.
- ✅ **`serverUrl` and `serverCommand` are the correct property names**, and `serverCommand` takes an array.
- ✅ **Wildcards are supported anywhere in the pattern**: *"`https://*.example.com/*` matches any subdomain of `example.com`."*

🚨 **The default is wide open.** *"By default, anyone running Claude Code can connect any MCP server they choose."* And without `allowManagedMcpServersOnly`, *"allowlists from every settings source merge, including a user's own settings, so a user can broaden what your allowlist permits."* **An allowlist without that flag is advisory — the developer can simply add to it.**

💡 **The precise semantics of the flag**, which is sharper than the course's "prevents unapproved installs": when `true`, **allowlists from user, project and local settings are ignored** — only the managed allowlist counts. **The denylist still merges from all sources.** Same asymmetry as permission rules in [Lesson 4.3](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#permission-evaluation-order-deny-ask-allow-default): restrictions accumulate, permissions don't.

💡 **Evaluation order:** merge the lists → check the denylist → check the allowlist. Deny wins, as everywhere else in Claude Code.

### Engagement Rhythm: A Standing Review Process

The initial allowlist won't cover what the team needs by Week 3. **Build the review process in Week 1** so requests don't stall the engagement.

| When | What happens |
|---|---|
| **Pre-kickoff** | Consultant and CoE lead **inventory the servers the team already uses**. These go onto the approved list with no new evaluation. Unvetted ones get flagged for review. |
| **Day 0** | Load the approved list into `managed-settings.json` with IT or the platform team, confirm egress domains, set the user-install policy. **Share the inventory 48 hours ahead** so the meeting is a confirmation, not a first review. Should take under an hour. |
| **Weekly** | Connector approvals go on the standing CoE agenda. **The CoE lead owns the decision**; security reviews the egress domain for anything non-standard. **Same-week turnaround, not same-month.** |

> **The design goal: Day 0's allowlist call should be a confirmation of known tools, not a discovery session.** That's what the pre-kickoff inventory buys you, and it's why the inventory question appears in the Course 5.1 archetypes.

### Exam Focus: MCP Governance Distinctions

- **The default is unrestricted.** Any developer can connect any server. Every governance question starts from there.
- **`allowManagedMcpServersOnly: true` is what makes an allowlist enforceable.** Without it the list is advisory and merges with the developer's own.
- **`managed-mcp.json` = exclusive control; `allowedMcpServers` = filtered choice.** Deployment versus filtering, two separate planes — configure both.
- **Deny always beats allow, and denylists still merge even when allowlists don't.**
- **Governance is Day 0, alongside SSO/SCIM and spend reporting** — never a Week 4 "lock it down later" task. Retrofitting after habits form is harder than starting clean.
- **The two independent layers are *what can be installed* (allowlist) and *where it can call* (egress).** A server can be installed and still fail at the network boundary.

### Check Your Understanding: Four True/False Statements

| # | Statement | Answer | Why |
|---|---|---|---|
| 1 | With default settings, developers can install any MCP server locally regardless of the org allowlist | **True** | Confirmed verbatim: *"by default, anyone running Claude Code can connect any MCP server they choose."* `allowManagedMcpServersOnly: true` is what turns the list from advisory to enforced. |
| 2 | Egress domain allowlists can block calls to non-approved hosts even if an unapproved server is installed | **True** *(per the course)* | The defence-in-depth point: the layers work independently. **See the caveat below.** |
| 3 | The MCP allowlist is a Week 4 task — let the team experiment freely first | **False** | It's an explicit **Day 0** prerequisite. "Experiment freely first" creates exactly the exposure the client is trying to avoid. |
| 4 | An OAuth-scoped MCP connection means Claude can only reach what the authenticated developer is already authorised to reach | **True** *(per the course)* | *"If a developer can't read a private repo, neither can Claude via MCP."* **See the caveat below.** |

⚠️ **Two of these answers are safe for the exam but need care in front of a CISO.**

**On statement 2** — whether Claude Code's `sandbox.network.allowedDomains` actually constrains an MCP server's traffic **is not documented**. A stdio server runs as a *separate subprocess* using the host's network stack (established in [Lesson 5.1](#transports-the-detail-the-scenario-turns-on)), so host-level firewall and proxy rules certainly constrain it — but that's the client's network doing the work, not necessarily Claude Code's sandbox. **Attribute the control to the client's egress controls, which is defensible, rather than to the sandbox setting, which isn't documented for this case.**

**On statement 4** — this is architecturally sound and it's how OAuth works, but **the documentation does not state the scope-limiting guarantee in those words.** The docs describe *how* OAuth authenticates per user; they don't publish "Claude can only access what the developer can" as a security commitment. Answer **True** on the exam. In a security review, present it as *how the OAuth flow works* rather than as a documented Anthropic guarantee — because a CISO who asks for the citation will not find one.

### Applied Scenarios: Three Moments in an Engagement

**Setup:** you're leading a 30-day financial services activation. The client has an active MCP allowlist and a CoE governance meeting every Thursday.

**Situation 1 — Pre-kickoff.** A developer mentions they rely on a Confluence MCP server daily. What should have happened with that information?

| Option | Verdict | Why |
|---|---|---|
| A · Note it as a developer preference for local install on Day 1 | ✗ | Puts a daily-use tool outside the policy on day one. |
| B · Wait for the developer to raise it at CoE in Week 1 | ✗ | Creates a gap where they either work without MCP context or install outside policy. |
| **C · Add it to the pre-kickoff MCP inventory** | ✓ **Correct** | Servers the team already uses go straight onto the approved list **without a new security evaluation** — that's the entire point of the inventory. **Day 0 should be a confirmation of known tools, not a discovery session.** |

**Situation 2 — Day 0.** IT says security needs two more weeks to evaluate Playwright. The developer cohort onboards tomorrow.

| Option | Verdict | Why |
|---|---|---|
| **A · Launch with approved servers, log Playwright as pending** | ✓ **Correct** | **Day 0 needs a *safe* allowlist, not a *complete* one.** Launch on schedule, add Playwright to the next CoE agenda once IT signs off. |
| B · Delay the cohort until Playwright is approved | ✗ | **Hands your engagement's first impression to an evaluation timeline you don't control.** |
| C · Add it without approval — testing tools are low risk | ✗ | Bypasses the process the client's security team *just endorsed*. The risk isn't Playwright; it's the precedent. |

**Situation 3 — Week 2.** A developer needs a Figma MCP server for a design handoff due Friday. CoE meets Thursday.

| Option | Verdict | Why |
|---|---|---|
| A · Local install now, retroactive approval Thursday | ✗ | **Quietly undermines the policy the CISO signed off on** — and if local installs still work, that's a governance gap to close, not a workaround to use. |
| B · Go directly to security for same-day approval | ✗ | Creates a parallel process that will eventually conflict with the governance structure you built. |
| **C · Thursday CoE agenda, install if approved before Friday** | ✓ **Correct** | **Same-week turnaround is the target the Activation Plan sets, and CoE exists for exactly this.** Thursday approval, Friday use — the deadline is met *through* the process, not around it. |

> **The through-line across all three:** the governance process only works if it's fast enough to use. Every wrong answer here is either bypassing the process or letting it become the bottleneck that justifies bypassing it. **Same-week turnaround is what makes "no local installs" a reasonable ask.**

---

## Lesson 5.3: Reaching Systems the Laptop Can't

*Lesson 3 of 8 · Extensibility*

The allowlist from [Lesson 5.2](#lesson-52-approved-server-governance-and-the-mcp-allowlist) controls what can be *approved*. This lesson is about what's actually *reachable* — a different problem with a different answer.

### The Last-Mile Problem

It comes up on nearly every enterprise engagement. A developer needs Claude Code to reach an internal REST API, a database, or a private service. **The system is legitimate and already approved for MCP access** — but it only accepts connections from inside the corporate network, and Claude Code is running on a laptop that can't reach it.

Without a bridge, the developer copies API responses into the session by hand. Fine for a one-off; unsustainable for a team, and it defeats the point of the MCP connection entirely.

### What the Pattern Actually Is

🚨 **Fact-check — "remote MCP relay" is not a feature, and the course uses three names for it.** It says *"MCP tunnel"* in Lesson 5.1, *"remote MCP relay"* in 5.2, and switches between both in this lesson's own body. **Neither term appears in the documentation.**

What the course actually describes is **standard remote-MCP-server deployment**: run an MCP server *inside* the corporate network where it can reach the internal system, expose it over HTTP, and have developers connect to that endpoint over VPN. That's a legitimate and common architecture — it just isn't a product feature with a name, and asking a client's platform team to "set up the relay" will produce blank looks.

⚠️ **Do not confuse this with MCP Tunnels, which is a real and different thing.** The distinction matters architecturally, not just terminologically:

| | **This lesson's pattern** | **MCP Tunnels** *(research preview)* |
|---|---|---|
| **What it is** | An ordinary remote MCP server hosted inside the network | Anthropic-managed **outbound-only reverse tunnel** |
| **Network requirement** | **Needs VPN and inbound access** to the endpoint | **No inbound firewall rules**, no VPN |
| **Who runs it** | The client | Anthropic infrastructure, initiated outbound from the client's network |

**They solve the same problem in opposite directions.** If a client's objection is *"we won't open inbound access for developer laptops"*, this lesson's pattern doesn't help and MCP Tunnels is the thing to investigate. Getting that backwards in a network conversation would be expensive.

> **The useful analogy the course does offer:** the pattern is a reverse proxy or API gateway — it sits between the client and the target system, and only the defined protocol passes through.

### When to Use It — and When Not To

**The relay adds latency and a point of failure. Don't use it when a direct connection works.**

| Use a **direct** connection | Use the **in-network server** pattern |
|---|---|
| SaaS tools with public endpoints (GitHub, Linear, Slack) | Internal APIs that only accept requests from specific subnets |
| Anything the developer's machine can already reach, including over VPN | Air-gapped environments |
| `claude mcp add` and you're done | Systems where the client won't open a firewall rule for developer laptops |

The second column's real benefit: **the internal system is never exposed directly to every developer laptop** — only the MCP server is.

### Configuration

Deploy the MCP server inside the network, expose it over HTTP, and point `.mcp.json` at it:

```json
{
  "mcpServers": {
    "internal-api": {
      "type": "http",
      "url": "https://mcp.client-internal.com/mcp"
    }
  }
}
```

```bash
claude mcp add --transport http internal-api https://mcp.client-internal.com/mcp
```

⚠️ **Two corrections to the course's version of this config.**

**First, the course uses SSE** — `"type": "sse"` and `--transport sse`. The syntax is valid, but *"the SSE transport is deprecated. Use HTTP servers instead, where available."* Standardising a client's internal endpoint on SSE today is building on a deprecated transport, so both examples above use HTTP.

**Second — and this is the one that will bite someone — the JSON key is `type`, not `transport`.** ✅ The course gets this right, but it's worth stating explicitly because **the CLI and the config file use different words for the same idea**: `--transport http` on the command line, `"type": "http"` in `.mcp.json`. Muscle memory from one will produce a broken config in the other. (`streamable-http` is accepted as an alias for `http`.)

✅ The rest of the shape is confirmed: top-level `mcpServers`, per-server `url`.

### Authentication to an Internal Endpoint

✅ **All three of the course's options are documented.**

| Method | Config |
|---|---|
| **OAuth** | Works with HTTP servers that support it; complete the flow with `/mcp` |
| **Static headers** | CLI: `--header "Authorization: Bearer your-token"` · JSON: `"headers": {"Authorization": "Bearer YOUR_TOKEN"}` |
| **`headersHelper`** | `"headersHelper": "/opt/bin/get-mcp-auth-headers.sh"` — a command that mints headers at connection time, for **Kerberos, short-lived tokens or internal SSO** |

💡 **`headersHelper` is the enterprise answer**, and it connects directly to [Course 3's proxy material](./Developer%20Package%20-%20Course%203%20Deployment%20Architecture.md#lesson-33-a-proxy-passes-traffic-a-gateway-understands-it): Kerberos and NTLM were the auth schemes a corporate proxy couldn't speak natively. Here, a helper script bridges the same gap for MCP — and because it runs per connection, it handles short-lived tokens that a static header can't.

### What the Platform Team Needs to Hear

The course's script for the security objection:

> *"The MCP server carries only MCP protocol traffic — tool call requests and responses. It does not give Claude Code general network access to the internal environment. The MCP server running inside the network controls exactly which tools and resources are exposed. **The security boundary is at the MCP server.**"*

⚠️ **This is architecturally sound but not a documented guarantee.** The docs describe how servers are configured and authenticated; they don't publish "carries only MCP protocol traffic" as a formal security property. **Same caution as the OAuth claim in [Lesson 5.2](#check-your-understanding-four-truefalse-statements)** — and the same handling: give the reasoning as *design rationale*, which is exactly what it is, rather than as a documented Anthropic commitment. It's a strong argument on its merits; it just isn't a citation.

🚨 **The gap the course doesn't mention, and it's material for exactly this client.** There is **no documented guidance on TLS or certificate handling for internal HTTPS endpoints** — nothing on custom CA certificates, self-signed certs or corporate PKI for MCP connections. That's a real problem for enterprises, because **Course 3 established that TLS-inspecting proxies are standard in regulated environments** and that the fix there was `NODE_EXTRA_CA_CERTS`. An internal MCP endpoint behind corporate PKI will hit the same class of certificate error, and the MCP docs don't say how to resolve it. **Raise it as a known unknown during setup rather than discovering it live in the install clinic.**

💡 **Documented operational behaviour worth knowing:** connection and capability discovery each retry **up to three times with backoff**; failed servers show as `✘ Failed to connect` in `/mcp` with manual retry available; timeouts are set globally with `MCP_TIMEOUT` or per server with a `timeout` field in milliseconds. Internal APIs are often slow enough to need that last one.

### Exam Focus: Relay Pattern Distinctions

- **The relay solves *reachability*; the allowlist solves *approval*; `managed-mcp.json` solves *distribution*.** Three different problems — most scenario questions here are really asking which one you're looking at.
- **Don't use it when a direct connection works.** SaaS with a public endpoint never needs it, and the added latency and failure point are the stated reasons.
- **The security answer is "it carries only MCP protocol traffic — the boundary is at the MCP server."** That's the graded response to the pushback, even though it isn't a documented guarantee.
- **Explain before conceding.** The objection is usually a misunderstanding of what the pattern carries; removing it leaves developers unable to reach the system at all.
- **Log review doesn't answer an architectural question.** Retrospective visibility addresses a different concern from "what flows through this now".
- **Auth options: OAuth, static headers, `headersHelper`** — the last for Kerberos, SSO and short-lived tokens.

### Scenario Questions: Which Case, and the Pushback

**Question 1 — which situation calls for the pattern?**

| Option | Verdict | Why |
|---|---|---|
| A · GitHub for PR history and code context | ✗ | **SaaS with a public endpoint** — a direct MCP connection works. Adding a relay buys latency and complexity for nothing. |
| **B · An internal Confluence reachable only from inside the corporate network** | ✓ **Correct** | **The canonical case**: approved and legitimate, but unreachable from the laptop. Deploy the server inside the network, expose it, connect over VPN. |
| C · Rolling an approved Linear server out to every developer | ✗ | That's a **distribution** problem, and the answer is `managed-mcp.json`. The relay solves **reachability**. Different decisions. |

**Question 2 — the platform security lead says:** *"We can't allow Claude Code to make calls through a tunnel. We don't know what traffic is flowing through it."*

| Option | Verdict | Why |
|---|---|---|
| A · Agree and remove it | ✗ | Leaves developers unable to reach the system at all. **The concern is usually based on a misunderstanding — explain before conceding.** |
| **B · Explain what it actually carries** | ✓ **Correct** | Tool calls and responses, nothing more. **It is not a VPN and it opens no general network path.** That distinction resolves the objection in most cases. |
| C · Tell them to raise a security exception and review logs afterwards | ✗ | **Log review answers a different question.** They're asking what flows *now*, not what can be audited later. Resolve the architecture first; monitoring is a separate, subsequent conversation. |

> **The pattern in both answers: identify which problem you're actually solving, then answer that one.** Question 1 separates reachability from distribution; question 2 separates architecture from monitoring. **Answering the adjacent question — however competently — is the wrong move in each case.**

---

## Lesson 5.4: Skills — Expertise Claude Loads Only When Relevant

*Lesson 4 of 8 · Extensibility*

Three weeks into an activation, the engineering team wants Claude Code to follow their internal API documentation standard every session. Without a Skill, Claude has to be told each time. With one, it never has to be told again.

**A Skill is a folder of files — instructions, scripts, templates — giving Claude a specific, reusable capability.** The critical property: **Claude loads a Skill only when it's relevant.** A Skill that isn't needed for the current task adds no overhead, because it simply isn't loaded.

### The Concept: Two Categories

| | **Capability Skills** | **Knowledge Skills** |
|---|---|---|
| **What they solve** | Things Claude can't do well without specialised instructions | Organisation-specific workflows and standards |
| **Examples** | Office files in the client's format, complex PDF layouts, proprietary output templates | Coding conventions, compliance language, PR requirements, post-mortem format, brand guidelines |
| **Activation** | A PDF Skill stays dormant while a developer writes tests; it activates when a formatted document is asked for | Activates when someone writes a function signature |

> **The pattern that makes Skills valuable:** a Skill turns a document nobody reads consistently into something Claude applies automatically. **The client's TypeScript standard, their PR template, their security checklist — these already exist. They're just not in Claude's context.** A Skill puts them there.

### Skill Anatomy

The minimum viable Skill is a folder with one file:

```
my-skill/
└── SKILL.md      ← required
```

`SKILL.md` has two parts: **YAML frontmatter** (metadata Claude reads first) and **the body** (instructions loaded if the Skill is relevant).

```markdown
---
name: API Documentation Standards
description: Apply client's internal REST API documentation format
             when writing or reviewing any endpoint specification
---

## Overview
[Instructions Claude follows when this skill loads]

## Format Requirements
[Specifics: header format, field definitions, required fields]

## Example
[One worked example of a compliant spec]

Read ./endpoint-template.yaml for the full schema
```

⚠️ **Fact-check — `name` is a display label, not the invocation name.** The course's title-case-with-spaces value is *valid*, but it only sets *"the display label shown in skill listings"*. **The command comes from the directory name**, so this Skill would be invoked as `/api-documentation-standards` from a folder named `api-documentation-standards/`. Name the *directory* deliberately — lowercase and hyphenated — because that's what developers will type.

💡 **`description` has a hard limit: 1,536 characters**, counted together with the optional `when_to_use` field, after which the skill listing truncates. **Put the key use case first** — anything past the cut simply isn't there when Claude decides relevance.

**Richer structure**, with reference material Claude reads only when needed:

```
api-docs-skill/
├── SKILL.md
├── endpoint-template.yaml   ← loaded on demand
├── example-spec.yaml        ← loaded on demand
└── apply_template.py        ← run if needed
```

✅ **Bundled executable scripts are confirmed** — *"Skills can bundle and run scripts in any language."* The documented pattern uses `${CLAUDE_SKILL_DIR}` in both the skill body and `allowed-tools`, e.g. `Bash(${CLAUDE_SKILL_DIR}/scripts/render.sh *)`, which lets Claude run the bundled script **without extra permission prompts**. That last detail is what makes a Capability Skill feel seamless rather than interrogative.

### Progressive Disclosure: How Claude Decides What to Load

✅ **Confirmed as the course teaches it.**

| Step | What Claude sees | Result |
|---|---|---|
| **1 · Scan** | **Name + description only**, loaded at startup | Decides: relevant to this task? |
| **2 · Load** | The **full `SKILL.md` body** | Reads instructions and examples |
| **3 · Fetch** | **Linked bundled files**, if needed | Templates, specs, scripts |

> *"Skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked."*

🚨 **This is why the description is the most important line you'll write.** If it doesn't accurately describe *when* to use the Skill, Claude won't load it when it should — or will load it when it shouldn't. It is a functional trigger, not documentation.

✅ **The engagement consequence holds:** a library of 10–20 specialist Skills doesn't degrade performance on every task. **Overhead is proportional to relevance, not to the number installed.** Only the descriptions (a few hundred characters each) are ever loaded unconditionally.

**Contextual loading is the default, not the only path.** Users can invoke a Skill directly with `/skill-name`, which always works. The frontmatter fields from [Lesson 4.4](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#frontmatter-more-fields-than-the-course-names) control the rest:

| Setting | User can invoke | Claude can invoke | Description in context |
|---|---|---|---|
| *(default)* | Yes | Yes | Yes |
| `disable-model-invocation: true` | Yes | **No** | **No** |
| `user-invocable: false` | **No** | Yes | Yes |

💡 **`paths` is the field the course omits**, and it's a third lever on activation: it limits a Skill to matching file patterns, so a frontend-design Skill activates only when editing `.tsx` files. Useful when a description alone would over-trigger.

### Anthropic's Skills Library — Check Before You Build

The course says *"don't build Skills from scratch if the client or Anthropic's marketplace already has one — check first."* Here's where to actually check.

✅ **Anthropic publishes an official, open-source skills repository at [`github.com/anthropics/skills`](https://github.com/anthropics/skills)** — Apache 2.0 licensed. It contains the **Document Skills** (PDF, Word/DOCX, PowerPoint/PPTX, Excel/XLSX) plus Creative & Design, Development & Technical, and Enterprise & Communication sets. These are the same pre-built skills available on **paid Claude.ai plans**.

🚨 **Install them through the plugin marketplace, not by cloning into `.claude/skills/`:**

```
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

Cloning into `.claude/skills/` is the route for *custom* skills you author yourself. Anthropic's published skills are distributed as **plugins**, which is also how they stay updateable.

⚠️ **Two precision points worth carrying into a client conversation.** First, **there is no separate "skills marketplace"** — the course's phrasing implies one, but skills are distributed through the **plugin** marketplace mechanism, and there's no dedicated skills-browsing interface. Second, the built-in skills on paid Claude.ai plans are **available to enable**, not automatically active in every conversation.

### Three Skill Patterns on an Engagement

The pre-kickoff discovery checklist asks what Skills, MCPs and plugins the client already has. **What you don't find, you build.**

| Pattern | Trigger | Fix |
|---|---|---|
| **1 · Refined through experience** | Repeated task, established quality standard, **inconsistent output across the team** | Encode the standard as instructions |
| **2 · Quality depends on materials** | The reference exists but **isn't reaching Claude reliably** | Bundle the reference; Claude reads it on demand |
| **3 · Capability gap** | Claude **can't do the task well at all** without specialised instructions | Bundle schema, worked example, and scripts |

**Timing:** skills inventory at pre-kickoff, depth work in Week 2, packaged into the team plugin by Week 4.

### Worked Example: One Client, Three Opportunities

A UK financial services firm, 50-person engineering team, Week 2 of a 30-day activation:

1. **Post-incident reports** — two senior engineers write them in the risk committee's format; juniors copy it imperfectly; Claude produces inconsistent severity classifications. **Pattern 1** → encode the severity rubric and required fields.
2. **A 90-page API security checklist** — reviewers paste relevant sections manually every time. **Pattern 2** → bundle the checklist as a reference file that loads when Claude reviews an endpoint.
3. **ISO 20022 XML payment messages** — Claude invents field names that fail schema validation. **Pattern 3** → give it the schema, required fields and a worked example.

### Exam Focus: Skill Distinctions

- **Progressive disclosure: description → body → bundled files.** Only descriptions load unconditionally, which is why library size doesn't cost per-task performance.
- **The description is the trigger, not decoration.** The single highest-leverage authoring decision, and the answer to "why isn't my Skill loading?"
- **Distinguishing the three patterns is the graded skill.** *Consistency* problem → Pattern 1. *Access* problem → Pattern 2. *Capability* problem → Pattern 3. The scenarios below all turn on reading the symptom correctly.
- **Skills can bundle and execute scripts** — the mechanism behind Capability Skills.
- **`name` is the display label; the directory name is the command.**
- **Check Anthropic's library before building** — `github.com/anthropics/skills`, installed via the plugin marketplace.

### Check Your Understanding: Three True/False Statements

| # | Statement | Answer | Why |
|---|---|---|---|
| 1 | Claude loads every installed Skill's full `SKILL.md` on every task | **False** | Progressive disclosure: descriptions first, full body only when relevant. **A library of 20 Skills adds no per-session overhead.** |
| 2 | A Skill can include executable scripts Claude runs as part of the workflow | **True** | Python, shell, anything. The `SKILL.md` says when and how to use them — the mechanism behind Capability Skills. |
| 3 | The `description` field is cosmetic | **False** | **It's the trigger.** A vague description means the Skill won't load when it should. |

### Scenario Questions: Identifying the Pattern

**Question 1 — the catalogue in someone's clipboard.** Three developers each paste the same 60-page internal service catalogue into their sessions, each maintaining a personal trimmed copy, and the versions are drifting.

| Option | Verdict | Why |
|---|---|---|
| A · Pattern 1 — inconsistent documentation writing | ✗ | **The symptom isn't inconsistent writing, it's inconsistent *access*.** Pattern 1 applies when a known standard isn't applied uniformly. |
| **B · Pattern 2 — reference material isn't reaching Claude reliably** | ✓ **Correct** | The catalogue exists and is used; **the problem is reliability.** Personal copies drift, and the paste step gets skipped under deadline pressure. Bundling it means one canonical source, loaded on demand. |
| C · Pattern 3 — Claude needs the architecture taught from scratch | ✗ | Nothing needs inventing; the catalogue already exists. Pattern 3 is for knowledge **no existing document captures**. |

**Question 2 — post-mortems scored differently every time.** Two engineers ran the same incident through Claude and got P2 and P4. The team has a severity rubric in their runbook.

| Option | Verdict | Why |
|---|---|---|
| **A · Pattern 1 — repeated task, established standard, inconsistent output** | ✓ **Correct** | All three signals present. Encoding the rubric means **the same criteria apply regardless of who runs it.** |
| B · Pattern 2 — bundle the runbook as a reference | ✗ *(defensible)* | **Bundling leaves Claude to interpret severity from prose, so the variation continues.** Pattern 2 solves a *loading* problem; this is a *consistency* problem. The fix is encoding the rubric as instructions. |
| C · Pattern 3 — missing domain knowledge | ✗ | Claude writes good post-mortems already. Variation signals an unapplied standard, not a capability gap. |

**Question 3 — the schema Claude has never seen.** Claude produces well-structured ISO 20022 XML with wrong field names and missing nested elements. Every test fails validation.

| Option | Verdict | Why |
|---|---|---|
| A · Pattern 1 — inconsistent generation | ✗ | **The output is consistently *wrong*, not inconsistent.** Pattern 1 applies when Claude can do the task but quality varies. |
| B · Pattern 2 — bundle the spec as a reference | ✗ *(defensible)* | Would help, but isn't enough: **Claude can't navigate a 200-page XML spec on demand to find the right fields.** |
| **C · Pattern 3 — capability gap** | ✓ **Correct** | Plausible-looking XML that fails validation means Claude is working from **general XML knowledge, not the actual spec**. Give it the schema, annotated field requirements and a complete worked example — *"the equivalent of briefing an engineer who has never seen this format before."* |

> **The discriminator across all three: read the symptom, not the artefact.** Drifting copies = access. Same task, different answers = consistency. Consistently wrong output = capability. **Questions 2 and 3 both have a plausible Pattern 2 distractor**, and in both the giveaway is that making material *available* wouldn't fix what's actually broken.

---

## Lesson 5.5: Authoring a Skill Claude Actually Loads

*Lesson 5 of 8 · Extensibility*

The failure mode is common and quiet: a developer builds a well-structured Skill, commits it, and Claude never loads it. **The instructions are fine. The description isn't.**

### The Description Is the Trigger

Claude reads the `description` in the frontmatter to decide relevance **before loading any instructions**. Vague means it won't load when it should; over-broad means it loads on every task and burns context.

| ✗ Vague — won't trigger | ✓ Precise — triggers correctly |
|---|---|
| `description: Apply PR format` | `description: Apply the client's internal PR description format when creating or reviewing pull request descriptions. Includes required fields: summary, testing plan, reviewer checklist, and linked ticket.` |
| Claude doesn't know when "PR format" applies — **there's no explicit trigger condition** | The trigger is explicit, and Claude knows what it will find when it loads |

**The course's three rules:**

1. **Name the trigger condition** — *"when creating or reviewing pull request descriptions"*. Explicit, not implied.
2. **Name the output or context** — what does the Skill produce or apply?
3. **Mention key materials** — distinctiveness helps Claude choose between similar Skills.

✅ **The documentation broadly agrees**, though it phrases the job differently: the description is *"what the skill does and when to use it"*, and the guidance is to **put the key use case first** — because the listing truncates at 1,536 characters, so anything past the cut isn't there when relevance is judged.

💡 **The field the course never mentions, which changes how you write rule 1: `when_to_use`.** The docs split the job — `description` carries *what it does and when*, while `when_to_use` holds *"additional context… such as trigger phrases or example requests."* So the trigger phrasing and example requests belong there, with the core purpose in `description`. The two share the 1,536-character budget.

⚠️ **Rules 2 and 3 are the course's own craft advice, not documented guidance** — sound advice, and rule 3 in particular addresses a real problem the docs don't cover (how to keep two similar Skills from colliding). Just don't present them as documented requirements. There's also **no documented "third person" requirement** for descriptions, if you've seen that convention elsewhere.

### Five Authoring Principles

| Principle | Status |
|---|---|
| **Keep it focused** — one Skill per workflow. Don't bundle coding standards, PR format and security review into one file | ⚠️ Course advice, not documented |
| **Start simple** — core guidance first, expand from real usage. *"The gaps that show up in practice are better guides than the gaps you anticipate"* | ⚠️ Course advice |
| **Use examples** — one worked example beats three paragraphs of rules | ⚠️ Course advice, but aligned with the documented *"state what to do rather than narrating how or why"* |
| **Test incrementally** — verify the simple version before building a complex multi-file Skill. **A Skill that fails silently is worse than no Skill** | ✅ Supported — the docs have a full evaluate-and-iterate workflow |
| **Version your Skills** — client standards change; treat Skills like code | ✅ Documented: *"Project skills: commit `.claude/skills/` to version control"* |

🚨 **A documented size limit the course omits: keep `SKILL.md` under 500 lines**, moving detailed reference material into separate files. Note this is a *different* budget from CLAUDE.md's 200-line target ([Lesson 4.2](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#writing-instructions-that-actually-work)) — and the reason differs too. CLAUDE.md is capped because it loads **every session**; SKILL.md gets more room because it loads **only when relevant**.

### Worked Example: A TypeScript Documentation Skill

**Step 1 — Identify the trigger.** *"When writing or reviewing TypeScript function signatures, API endpoints, or service interface documentation."*

**Step 2 — Write the description.**

```yaml
description: Apply the client's TypeScript documentation standard when
             writing or reviewing function signatures, API endpoints,
             or service interfaces. Includes JSDoc format, required
             fields, and example patterns.
```

**Step 3 — Write the `SKILL.md` core.** State the format, show one complete example, list required fields, and **link to the reference rather than embedding it**.

```markdown
---
name: TypeScript API Documentation Standard
description: Apply the client's TypeScript documentation standard...
---

## Format
All functions and endpoints must use JSDoc with the following
required fields: @param, @returns, @throws, @example.

## Example
[One complete compliant function signature with JSDoc block]

## Required fields
[List of fields and their formats]

Read ./spec-template.yaml for the full endpoint schema.
```

**Step 4 — Bundle the reference file.**

```
api-docs-skill/
├── SKILL.md
└── spec-template.yaml   ← full schema, loaded on demand
```

**Step 5 — Test.** Request *"document this endpoint"* and check two things separately:

> **The diagnostic rule, and it's the most useful line in the lesson:** **if Claude didn't load the Skill, fix the *description*. If it loaded but produced the wrong output, fix an *instruction*.** Two different failures with two different fixes — and confusing them is why people rewrite instructions that were never the problem.

### The Skill-Creator Shortcut

The course suggests prompting: *"Build a Skill for [task]. Here are 5 examples."* Claude generates the folder structure, `SKILL.md` and example files. That works, and it has a genuine merit the course names well — **the description will reflect how Claude actually interprets the task**, which is precisely the thing you're trying to get right.

💡 **There is also an official `skill-creator` plugin, and it does something different and arguably more valuable:**

```
/plugin install skill-creator@claude-plugins-official
```

⚠️ **It is not a scaffolder.** It's for **evaluating and iterating on Skills you already have** — it generates should-trigger and should-not-trigger prompts, tunes descriptions and produces benchmark reports. Invoke it conversationally: *"evaluate my summarize-changes skill with skill-creator"*.

**So use both, for different jobs:** the ad-hoc prompt to draft a Skill from examples, and the official plugin to test whether its description actually fires on the right tasks and stays quiet on the wrong ones. That second step is exactly the failure this lesson opens with, and the plugin automates it.

### Diagnosing a Skill That Won't Load

The lesson poses the problem — *"Claude never loads it"* — but never says how to tell what's happening. Three documented tools close the gap:

| Tool | What it gives you |
|---|---|
| **`/skills`** | The skills menu — view loaded Skills and toggle visibility |
| **`/context`** | A **Skills row** reporting the size of the listing after the budget is applied, *"so it matches what the model receives"* |
| **Debug-configuration guide** | The documented route to *"diagnose why a skill isn't appearing or triggering"* |

**Documented troubleshooting matches the course's fix rule:** if a Skill isn't triggering, *make the description more specific* and verify it appears in `/context`. If it triggers **too often**, the documented answer is `disable-model-invocation: true`, making it manual-only — a fix the course doesn't mention despite warning about over-broad descriptions.

🚨 **`/context` is the tool that turns "Claude never loads it" from a guess into a diagnosis.** If the Skill isn't in the listing at all, it's a discovery or budget problem, not a description problem — and no amount of rewriting the description will help.

### Exam Focus: Authoring Distinctions

- **The description is the trigger.** Any question about a Skill not loading resolves here.
- **A good description names the trigger condition, the output, and something distinctive.** Distinctiveness is what separates two similar Skills.
- **Didn't load → description. Loaded but wrong → instruction.** The cleanest diagnostic in the course.
- **Consistent wrong behaviour is fixed by an explicit rule, not more examples.** Claude applies written constraints directly; it does not reliably infer a prohibition from example patterns.
- **`SKILL.md` under 500 lines**; move detail into bundled files.
- **Over-triggering has a documented fix**: `disable-model-invocation: true`.

### Check Your Understanding: Which Description Triggers?

A developer says *"document this endpoint."* Which description most reliably loads the right Skill?

| Option | Verdict | Why |
|---|---|---|
| A · *"Documents API endpoints and function signatures using JSDoc format… Use when a developer asks Claude to document code."* | ✗ *(defensible)* | **Right structure — trigger, format, examples — but no distinctive marker.** If the client has both a TypeScript and an OpenAPI documentation Skill, **Claude can't tell them apart.** |
| B · *"Help with API documentation"* | ✗ | Too vague to trigger reliably; matches almost any documentation request and gives no basis for choosing this Skill over a general one. |
| **C · *"Apply the client's TypeScript documentation standard when writing or reviewing function signatures, API endpoints, or service interfaces. Includes JSDoc format, required fields, and example patterns."*** | ✓ **Correct** | All three elements: **trigger condition**, **output format**, and a **distinctive marker** (*"the client's TypeScript documentation standard"*). |

> **Note what separates A from C — it isn't quality, it's *disambiguation*.** A is a good description in isolation and fails only in a library containing a similar Skill. That's the exam's point: descriptions are judged **against the other Skills installed**, not on their own.

### Scenario Question: Mostly Working, Consistently Wrong

**The setup:** your incident post-mortem Skill has been in use for two weeks. Feedback: *"Claude keeps adding a 'lessons learned' section even in minor incidents. We only use that for P1/P2."*

| Option | Verdict | Why |
|---|---|---|
| **A · Add a targeted rule to `SKILL.md`** | ✓ **Correct** | *"Only include the Lessons Learned section for P1 and P2 severity incidents."* **Skills behave like staff — they follow the instructions they've been given.** One sentence closes the gap. |
| B · Remove the Skill and go back to manual prompting | ✗ | **Discards two weeks of adoption over a problem one sentence fixes.** The Skill is working; an instruction is missing. |
| C · Add more examples of minor incident post-mortems | ✗ *(defensible)* | The instinct is reasonable and it's the trap: **Claude applies explicit written constraints first — it doesn't reliably infer a behavioural rule from example patterns.** More examples of something it's already doing wrong won't name the constraint. |

> **The transferable rule: examples teach *format*; explicit rules set *constraints*.** The lesson's own "use examples" principle is about showing what good output looks like — it is not a substitute for saying "don't do X in case Y". When behaviour is *consistently* wrong rather than variable, name the constraint directly.

---

## Lesson 5.6: Hooks — The Enforcement Layer

*Lesson 6 of 8 · Extensibility*

The security team asks: *"Can we automatically log every time Claude runs a bash command?"* Yes — a `PostToolUse` hook on `Bash`, one JSON block.

### Hooks Are System Triggers, Not Instructions

**Hooks register shell commands that run at specific points in Claude Code's lifecycle. They are not Claude instructions — they run regardless of what Claude is doing.** A formatting hook fires after every TypeScript edit. A logging hook fires after every tool call. A blocking hook fires before a protected write and can prevent it entirely.

> **The framing that lands with an enterprise platform team:** if they've deployed pre-commit gates or change-approval workflows, this is the same enforcement logic — **hooks run locally in the developer's session instead of in a shared CI pipeline.**

This is the third layer from [Lesson 4.2](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#context-not-enforcement): CLAUDE.md guides, managed settings gate, **hooks enforce at lifecycle events**.

### The Four Use Cases

| Use case | Example |
|---|---|
| **Notifications** | Slack message when Claude finishes; a sound when it's waiting for input. Quality-of-life for developers across multiple terminals |
| **Auto-formatting** | Prettier on every `.ts` edit, `gofmt` on every `.go` file — **whether Claude remembered to or not** |
| **Logging** | Timestamped record of every tool call, for compliance, incident review or debugging |
| **Enforcement** | `PreToolUse` checks conditions before the action and **exit code 2 blocks the call entirely** |

### Lifecycle Events

The five that cover most enterprise use cases — ✅ all confirmed:

| Event | When it fires | Primary use |
|---|---|---|
| **PreToolUse** | Before Claude runs any tool | **Blocking enforcement** |
| **PostToolUse** | After a tool run completes | Logging, auto-formatting, side effects |
| **Notification** | When Claude sends a notification | Slack, desktop sound, webhook |
| **Stop** | When the main agent's task completes | Summary logging, cleanup |
| **SubagentStop** | When a subagent completes | Subagent result handling, parallel coordination |

> **The enforcement distinction, and the course is right that it matters more than any other hook decision:** **`PreToolUse` to block before it happens; `PostToolUse` to react after the fact.**

✅ **The "advanced governance" events are all real** — `SessionStart`, `PermissionRequest`, `PermissionDenied`, `FileChanged` and `ConfigChange` are every one of them documented hook events. (I expected several of these to be invented; they aren't.)

💡 **The course *understates* the total.** It says "20+ lifecycle events"; the documented list runs to **28 or more**, including `UserPromptSubmit`, `UserPromptExpansion`, `SessionEnd`, `Setup`, `PostToolUseFailure`, `PostToolBatch`, `SubagentStart`, `StopFailure`, `CwdChanged`, `InstructionsLoaded`, `WorktreeCreate`/`WorktreeRemove`, `TaskCreated`/`TaskCompleted`, `TeammateIdle`, `MessageDisplay`, and `PreCompact`/`PostCompact`. Worth knowing the surface is wider than the lesson implies before telling a client something isn't possible.

### Configuration Format

Configured with the **`/hooks`** command, or in **`settings.json` under a `hooks` key** — at any scope, including managed policy, exactly as [Lesson 4.1](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#precedence-managed-wins-user-is-the-last-resort) would predict. Hooks can also be declared in skill and agent frontmatter.

🚨 **The course's two config examples are invalid JSON as printed** — they contain `#` comments, which JSON does not support. The annotations are genuinely useful, so they're kept as prose here and the blocks below are valid.

**Log every Bash tool call:**

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.tool_input.command' | xargs -I {} sh -c 'echo \"[$(date)] Bash: {}\" >> ~/claude-bash-log.txt'"
          }
        ]
      }
    ]
  }
}
```

**Auto-format TypeScript after every edit:**

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.tool_input.file_path' | { read file; [[ \"$file\" == *.ts ]] && npx prettier --write \"$file\"; }"
          }
        ]
      }
    ]
  }
}
```

✅ **The course's most valuable annotation is correct: `$TOOL_INPUT` and `$EDITED_FILE` do not exist.** Hook input arrives as **JSON on stdin** — parse it with `jq`. The field paths `.tool_input.command` and `.tool_input.file_path` are right, and the stdin payload also carries `session_id`, `transcript_path`, `cwd`, `permission_mode` and `hook_event_name`.

💡 **The environment variables that *do* exist:** `${CLAUDE_PROJECT_DIR}`, `${CLAUDE_PLUGIN_ROOT}` and `${CLAUDE_PLUGIN_DATA}`.

💡 **`matcher` takes a tool name and supports regex** — `"Edit|Write"`, `"^Notebook"`, `"mcp__.*"`. And `"type": "command"` is one of **five** documented types: `command`, `http`, `mcp_tool`, `prompt`, `agent`. The course only shows `command`; `http` and `prompt` open up patterns it never mentions.

### Exit Codes: The Enforcement Mechanism

| Code | Behaviour |
|---|---|
| **0** | ✅ Success — Claude Code continues |
| **1** | ⚠️ The course says "failure, non-blocking; the error surfaces in Claude's context but execution proceeds". **Not explicitly documented** — treat as course framing |
| **2** | **Blocks** — *on the events that support blocking* |

🚨 **Fact-check — the course's exit-2 rule is wrong, and this is the correction that matters most in the lesson.** It states *"only a `PreToolUse` hook exiting with code 2 prevents Claude from proceeding."* **Exit 2 blocks on many events**, not just that one:

| | Events |
|---|---|
| **Exit 2 blocks** | `PreToolUse`, `PermissionRequest`, `UserPromptSubmit`, `UserPromptExpansion`, **`Stop`**, **`SubagentStop`**, `TaskCreated`, `TaskCompleted`, `ConfigChange`, `PreCompact`, `PostToolBatch` |
| **Exit 2 does *not* block** | `PostToolUse`, `PostToolUseFailure`, `SessionStart`, `Notification`, `SubagentStart`, `CwdChanged`, `FileChanged`, `PostCompact`, `SessionEnd` |

**The underlying principle is the one to remember**, and it's more useful than either version of the rule: **an event can only block if there is still something to stop.** `PostToolUse` can't block because the tool has already run; `FileChanged` and `SessionStart` are informational. `Stop` and `SubagentStop` *can* block — which is genuinely useful and the course's framing would have you rule out. The lesson's core teaching (use `PreToolUse` to block, `PostToolUse` to react) is still correct; it's the "only" that's false.

💡 **For richer control than exit codes, hooks can return structured JSON** on exit 0 — with fields including `continue`, `decision`, `reason`, `systemMessage` and `suppressOutput`. That's how you block *with an explanation* rather than a bare non-zero exit. Also documented: an **`"if"` condition** (`"if": "ToolName(pattern)"`) to narrow when a hook runs, and per-hook **`timeout`** — command hooks default to **600s**, prompt hooks to **30s**.

### The Security Caveat

✅ **Hooks run with the same permissions as the developer's Claude Code session** — no elevation, no restriction beyond the session's own access.

> **The consultant's framing:** *hook scripts should be reviewed before deployment; a compromised hook is a lateral-movement path.* The permission-inheritance fact is documented; the lateral-movement phrasing is the course's own, and it's a fair characterisation. **The CoE should own and version every hook in the team plugin.**

This is the reason hooks belong in managed settings or a governed plugin rather than being pasted into personal configs: a hook is arbitrary shell execution that runs automatically, which makes *who authored it* a security question.

### When to Build Hooks on an Activation

**Hooks appear in Week 1 (Claude Code 101) — not an advanced feature. Have an opinion by Day 3.**

| Phase | What to ship |
|---|---|
| **Week 1, Day 3–5** | Two low-risk, high-value hooks: a **notification** hook (sound or Slack ping when Claude needs input, so the developer isn't silently blocked) and an **auto-format** hook on the client's primary language — an immediate win at zero developer effort |
| **Week 4, packaging** | **Security logging and compliance hooks** in the team plugin — the artefacts that demonstrate Claude Code is running under governance, which security needs to see before close |

### Exam Focus: Hook Distinctions

- **`PreToolUse` blocks; `PostToolUse` reacts.** The single most examinable distinction, and the answer to every "prevent X" question.
- **Exit 0 continue, exit 2 block** — but **only on events where something remains to be stopped.** `PostToolUse` cannot block.
- **`Stop` fires at session end, `SubagentStop` when a subagent finishes.** For "notify when this specific subagent completes", `SubagentStop` is the answer; `Stop` is too late and `PostToolUse` fires far too often.
- **Hooks inherit the session's permissions** — a trust decision, reviewed and version-controlled.
- **Hook input is JSON on stdin, parsed with `jq`.** No `$TOOL_INPUT` env var exists.
- **Hooks are system triggers, not instructions** — they run whatever Claude decides, which is what makes them enforcement rather than guidance.

### Check Your Understanding: Three True/False Statements

| # | Statement | Answer | Why |
|---|---|---|---|
| 1 | A `PostToolUse` hook on `Edit` can block Claude saving a file that fails validation | **False** | It fires **after the edit is complete**. Blocking needs `PreToolUse`, which intercepts before the call runs. |
| 2 | Hook scripts run with the same system permissions as the developer's session | **True** | No elevation, no restriction beyond the session's own access. Review scripts before deployment. |
| 3 | A `Stop` hook is right for enforcing a compliance check before Claude edits a config file | **False** | `Stop` fires when the **session** completes — every edit has already happened. Use `PreToolUse` on `Edit` with a path matcher. |

### Scenario Questions: Blocking and Notification Timing

**Question 1 — block edits to `/config`** without a ticket number in session context.

| Option | Verdict | Why |
|---|---|---|
| **A · `PreToolUse` on `Edit`** | ✓ **Correct** | Fires **before** the tool runs; **exit code 2 prevents the edit entirely.** The only pattern that blocks rather than reacts. |
| B · `PostToolUse` on `Edit` | ✗ | The edit has already happened. **You can log that a rule was broken; you can't undo it.** |
| C · `Stop` hook scanning edits at session end | ✗ | Too late by every edit in the session. **Alerting after the fact is audit, not enforcement.** |

**Question 2 — Slack notification the moment a security audit subagent finishes.**

| Option | Verdict | Why |
|---|---|---|
| A · `Stop` | ✗ | Fires when the **main agent's** full task completes — potentially minutes later. You'd notify too late. |
| **B · `SubagentStop`** | ✓ **Correct** | Fires the moment that subagent completes and returns results — **exactly when the audit is done.** |
| C · `PostToolUse` on `Bash` | ✗ | Fires after **every** shell command the subagent runs — **dozens of Slack messages per audit**, not one at the end. |

> **Both questions are really about granularity of timing.** Question 1: before versus after. Question 2: per-tool-call versus per-subagent versus per-session. **Pick the event whose firing frequency matches the thing you actually care about** — that one heuristic answers most hook questions.

---

## Lesson 5.7: Subagents and Parallel Orchestration

*Lesson 7 of 8 · Extensibility*

> 🚨 **The most error-dense lesson in the package.** Three of its factual claims are wrong — the spec directory, MCP inheritance, and the network behaviour it tells you to quote to a client's IT team. The *concepts* are sound and the scenario answers are right; the details need correcting before any of it reaches a client. See also this repo's own [subagent authoring reference](../Agents/Overview.md).

### Two Patterns, Commonly Confused

The security team asks: *"Can Claude Code run a security audit while a developer keeps coding, without one polluting the other's context?"* That's subagents. *"Can we run two independent features simultaneously?"* That's parallel instances — a different pattern.

| | **Subagents** | **Parallel Claude instances** |
|---|---|---|
| **What** | Specialised mini-agents spawned within your session | Independent Claude Code instances in separate terminals |
| **Context** | Isolated sub-context; **returns results to the main agent** | Full independent context per instance |
| **When** | Delegate specialised work without polluting main context | Tasks that could each ship as separate PRs |
| **Coordination** | **Automatic** — main agent waits for results | **Manual** — you manage across terminals |

> **Subagents return results. Parallel instances ship work.** The course calls this the most common subagent design error on engagement teams, and its PM analogy is a good one: the main agent is the project lead, subagents are workstreams, and **only the deliverables come back up.**

💡 **There are four patterns, not two.** The docs distinguish two more the course never mentions:

- **Background agents** — *"a full Claude Code conversation that keeps running without a terminal attached"*, dispatched with `claude --bg` or `/background`. Independent lifecycle, monitored from one place.
- **Agent teams** — teammates with independent context windows that **message each other directly** and self-coordinate via a shared task list.

That fills the gap between "subagents in my session" and "terminals I manage by hand": *"Subagents work within a single session. To run many independent sessions in parallel and monitor them from one place, see background agents. For sessions that communicate with each other, see agent teams."* If a client needs coordination *between* parallel workstreams, neither of the course's two options is the answer.

### Subagent Anatomy

🚨 **Fact-check — the course's directory is wrong.** It shows a bare `agents/` at the project root. That is **not** a valid location. The five documented locations, in priority order:

| Priority | Location |
|---|---|
| 1 (highest) | Managed settings |
| 2 | The `--agents` CLI flag |
| 3 | **`.claude/agents/`** — project |
| 4 | **`~/.claude/agents/`** — user |
| 5 (lowest) | A plugin's `agents/` directory |

Note the last row: `agents/` *is* a real directory name — **inside a plugin**. That's likely where the course's diagram comes from, and it's why the mistake looks plausible. In a project, it must be `.claude/agents/`.

⚠️ **The spec example also omits the `---` fences.** Metadata must be **YAML frontmatter**: *"Subagent files use YAML frontmatter for configuration, followed by the system prompt in Markdown."* Every documented example is fenced. Corrected:

```markdown
---
name: security-auditor
description: Scans for SQL injection, XSS, CSRF, and OWASP Top 10
             vulnerabilities in modified code. Returns a structured
             findings report.
tools: Read, Grep, Bash
---

[The body becomes the subagent's system prompt]
```

✅ `tools` is the right field and comma-separated is the documented form. `name` is required — but **it does not need to match the filename**: *"The filename doesn't have to match."*

💡 **The field set is far larger than two.** Documented: `name`, `description` (both required), plus `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `effort`, `isolation`, `color`, `initialPrompt`.

**The course's two-field emphasis is still the right teaching**, though: `description` is how the main agent decides which subagent to spawn — write it like a Skill description, explicit about the trigger — and `tools` scopes it to what it needs. **A security auditor doesn't need `Edit` or `Write`.**

### The Three-Agent Security Audit

The canonical pattern, and the one to propose first to a client needing governance on AI-generated code:

| Stage | Context | What it does |
|---|---|---|
| **Main agent** | Full context window | Writes the feature; spawns the audit subagent when it's ready |
| ↓ **Audit subagent** | Isolated | Scans for OWASP Top 10. **Returns a structured findings report, not its full reasoning** |
| ↓ **Remediation subagent** | Isolated | Receives the findings, applies targeted fixes, returns remediated code |
| ↓ **Main agent** | **Still clean** | Receives the final output. **The audit detail never entered the main context** |

**Why it sells:** it produces an auditable trail — each subagent's task and output can be logged — **without slowing the main development flow.**

### Context Isolation: What the Subagent Sees

✅ **Confirmed:** its own system prompt (*"the agent's own prompt plus environment details, not the full Claude Code system prompt"*), the delegation task, and its own tool results. And explicitly **not** the main conversation: *"It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read."*

🚨 **Fact-check — the MCP claim is backwards.** The course says subagents don't see *"MCP connections established in the main session (unless explicitly passed)"*. The docs say the opposite:

> *"Subagents inherit the built-in tools **and MCP tools available in the main conversation**, narrowed by two filters."*

**MCP inheritance is the default.** The `mcpServers` frontmatter field exists for the *reverse* purpose — giving a subagent access to servers *not* already in the main session, or scoping a server to that subagent alone. A string reference there reuses the parent's connection.

**Why this matters beyond the exam:** if you tell a security team "the subagent can't reach our MCP servers unless we pass them", you've described a boundary that isn't there. **The subagent reaches the client's Jira, Confluence and internal APIs by default** — which is usually what you want, but it must be stated correctly.

✅ **The course's own caution is right, and is the most valuable paragraph in the lesson:** subagents have separate *context windows*, **not process- or network-level isolation.** Confirmed — `isolation: worktree` isolates the **filesystem** only; network config (proxy, CA certs, mTLS) is process-wide; and MCP credentials are the parent's live connections. **Don't assume isolation that hasn't been confirmed.**

### Failure Handling: Design for It Upfront

✅ **The main agent receives an error result** — documented messages include `Subagent spawn limit reached`, `Concurrent subagent limit reached` and `Agent terminated early due to an API error`.

⚠️ **"No automatic retry" needs one qualifier.** There is no automatic retry of the *failed task*, and the documented guidance is to *"ask Claude to retry the task or resume the subagent."* But retries do happen at the request layer before failure surfaces — one documented cause is *"retries for a server error ran out"*. So: **no automatic retry of the task; not "no retry at all."**

⚠️ **The `{ status: 'error', message: '...' }` shape is illustrative, not a documented schema.** The real surface is plain-text messages. Fine as teaching pseudocode; don't present it to a client as an API contract.

> **The design rule survives all of that intact:** don't build pipelines where one subagent's failure silently corrupts the next. **Make the audit result explicit and validate it before passing it downstream.**

💡 **Limits and behaviours the course omits, all directly relevant to designing a pipeline:**

- **20 concurrent** subagents by default (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`), **200 per session** (`CLAUDE_CODE_MAX_SUBAGENTS_PER_SESSION`), nesting **3 layers deep** (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`).
- **Subagents can spawn their own subagents**, up to that depth. (Agent-team teammates cannot — *"teammates cannot spawn their own teammates."*)
- **Since v2.1.198 subagents run in the background by default**, with a reduced built-in tool set; Claude runs one in the foreground only when it needs the result immediately.
- **Transcripts persist** at `~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`, and subagents can be **resumed** with full history — which is the real answer to "can we audit what the subagent did?"
- **Subagent output scanning** (v2.1.210+) flags prompt-injection-shaped text in a subagent's report before Claude reads it — worth knowing if a client asks about trust boundaries between agents.

### Exam Focus: Subagent Distinctions

- **Subagents return results to a parent; parallel instances ship independently.** The headline distinction, and the course's stated most-common design error.
- **Context isolation is the benefit *and* the constraint** — design tasks to be self-contained, because the subagent can't see the conversation.
- **There is no automatic retry of a failed subagent task.** The main agent's instructions decide: retry, skip, or escalate. **Unhandled failures stall the pipeline.**
- **Atomic task design** means one subagent's failure doesn't invalidate unrelated work — proceed with what returned, log what didn't.
- **`description` selects the subagent; `tools` scopes it.** A reviewer gets read-only tools.
- **Isolation is contextual, not network-level** — don't promise a client boundaries that don't exist.

### Check Your Understanding: Two Statements on Failure

| # | Statement | Answer | Why |
|---|---|---|---|
| 1 | The main agent's instructions determine how a subagent failure is handled — there is no automatic recovery | **True** | Claude Code returns an error result; what follows is entirely down to the main agent's instructions. Want retry, flag-and-continue or escalation? **Write it in.** |
| 2 | If a subagent fails, Claude Code automatically retries until it succeeds | **False** | No automatic retry of the task. The main agent decides: retry, skip, escalate, or proceed with partial results. |

### Scenario Questions: The Proxy Objection and the Parse Error

**Question 1 — IT says their proxy policy will block subagent spawning.**

| Option | Verdict | Why |
|---|---|---|
| A · Switch to three parallel terminals | ✗ | **Solves the wrong problem** — the concern hasn't been validated, and parallel instances lose the coordination and result-collection the developer needs. |
| B · Accept it; redesign as sequential single-agent | ✗ | **The most costly option.** A single clarifying question may dissolve the concern entirely. |
| **C · Ask IT what specifically is being blocked** | ✓ **Correct** | Investigate before conceding. **The action is right — but not for the reason the course gives.** |

🚨 **The course's justification is wrong, and you should not repeat it to a client.** It says *"subagents do not make outbound API calls to spin up… proxy restrictions typically apply to HTTP/S calls, not in-process spawning."* Only the first half holds.

**What's actually true:** *dispatching* a subagent is an in-process tool call with no network activity of its own. **But once running, a subagent makes the same outbound Claude API requests as any other model turn** — to `api.anthropic.com` or the configured provider/gateway — **subject to exactly the same proxy, firewall and TLS-inspection rules.** There is no documented carve-out, and the docs' guidance on applying network settings to background agents only makes sense because they *do* generate their own outbound traffic.

**The accurate line to give IT:** *spawning is in-process, but subagent traffic is indistinguishable from ordinary Claude Code API traffic and should be allowlisted and proxied the same way.* Still worth asking what's being blocked — but "proxy restrictions don't apply" is a claim their network team could disprove in one packet capture, and it would cost you the room.

**Question 2 — the audit subagent fails on a minified file; lint and test returned clean.**

| Option | Verdict | Why |
|---|---|---|
| A · Mark the whole pipeline failed and stop | ✗ | **Discards two clean results because one subagent hit a file it couldn't parse.** Atomic task design exists precisely so one failure doesn't invalidate unrelated work. |
| B · Automatically retry until the parse succeeds | ✗ | **There is no automatic retry.** If the instructions don't address failure, the pipeline stalls. |
| **C · Log the failure, flag the file for manual review, proceed with the other results** | ✓ **Correct** | What *"design subagent tasks to be atomic"* means in practice: each returns a result or an error, the main agent handles them independently — **and that logic has to be written in upfront.** |

> **Both questions test the same instinct: don't accept a constraint, or a failure, at face value.** Question 1 is about interrogating an objection before redesigning; question 2 is about degrading gracefully instead of failing wholesale. **The costly answer in each case is the one that gives up the most for the least reason.**

---

## Lesson 5.8: Packaging It All Into a Plugin

*Lesson 8 of 8 · Extensibility*

Day 30. **A plugin is everything you've built — Skills, hooks, MCP configs, subagent specs, slash commands — bundled into one installable, versioned unit the client's CoE can maintain after you leave.**

### What a Plugin Is

✅ **The course's directory structure is correct in every detail** — verified against the documented file-locations table:

```
my-plugin/
├── .claude-plugin/
│   └── plugin.json          ← the manifest, and the ONLY thing in here
├── commands/                ← slash commands
├── agents/                  ← subagent specs
├── skills/
│   └── coding-standards/SKILL.md
├── hooks/
│   └── hooks.json
└── .mcp.json                ← MCP server definitions
```

🚨 **The one rule worth memorising**, stated explicitly in the docs: *"Don't put `commands/`, `agents/`, `skills/`, or `hooks/` inside the `.claude-plugin/` directory. **Only `plugin.json` goes inside `.claude-plugin/`.**"* Everything else sits at the plugin root.

💡 **This also explains the [Lesson 5.7](#subagent-anatomy) directory error**: a plugin genuinely does use a bare `agents/` at its root. That convention is plugin-only — a *project* needs `.claude/agents/`.

⚠️ **Fact-check — only `name` is required in the manifest**, not the three the course lists: *"If you include a manifest, `name` is the only required field."* `version` and `description` are optional. But **set `version` anyway**, because it isn't just metadata: *"Setting this pins the plugin to that version string, so users only receive updates when you bump it."*

🚨 **Fact-check — every install command in the lesson is wrong.**

| Course | Documented |
|---|---|
| `/plugin install @org/plugin-name` | **`/plugin install plugin-name@marketplace-name`** — the `@` separates *plugin* from *marketplace*, not org from plugin |
| `/plugin browse` | **Doesn't exist.** Run `/plugin` and use the **Discover** tab, or visit claude.com/plugins |
| `/plugin update @org/plugin-name` | **`claude plugin update <plugin>`** (CLI). `/plugin marketplace update <name>` refreshes a *catalogue*, which is a different thing. Official marketplaces auto-update by default |
| `/plugin install ./<dir>/` | **Not a valid form.** For development: **`claude --plugin-dir ./my-plugin`**. To install a local plugin properly: `/plugin marketplace add ./my-marketplace` (a directory containing `.claude-plugin/marketplace.json`), then install from it by name |

The `plugin-name@marketplace-name` form matches what we verified in [Lesson 5.4](#anthropics-skills-library--check-before-you-build) — `/plugin install document-skills@anthropic-agent-skills`. **Use that shape and the local `--plugin-dir` flag; the course's four commands will all fail.**

### The Fitness Test: What Earns a Place

**Not everything belongs in the plugin. A component that worked for one developer isn't ready for twelve.**

| Component | Bundle if… |
|---|---|
| **Skill** | Used by **at least two team members** and proven in practice |
| **MCP config** | **Approved by the client's security team**, with a stable tested connection |
| **Hook** | Working, tested, and **valuable to the whole team**, not one workflow |
| **Subagent** | Proven in **at least one real engagement scenario** |
| **Slash command** | A frequently used pattern the team wants to keep — **not a one-off experiment** |

> **Have the CoE conversation before Day 27.** The plugin needs somewhere to live after the engagement: an enterprise marketplace or shared registry the CoE owns. **If it doesn't exist yet, standing one up takes time — raise it at the Week 3 touchpoint**, not on Day 30.

### Two Distribution Scopes

| | **Team plugin** | **Enterprise marketplace** |
|---|---|---|
| **Contains** | Skills and hooks specific to this team's workflow | Approved MCP configs, security hooks, compliance Skills for all developers |
| **Owner** | The team | The CoE |
| **Cadence** | Iterate freely, no CoE release cycle | Stricter — changes go through approval |

**The separation is the point:** *"One mega-plugin couples the two; a change to any component requires a full CoE release."* Governance layer and team layer, each with its own owner and release cadence.

### The Day 1 Governance Pitch

The course's answer to *"how do we keep control as Claude Code scales across teams?"* is: security approves the plugin, IT assigns it to SCIM groups, and **every new developer inherits the approved configuration on their first day** — *"access to the tool and access to the governed configuration arrive together."*

⚠️ **The capability is real, but the pitch needs two corrections before you give it to a CISO.**

**First, it's a different product surface.** Plugin distribution to groups lives in **claude.ai Organization settings → Plugins** (Team/Enterprise plans), *not* in the `/plugin` CLI or `managed-settings.json`. Don't present them as one control plane. ✅ SCIM-provisioned groups do appear in the group picker and work like manual ones.

🚨 **Second — and this breaks the "automatic" claim — the docs are explicit:** *"SCIM group membership alone does not trigger automatic plugin provisioning. Admins must **explicitly** map installation preferences to groups."* So it isn't a clean create → publish → assign pipeline that then runs itself; **an admin must map each plugin to each group, every time.** New developers in a mapped group do get it without running an install — but the mapping is manual work someone owns.

⚠️ **"RBAC" is the wrong word.** What's documented is **group-based install preferences**, not a role-based permission system for plugins. Anthropic's RBAC docs cover seat tiers and product access, with no documented link to plugin distribution.

💡 **The stronger governance answer the course never mentions — and this belongs in the CISO conversation instead.** Managed settings carry real, enforceable plugin controls:

| Key | What it does |
|---|---|
| `extraKnownMarketplaces` | Auto-registers an org marketplace (optionally `"autoUpdate": true`) |
| `strictKnownMarketplaces` | **Restricts which marketplaces users may add at all** — `[]` blocks everything. Not overridable by users or projects |
| `blockedMarketplaces` | Denylist, enforced *before any network or filesystem operation* |
| `enabledPlugins` | Force-enables specific plugins. Installed at **managed scope, they're read-only to the developer** |

**That's the same managed-settings enforcement model from [Lesson 4.1](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#precedence-managed-wins-user-is-the-last-resort), applied to plugins** — and unlike group mapping, it can't be overridden. Pair it with the docs' own blunt warning: *"Plugins and marketplaces are highly trusted components that can execute arbitrary code on your machine with your user privileges"*, and *"Anthropic doesn't control what MCP servers, files, or other software are included in plugins."*

### Versioning and the Handoff Document

The course gives three practices. **The first one, as written, doesn't work.**

🚨 **You cannot pin MCP server versions in `plugin.json`.** There is no `version` field for an MCP server entry in either `plugin.json` or `.mcp.json` — the schema is `command`/`args`/`env`, or `url`/`headers` for remote servers. A CoE following this instruction would believe they had pinning and have none.

**The real mechanism is two layers**, and it's worth teaching properly:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@1.2.3"]
    }
  }
}
```

1. **Pin the server's package version in its own launch command** — ordinary npm pinning in `args`.
2. **Bump `plugin.json`'s `version`** so the CoE controls when that pinned change reaches developers.

✅ **Practice 2 (version the plugin) and practice 3 (document the Day 30 package) both stand.** The handoff document — what's in the plugin, which version of each MCP server, and who owns it — is what stops the plugin becoming *"a black box nobody knows how to maintain."*

🚨 **The versioning trap the course should have called out:** version resolution runs `plugin.json` `version` → marketplace-entry `version` → git commit SHA → `unknown`. **If you set an explicit `version`, pushing new commits without bumping it has no effect.** A CoE that ships a fix and forgets the bump will watch it silently not arrive.

💡 **Two tools for the handoff:** `claude plugin validate` (with `--strict`) as a pre-publish check, and `claude plugin details <name>`, which shows a **context-cost estimate** and full component inventory *before* install — useful for a CoE cost-governance narrative.

### Exam Focus: Plugin Distinctions

- **Only `plugin.json` goes in `.claude-plugin/`.** Every component directory sits at the plugin root.
- **Install syntax is `plugin-name@marketplace-name`.** Not `@org/plugin`, and there's no `/plugin browse`.
- **The fitness test is about *proven and approved*, not *built*.** Two-plus users, security-approved MCP, team-wide value.
- **Team plugin and CoE plugin have separate owners and cadences.** Coupling them defeats the separation.
- **"Experimental" is not a substitute for security review.** Bundled components are assumed safe by everyone who installs.
- **Pin the MCP package in `args`; version the plugin in the manifest.** Two different layers doing two different jobs.

### Check Your Understanding: Two Statements on Boundaries

| # | Statement | Answer | Why |
|---|---|---|---|
| 1 | A team plugin and a CoE plugin should share a release cadence, since they're distributed as a bundle | **False** | **Separate owners, independent cadences.** The CoE governs org-wide approved configs; the team iterates on its own Skills and commands. Coupling them defeats the separation. |
| 2 | An unreviewed MCP config can be bundled if it's labelled "experimental" | **False** | **A label doesn't substitute for security review.** When the plugin is distributed, developers assume bundled components are safe — an unapproved server **bypasses the governance model the CISO just endorsed.** |

### Scenario Question: The Day 28 Packaging Review

**Five components:** a security-auditor subagent (proven across 3 sprints), an API documentation Skill (8 of 10 engineers), an ISO 20022 Skill (2 engineers, still testing), a logging hook (tested, working), a Jira MCP config (IT-approved last week).

| Option | Verdict | Why |
|---|---|---|
| A · Bundle everything built during the activation | ✗ | **Ships an untested component to every developer on install.** "We built it" is not the test. |
| B · Skill and hook only — MCPs and subagents add maintenance complexity | ✗ | **A preference, not a governance decision.** Both the subagent and the MCP config pass the fitness test on their merits. |
| **C · Security auditor, API docs Skill, logging hook, Jira MCP** | ✓ **Correct** | All four clear the bar: proven across sprints, 8-of-10 adoption, tested, IT-approved. **The ISO 20022 Skill (2 of 10, still testing) goes to a dev branch** — revisit next sprint and add it when it's ready. |

> **Note what makes the ISO 20022 Skill borderline rather than bad.** It's the same Skill that was the *right* answer in [Lesson 5.4's](#scenario-questions-identifying-the-pattern) Pattern 3 scenario — genuinely needed, correctly designed, **just not yet proven at team scale.** Bundling is a maturity judgement, not a quality one, and "not yet" is a real answer.

---

## Course Wrap-Up: Extensibility

Eight lessons, one artefact: **a versioned plugin the client's CoE can maintain after the engagement ends.**

| Lesson | What it adds to the plugin |
|---|---|
| 5.1 | MCP connection — `.mcp.json` |
| 5.2 | The governance boundary around it — allowlist and Day 0 policy |
| 5.3 | Reachability for internal systems |
| 5.4–5.5 | Skills — `skills/` |
| 5.6 | Hooks — `hooks/hooks.json` |
| 5.7 | Subagents — `agents/` |
| 5.8 | `plugin.json`, and the handoff |

**What was most worth fact-checking.** Course 5 is the least accurate course in the package so far — its concepts and scenario answers are consistently sound, but **the specifics drift badly, and several of the drifting details are exactly the ones you'd say out loud to a client's security or network team.** The three to carry:

1. **Subagent traffic is ordinary API traffic** — it obeys the same proxy rules. Don't tell IT otherwise ([5.7](#scenario-questions-the-proxy-objection-and-the-parse-error)).
2. **Subagents inherit MCP servers by default** — don't describe a boundary that isn't there ([5.7](#context-isolation-what-the-subagent-sees)).
3. **Two claims that are good architecture but not documented guarantees** — the OAuth scope limit ([5.2](#check-your-understanding-four-truefalse-statements)) and the MCP protocol boundary ([5.3](#what-the-platform-team-needs-to-hear)). Give the reasoning; don't offer a citation that doesn't exist.

Add the commands: **every install command in 5.8 and the subagent directory in 5.7 are wrong as printed.** Learn the corrected forms — they're the ones you'll type.

**Up next:** *Security and Governance* — authentication, access management, audit logging, data residency, and the compliance posture to defend in client security reviews. Notes from that course will be filed as a Course 6 document alongside this one.

---
