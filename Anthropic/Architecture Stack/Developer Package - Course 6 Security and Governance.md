# Developer Package — Course 6: Security and Governance

*Course 6 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 10 August 2026

---

## Table of Contents

- [The Client: FinCo Financial Services](#the-client-finco-financial-services)
- [Lesson 6.1: The Policy File Users Cannot Override](#lesson-61-the-policy-file-users-cannot-override)
  - [The Governance Layer](#the-governance-layer)
  - [Delivery Mechanisms](#delivery-mechanisms)
  - [Day 0 Controls: Authentication](#day-0-controls-authentication)
  - [Day 0 Controls: MCP](#day-0-controls-mcp)
  - [Beyond Day 0](#beyond-day-0)
  - [Writing the Organisation CLAUDE.md](#writing-the-organisation-claudemd)
  - [What the Lesson Leaves Out](#what-the-lesson-leaves-out)
  - [Exam Focus: Managed Settings Distinctions](#exam-focus-managed-settings-distinctions)
  - [Check Your Understanding: Beyond Day 0](#check-your-understanding-beyond-day-0)
  - [Scenario Question: The Personal GitHub MCP Server](#scenario-question-the-personal-github-mcp-server)
- [Lesson 6.2: Permission by Design](#lesson-62-permission-by-design)
  - [Allow, Ask, Deny](#allow-ask-deny)
  - [The Classification Principle](#the-classification-principle)
  - [How Rules Actually Evaluate](#how-rules-actually-evaluate)
  - [Locking the Permission Model](#locking-the-permission-model)
  - [The Ownership Line](#the-ownership-line)
  - [Roles and Consent](#roles-and-consent)
  - [Custom Roles and Groups](#custom-roles-and-groups)
  - [What Lesson 6.2 Leaves Out](#what-lesson-62-leaves-out)
  - [Exam Focus: Permission Distinctions](#exam-focus-permission-distinctions)
  - [Check Your Understanding: The Permission Model](#check-your-understanding-the-permission-model)
  - [Scenario Question: Classify the Three Operations](#scenario-question-classify-the-three-operations)
- [Lesson 6.3: Sandboxed Bash Execution and Filesystem Scoping](#lesson-63-sandboxed-bash-execution-and-filesystem-scoping)
  - [What Sandboxing Buys You](#what-sandboxing-buys-you)
  - [What the Sandbox Actually Covers](#what-the-sandbox-actually-covers)
  - [Scope Configuration: The Four Keys](#scope-configuration-the-four-keys)
  - [Protecting Credentials Properly](#protecting-credentials-properly)
  - [The FinCo Pilot Scope](#the-finco-pilot-scope)
  - [Network Egress Prompts by Default](#network-egress-prompts-by-default)
  - [Enforcing the Sandbox Organisation-Wide](#enforcing-the-sandbox-organisation-wide)
  - [What Lesson 6.3 Leaves Out](#what-lesson-63-leaves-out)
  - [Exam Focus: Sandbox Distinctions](#exam-focus-sandbox-distinctions)
  - [Scenario Question: Where a Filesystem Boundary Belongs](#scenario-question-where-a-filesystem-boundary-belongs)
  - [Scenario Question: Internal Registry Access](#scenario-question-internal-registry-access)
- [Lesson 6.4: SSO, SCIM and IP Allowlisting](#lesson-64-sso-scim-and-ip-allowlisting)
  - [Why Identity Matters](#why-identity-matters)
  - [Before You Enable SSO](#before-you-enable-sso)
  - [Provisioning Models](#provisioning-models)
  - [The SCIM Rollout Pattern](#the-scim-rollout-pattern)
  - [Network and Session Controls](#network-and-session-controls)
  - [Where Tenant Restrictions Actually Live](#where-tenant-restrictions-actually-live)
  - [The Pair That Answers FinCo's Non-Negotiable](#the-pair-that-answers-fincos-non-negotiable)
  - [Plan Gates at a Glance](#plan-gates-at-a-glance)
  - [What Lesson 6.4 Leaves Out](#what-lesson-64-leaves-out)
  - [Exam Focus: Identity Distinctions](#exam-focus-identity-distinctions)
  - [Check Your Understanding: The Go-Live Checklist](#check-your-understanding-the-go-live-checklist)
- [Lesson 6.5: ZDR, Custom Retention and Data Usage Policy](#lesson-65-zdr-custom-retention-and-data-usage-policy)
  - [Three Levers, Often Confused](#three-levers-often-confused)
  - [Parsing the Client Ask](#parsing-the-client-ask)
  - [What ZDR Actually Covers](#what-zdr-actually-covers)
  - [Default Retention by Surface](#default-retention-by-surface)
  - [The Retention Numbers Nobody Asks About Until Audit](#the-retention-numbers-nobody-asks-about-until-audit)
  - [The HIPAA Path](#the-hipaa-path)
  - [Covered Models: The ZDR Trade-Off](#covered-models-the-zdr-trade-off)
  - [What Lesson 6.5 Leaves Out](#what-lesson-65-leaves-out)
  - [Exam Focus: Data Control Distinctions](#exam-focus-data-control-distinctions)
  - [Check Your Understanding: Data Controls](#check-your-understanding-data-controls)
- [Lesson 6.6: SOC 2 Type II, HIPAA and Client Controls](#lesson-66-soc-2-type-ii-hipaa-and-client-controls)
  - [The Certification Stack](#the-certification-stack)
  - [How to Use the Trust Centre](#how-to-use-the-trust-centre)
  - [The Ownership Model, Assembled](#the-ownership-model-assembled)
  - [Running the Questionnaire](#running-the-questionnaire)
  - [Operational Controls: Audit Logs and the Compliance API](#operational-controls-audit-logs-and-the-compliance-api)
  - [What Lesson 6.6 Leaves Out](#what-lesson-66-leaves-out)
  - [The Course Artefact: OTel Config and Dashboard Spec](#the-course-artefact-otel-config-and-dashboard-spec)
  - [Exam Focus: Compliance Distinctions](#exam-focus-compliance-distinctions)
  - [Check Your Understanding: Compliance Posture](#check-your-understanding-compliance-posture)
- [Course 6 Wrap-Up](#course-6-wrap-up)

---

## The Client: FinCo Financial Services

Course 6 runs on a single client scenario. The security questionnaire you build across the course is written for this organisation, so the constraints are worth holding in mind for every lesson.

| | |
|---|---|
| **Organisation** | FinCo Financial Services — 1,800 developers, modernising core banking infrastructure |
| **Cloud** | AWS-native, all workloads in `us-east-1` and `us-west-2` |
| **Identity** | Okta for identity management and SSO |
| **Device management** | Jamf for macOS |

Their security team has three non-negotiables before any new tooling goes live:

1. All data processing must stay within approved AWS regions.
2. Every developer account must trace back to Okta.
3. Any new AI tooling must clear a written security review.

> 💡 **Read the constraints as a deployment path decision before anything else.** Requirement 1 is a data-residency requirement, and Course 3 established that a hard residency requirement rules out Claude for Enterprise as SaaS and forces a cloud-native path. For an AWS-native firm, that points at **Amazon Bedrock**. Hold that thought — it changes which of this lesson's controls actually function, as flagged throughout below.

---

## Lesson 6.1: The Policy File Users Cannot Override

**Objective:** configure `managed-settings.json` for a new client deployment, and know which controls to set before anyone logs in.

Every other settings layer serves the individual. `managed-settings.json` serves the organisation. A developer can configure their own `settings.json` freely — they cannot undo what the admin set above them.

### The Governance Layer

Managed settings sit at the top of the hierarchy, and the ordering is the same five levels Course 4 taught. This is one of the few places the course material and the documentation agree exactly.

| # | Layer | File | Who owns it |
|---|---|---|---|
| **1** | **Managed settings** | `managed-settings.json` | IT, via MDM or server push. **Cannot be overridden by any other layer.** |
| 2 | Command line arguments | `--setting` at invocation | The developer, for one session. Temporary, useful in automation scripts. |
| 3 | Local project settings | `.claude/settings.local.json` | The developer, per repo. Not committed. |
| 4 | Shared project settings | `.claude/settings.json` | The team, committed to source control. |
| 5 | User settings | `~/.claude/settings.json` | The individual, across all projects. Lowest priority. |

🚨 **Managed settings outrank command-line flags.** This is the single most examinable fact in the hierarchy and it is counterintuitive — a flag typed at the terminal loses to a file the developer cannot see. It is what makes the layer *policy* rather than *default*.

⚠️ **"Cannot be overridden" carries three documented exceptions.** The course states the rule flatly; the documentation qualifies it:

1. **Permission rules merge across scopes rather than override** — the same exception Course 4 taught. A developer can still *add* allow rules; they simply cannot remove a managed deny.
2. **A handful of security-sensitive keys honour a restrictive value from scopes that otherwise couldn't override.** Restriction flows in both directions; only permissiveness is one-way.
3. **A configured `policyHelper` preempts every other managed source**, including server-managed settings — its output becomes the sole managed configuration for the run.

Answer the exam with "cannot be overridden". Say "cannot be *loosened*" on a client call, because that is the property the security team actually needs.

### Delivery Mechanisms

Three ways to push the file. Which fits depends on the client's device management estate.

| Mechanism | How it works | Fits a client who |
|---|---|---|
| **Server-managed** | Pushed from the claude.ai admin console → Admin Settings → Claude Code → Managed settings | Wants central control without standing up device management. The simplest path where there is no Jamf or Intune. |
| **MDM / OS policies** | macOS managed preferences via Jamf; Windows registry via Intune or Group Policy | Already manages developer endpoints. **FinCo runs Jamf, so this is the natural fit** — no new infrastructure. |
| **File-based** | Manual filesystem install to a system directory | Is testing before committing. Fine for a pilot cohort; doesn't scale. Plan the move to MDM or server-managed before full rollout. |

The file-based paths, which the course does not give:

| OS | Path |
|---|---|
| macOS | `/Library/Application Support/ClaudeCode/managed-settings.json` |
| Linux / WSL | `/etc/claude-code/managed-settings.json` |
| Windows | `C:\Program Files\ClaudeCode\managed-settings.json` |

All three also support a `managed-settings.d/` drop-in directory in the same location, which is the cleaner pattern when more than one team contributes policy.

🚨 **The single most consequential correction in this lesson: managed sources do not merge.** The course presents the three mechanisms as interchangeable delivery options — pick the one that fits the client. The documentation is explicit that they are not additive:

> *"Claude Code uses the first source that delivers a non-empty configuration. Server-managed settings are checked first, then endpoint-managed settings. Apart from the exception keys covered next, sources don't merge: if server-managed settings deliver any keys at all, other endpoint-managed settings are ignored."*

So a client running both — a Jamf profile *and* an admin-console configuration — does not get the union. The server payload wins wholesale and **the entire Jamf file is discarded**. Two documented exceptions survive: the `env` block merges per key (v2.1.223+), and a small set of *cross-source lock keys* are honoured from any admin source.

The practical rule for an engagement: **pick one channel and keep the other empty**, or duplicate the policy deliberately in both and treat that duplication as a maintenance obligation.

⚠️ **Two further corrections to the delivery table.**

- **Plan availability.** The course says server-managed is "available on Teams and Enterprise plans" and adds that "Enterprise unlocks the full managed-settings feature set; Teams provides basic admin console access." The first half is right — the docs list Claude for Teams *and* Claude for Enterprise. The **tiering claim is unsupported**; no documented feature split exists between the two for server-managed settings. Don't repeat it to a client scoping a Team plan.
- **Role gating.** Only **Owner and Primary Owner** can view or edit server-managed settings. The Admin role cannot. Worth confirming in the kickoff, because "our IT admin will configure it" is a common and wrong assumption.

🚨 **Server-managed settings do not work at all on cloud-provider paths.** Delivery requires a direct connection to `api.anthropic.com` and an organisation OAuth login or directly configured API key. It is documented as unavailable on **Amazon Bedrock**, Google Cloud's Agent Platform, Microsoft Foundry, Claude Platform on AWS, and any custom `ANTHROPIC_BASE_URL` or third-party LLM gateway.

**For FinCo this is decisive.** If their residency requirement lands them on Bedrock — which is the likely reading of "all data processing must stay within approved AWS regions" — then server-managed settings are off the table entirely and **Jamf is not merely convenient, it is the only channel**. The course reaches the right recommendation for FinCo by a weaker argument than the one actually available to you.

> 💡 The documented alternative for Bedrock/Vertex/Foundry shops is a self-hosted **Claude apps gateway**, which delivers managed settings to gateway-signed-in clients from the gateway rather than from `api.anthropic.com`.

### Day 0 Controls: Authentication

Lock authentication down before anyone touches a keyboard.

**`forceLoginMethod`** — enforces the login method. Blocks API key login, which would otherwise bypass SSO and audit controls.

**`forceLoginOrgUUID`** — login fails unless the account belongs to the specified organisation UUID. Prevents access from shadow personal accounts on the company domain.

*For FinCo:* set `forceLoginMethod` so every login routes through Okta SSO, and pin `forceLoginOrgUUID` to the corporate org so a developer cannot quietly sign in with a personal Claude account that happens to use their work email. Together they are the direct answer to "every developer account must trace back to Okta".

Find the organisation ID at `claude.ai/admin-settings/organization` for Team/Enterprise organisations, or `platform.claude.com/settings/organization` for Console organisations.

⚠️ **`forceLoginMethod` has a third documented value the course omits.** The course gives `"claudeai"` and `"console"`. There is also **`"gateway"`**, which selects Claude apps gateway sign-in. Note the difference in kind: gateway sign-in is *selected by* `forceLoginMethod` rather than *restricted by* it, and because it doesn't authenticate against an Anthropic organisation, **`forceLoginOrgUUID` does not apply to it** — you restrict access through the gateway's own identity provider instead.

🚨 **Three enforcement gaps that matter for a "traces back to Okta" commitment.** The course presents these two keys as airtight. They are not:

1. **`claude setup-token` and `/install-github-app` enforce only `forceLoginMethod`, not `forceLoginOrgUUID`** — so either can mint a token in a *different* organisation. Terminal, VS Code extension and Agent SDK logins enforce both.
2. **Version floor.** Only on **v2.1.212 or later** does every login path enforce `forceLoginMethod`. Before that, only terminal logins enforced either key. This is precisely why `requiredMinimumVersion` below is not optional decoration.
3. **Cloud provider sessions are not blocked.** Bedrock, Vertex and Foundry authenticate against the cloud provider, so the keys do not apply — the documentation says to *"restrict those through your cloud IAM policies."*

Gap 3 is the one to raise with FinCo. If they deploy on Bedrock for residency, `forceLoginMethod` does not deliver the Okta guarantee on its own; **AWS IAM does**, and the questionnaire answer has to say so. The keys *do* block sessions authenticated by `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN` or `apiKeyHelper`, which is the course's core claim and is correct.

⚠️ **Because managed sources don't merge, set both login keys in *both* places** if the client uses server-managed settings at all. Server-managed settings only reach accounts already authenticated into your organisation, so **they cannot redirect a developer's first login** — the exact moment the pin is supposed to matter. Neither key is an `env` entry or a cross-source lock key, so neither fills in from a losing source.

### Day 0 Controls: MCP

**`allowedMcpServers`** — allowlist of approved MCP servers. **Undefined means no restrictions; an empty array is total lockdown.** ✅ The course's framing is confirmed exactly.

**`allowManagedMcpServersOnly`** — the category-level control. Closes the whole class of "developer added their own server" risk rather than one server at a time.

**`deniedMcpServers`** — denylist of explicitly blocked servers. **The denylist takes precedence over the allowlist**, the same deny-wins shape as the permission system.

*For FinCo:* start narrow. An explicit allowlist — or an empty array during the security review — means no MCP server runs until the security team has signed off.

⚠️ **A mechanism nuance on `allowManagedMcpServersOnly`.** The course says it blocks user-added servers *"regardless of the allowlist state"*. What the documentation actually says is *"Only `allowedMcpServers` from managed settings are respected"* — the effect is to make the **managed** allowlist the only one consulted, rather than to ignore allowlists altogether. Same outcome for the exam; a more precise sentence for a security review. It is also treated as `true` if the value is invalid, which fails safe.

> 💡 **Course 5 cross-reference.** Deployment and filtering are separate planes: `managed-mcp.json` *distributes* servers, `allowedMcpServers` *filters* them. `managed-settings.json` carries only the policy keys. Note that a `managed-mcp.json` file **cannot be distributed through server-managed settings** — deliver the policy keys there instead and the file itself through MDM.

### Beyond Day 0

| Control | Keys | Why it matters |
|---|---|---|
| **Hooks** | `allowManagedHooksOnly`, `disableAllHooks` | Hooks run arbitrary scripts around tasks. `allowManagedHooksOnly` lets the org ship approved automation while blocking anything a developer wires up themselves. |
| **Permissions** | `allowManagedPermissionRulesOnly`, `disableAutoMode` | `allowManagedPermissionRulesOnly` prevents user and project settings from defining `allow`, `ask` or `deny` rules at all. `disableAutoMode` stops a developer turning off approval prompts, keeping a human in the loop in a regulated environment. |
| **Version** | `requiredMinimumVersion`, `requiredMaximumVersion` | Pins the CLI to an approved range and exits at startup outside it. For clients with tested-version compliance rules this is enforcement, not documentation. |
| **Org memory** | `claudeMd` | Injects organisation-wide instructions as managed memory, applied before any project or user CLAUDE.md and not overridable. |

All four course claims are confirmed against the documentation. Four refinements:

⚠️ **`disableAutoMode` takes the string `"disable"`, not a boolean.** The documented form is `"disableAutoMode": "disable"`, also accepted nested as `permissions.disableAutoMode`. It removes `auto` from the `Shift+Tab` cycle and rejects `--permission-mode auto` at startup. A `true` here is the kind of typo that silently leaves the control off.

⚠️ **`disableAllHooks` also disables any custom status line**, which the course doesn't mention. Minor, but it turns up as an unexplained regression after a policy push.

⚠️ **`requiredMinimumVersion` and `requiredMaximumVersion` fail *open* by design.** An invalid value is stripped rather than enforced, *"so a bad policy push cannot prevent Claude Code from starting."* The enforcement is real for valid values — but the failure mode is permissive, which is the opposite of what a security team will assume. Worth stating plainly in a questionnaire.

⚠️ **`claudeMd` triggers a security approval dialog when delivered by server push**, alongside hooks and shell-command settings. **If the user rejects, Claude Code exits.** So managed memory is unoverridable but not invisible — the developer sees it and must accept it. That is a better story for a works council or a developer-relations conversation than "we silently inject instructions", and worth knowing before someone is surprised by the prompt.

> 💡 **The version keys are load-bearing here, not housekeeping.** Several of this lesson's controls have version floors — `forceLoginMethod` on every login path needs v2.1.212, `disableSideloadFlags` needs v2.1.193, the `env` merge needs v2.1.223. A version floor is what turns "we configured the control" into "the control ran". Set `requiredMinimumVersion` at or above the highest floor your policy depends on.

### Writing the Organisation CLAUDE.md

The managed CLAUDE.md sets policy. Four principles:

**1. Policy, not preferences.** Security requirements, compliance rules and IP handling constraints belong here. Coding style and output format belong in project CLAUDE.md.

> **The test:** would violating this create a compliance or legal issue? If yes, it is org instructions. If no, it belongs at a layer where developers can adjust it.

**2. Use Claude to draft them.** Share the client's acceptable use policy or data handling guidelines and ask for a draft managed CLAUDE.md, then review and tighten. The output is calibrated to the client's own language and policy structure, so the consultant's job becomes editing and approving rather than writing from scratch.

**3. Avoid over-restriction.** Overly prescriptive org instructions degrade output quality and create developer friction. A security team that adds 30 lines of stylistic rules alongside 3 compliance requirements buries the signal — Claude attempts to satisfy all instructions equally, diluting the ones that matter.

**4. Include the why.** Add brief context to each constraint — "due to regulatory requirements", "per our IP policy". Developers who understand a limitation are less likely to work around it. The secondary benefit is auditability: a constraint without rationale is hard to evaluate when someone asks whether it still applies.

> 💡 Principle 3 is the same finding as Course 4's CLAUDE.md guidance — bloat degrades adherence — arriving from the governance side. It is one of the few pieces of advice the track repeats, which usually signals an exam question.

### What the Lesson Leaves Out

**`disableSideloadFlags`** is the notable omission from the Day 0 list. Managed settings outrank CLI flags for *values*, but several flags **inject configuration** rather than set a value, and this is the key that rejects them at startup: `--plugin-dir`, `--plugin-url`, `--agents` and `--mcp-config`.

It pairs directly with this lesson's scenario. `allowManagedMcpServersOnly` closes the configuration-file route to an unapproved server; `--mcp-config` is a *separate* route for a single run. The documentation is explicit that they are complementary — `disableSideloadFlags` *"doesn't block `claude mcp add`, `.mcp.json`, or SDK `setMcpServers()`; pair with `allowedMcpServers` for per-server MCP control."* A `--mcp-config` containing only in-process `type: "sdk"` entries is still accepted so the Agent SDK and VS Code extension keep working. Requires v2.1.193.

**`forceRemoteSettingsRefresh`** answers a question a regulated client will ask. By default there is *"a brief window before settings load where restrictions are not yet enforced"* on first launch, and if the fetch fails the CLI continues **without** managed settings. Setting `forceRemoteSettingsRefresh: true` blocks startup until settings are freshly fetched and exits if the fetch fails — fail-closed instead of fail-open. It is an exception to the no-merge rule and is honoured from any admin-controlled source. ⚠️ It also means an unreachable `api.anthropic.com` stops developers working entirely, so it needs a network conversation first.

**Managed settings are not a security boundary.** The documentation states this directly, and it is the most important sentence in the lesson for a client conversation:

> *"Server-managed settings provide centralized policy enforcement, but they operate as a client-side control, not a security boundary. On unmanaged devices, a user doesn't need admin or sudo access to bypass them."*

Documented bypasses include running a modified client, running a version that predates the feature, deleting the cache to get the unenforced first-launch window, or exporting a `CLAUDE_CODE_USE_*` provider variable. The endpoint-managed channel on MDM-enrolled devices is stronger *because the OS protects the file* — which is the real argument for FinCo's Jamf path, and a much better answer than "it can't be overridden". The complementary control is a **`ConfigChange` hook** to log or block runtime configuration changes.

**Audit logging** of settings changes is available through the compliance API or audit log export, via the Anthropic account team. Events record the action, the account and device that performed it, and the previous and new values. That is the answer to "how do we evidence policy changes to an auditor" — which FinCo's written security review will ask.

---

### Exam Focus: Managed Settings Distinctions

- **The hierarchy is five levels and managed beats CLI flags.** Managed → command line → local → project → user. If an option offers "the developer can override it with a flag", it is wrong.
- **Managed settings serve the organisation; every other layer serves the individual.** That sentence resolves most scope questions in this lesson without reasoning about files at all.
- **Match the delivery mechanism to the client's existing estate.** Has MDM → MDM. No MDM → server-managed. Piloting → file-based. FinCo has Jamf, so FinCo gets MDM.
- **`forceLoginMethod` = *how* they log in. `forceLoginOrgUUID` = *which organisation*.** The distractor is using one where the question describes the other. "Shadow personal account on the company domain" is the org-UUID question; "someone using an API key instead of SSO" is the method question.
- **Empty array = lockdown; undefined = no restriction.** True for `allowedMcpServers`, and the distinction is examinable — an omitted key is not a restrictive key.
- **Category over instance.** Where a scenario describes a *class* of risk ("some developers have connected personal servers"), the answer is the category control, not the named block. This is the graded reasoning pattern, not a fact.
- **`allowManagedHooksOnly` ships approved automation; `disableAllHooks` ships none.** Pick by whether the org has automation it wants to keep.
- **`requiredMinimumVersion` is enforcement — Claude Code exits at startup outside the range.** If an option calls it advisory or documentation, it is wrong.
- **Managed CLAUDE.md loads first and cannot be overridden**, which is why it holds policy rather than preferences. Course 4's `claudeMdExcludes` reaches user, project and local scope only — the same shape.
- **Policy vs preference test:** would violating this create a compliance or legal issue?

---

### Check Your Understanding: Beyond Day 0

**Statement 1 — `requiredMinimumVersion` is an enforcement mechanism, not documentation.**

✓ **True.** Claude Code exits at startup if the installed version falls outside the configured range.

*Refinement for client work:* enforcement applies to *valid* values. An **invalid** value is stripped rather than enforced — the key fails open by design so a bad policy push cannot brick the fleet. Say "enforced" on the exam; say "enforced, and it fails open on a malformed value" in a questionnaire.

**Statement 2 — Managed CLAUDE.md loads before any personal or project CLAUDE.md and cannot be overridden by lower-priority layers.**

✓ **True.** It is injected as organisation-managed memory, honoured only at managed or policy scope, and applied ahead of every other memory file.

*Refinement:* memory **concatenates** rather than overrides (Course 4), so "cannot be overridden" here means the managed block cannot be *removed or excluded* — not that it replaces the others. Lower files still load; they simply arrive after it and cannot exclude it via `claudeMdExcludes`. When delivered by server push it also raises a security approval dialog, and rejecting it exits Claude Code.

---

### Scenario Question: The Personal GitHub MCP Server

> A client's security team flags that some developers have connected a personal GitHub MCP server that accesses repositories outside the approved list. You need to add **one** setting to `managed-settings.json` to close this category of risk. Which one?

| Option | Verdict |
|---|---|
| **A** · `disableAllHooks: true` | ✗ Wrong layer. Hooks are pre- and post-task scripts; they have nothing to do with which MCP servers can connect. |
| **B** · `allowManagedMcpServersOnly: true` | ✓ **Correct.** Only admin-defined servers can be active, whatever a developer adds. |
| **C** · Add the server name to `deniedMcpServers` | ✗ *(defensible, and it does work)* — but it treats the symptom. Blocking this server by name leaves the door open for the next one. |
| **D** · `forceLoginMethod: "claudeai"` | ✗ Solves authentication, not MCP access. A developer authenticated perfectly through SSO can still add an unapproved server. |

**Why B.** The question asks you to close the *category*, and that word is doing the work. C is not technically wrong — `deniedMcpServers` is a real key and it genuinely blocks that server, with the denylist taking precedence over the allowlist. It just scales at one rule per incident, and the security team's complaint is about a class of behaviour, not one repository. B ensures only what the admin explicitly approves can be active.

> 💡 **The reusable pattern.** When a scenario describes behaviour in the plural — *"some developers have…"* — the graded answer is almost always the category control rather than the named instance. The named-instance option is the recurring distractor because it is genuinely correct on the narrow reading, and it is how the exam distinguishes "knows the key" from "knows the governance model".

⚠️ **What B does not close.** `allowManagedMcpServersOnly` governs configured servers. A developer can still pass **`--mcp-config`** on the command line to sideload a server for a single run — that route closes with **`disableSideloadFlags`** (v2.1.193+), which the lesson never mentions. Answer B on the exam. On a real engagement, ship both, because the security team's finding is not actually resolved by one of them.

---

## Lesson 6.2: Permission by Design

**Objective:** explain how Claude Code categorises operations, configure which actions require approval, and show a client where the permission boundary sits.

Claude Code doesn't ask permission for everything. It asks for the right things.

### Allow, Ask, Deny

Operations are classified into three buckets, set in settings files and locked at the managed layer:

| Category | Behaviour | Fits |
|---|---|---|
| **Allow** | Runs silently | Non-destructive, high-frequency work |
| **Ask** | Prompts for approval | Irreversible actions and calls that leave the local environment |
| **Deny** | Blocked outright | Operations with no business running at all |

What configuration buys the client: predictable behaviour within defined boundaries, an auditable record of every gated action, and — the underrated one — **developers who know exactly where their autonomy ends**. An engineer who knows Claude will never `git push` without asking works differently from one who is guessing.

🚨 **The lesson's "before" state does not exist.** The course frames this as ungated-then-gated: *"Before any permission rules are configured, Claude Code operates without categorization. All operations run without categorization,"* illustrated with `git push` and `rm -rf` both marked "Ungated". That is not how Claude Code behaves out of the box. There is a **built-in tiered permission system** with no configuration at all:

| Tool type | Example | Approval required by default |
|---|---|---|
| Read-only | File reads, Grep | **No** — within the working directory and additional directories |
| Bash commands | Shell execution | **Yes**, except a built-in set of read-only commands |
| File modification | Edit / Write | **Yes** |

So `rm -rf` and `git push` are both Bash calls and both **prompt by default**. Configuring permission rules **tunes an existing model**; it does not introduce categorisation where there was none.

Why this matters beyond pedantry: the course's framing invites you to tell a security team *"before we configure it, everything runs unchecked"* — which is alarming, wrong, and undersells the product. The accurate and stronger claim is that the default is **already deny-by-default for anything that writes or executes**, and configuration is what removes friction for safe work while hard-blocking the catastrophic. Answer the exam with the three categories; never repeat the "before" panel to a client.

### The Classification Principle

> **Allow** non-destructive, high-frequency work. **Ask** on irreversible actions and external network calls. **Deny** what has no business running at all.

| Operation | Call | Verdict | Reasoning |
|---|---|---|---|
| Run the test suite after saving | `npm test` | **Allow** | Non-destructive and high-frequency. Gating it interrupts constantly without reducing real risk. |
| Read a source file into context | `cat src/app.js` | **Allow** | A local read is reversible and carries no blast radius. Exactly what should run silently. |
| Push commits to the shared repo | `git push origin` | **Ask** | Irreversible and reaches a shared repository. FinCo needs a deliberate, traceable sign-off — gated, not blocked. |
| Call an external API on first use | `POST api.jira` | **Ask** | The call leaves the local environment. Even a routine integration warrants confirmation so the boundary stays visible. |
| Force-delete a directory tree | `rm -rf /` | **Deny** | Catastrophic and irreversible. Deny removes the option rather than relying on someone reading a prompt carefully. |

> 💡 **The reasoning behind the last row is the transferable one.** Deny is not "ask, but more so". It exists because approval prompts are read carelessly at 5pm on a Friday. Where the cost of a single mis-click is unbounded, remove the click. That distinction — *is this a judgement call, or is it never acceptable?* — decides ask-versus-deny in every scenario question.

### How Rules Actually Evaluate

Course 4 established the order; the documentation adds two consequences the course never states, and both change how you write rules.

**Rules evaluate deny → ask → allow, first match wins.** The default when nothing matches is *ask*.

⚠️ **Specificity does not break the tie.** *"Rule specificity doesn't change the order."* Two consequences:

1. **A deny rule cannot carry allowlist exceptions.** A broad `Bash(aws *)` deny blocks every matching call — *including* one that also matches a narrower `Bash(aws s3 ls)` allow. If you need "all of `aws` except one safe subcommand", a deny rule is the wrong instrument.
2. **The same applies between ask and allow.** A matching ask rule prompts even when a more specific allow rule matches the same call.

⚠️ **Deny is absolute in every direction across scopes, not just downward.** The obvious case is managed deny beating a project allow. The documentation also confirms the reverse: *"a user-level deny blocks a project-level allow, because deny rules from any scope are evaluated before allow rules."* Deny isn't a property of the managed layer — it's a property of the rule type. A developer can therefore harden their own machine beyond org policy, which is a useful thing to tell a nervous engineer.

> 💡 **The escape hatch for "allow everything except a few things".** Because deny can't carry exceptions, the documented pattern is to allow broadly and use a **`PreToolUse` hook** to reject the specific cases. Hooks don't bypass permission rules — deny and ask still evaluate regardless of what the hook returns — but **a hook exiting with code 2 blocks the call *before* permission rules are evaluated**, so it beats an allow rule. That asymmetry is the whole reason the pattern works.

### Locking the Permission Model

Setting `allowManagedPermissionRulesOnly: true` in `managed-settings.json` prevents user and project settings from defining `allow`, `ask` or `deny` rules at all. Only managed rules apply. ✅ Confirmed exactly as the course states.

⚠️ **It does not cover MCP servers.** The documentation is explicit: *"Doesn't affect the MCP server allowlist; for that, set `allowManagedMcpServersOnly`."* The course's summary — *"Once locked, users cannot reclassify operations on their own"* — is true for tool permissions and false for MCP server access. The two locks are separate keys governing separate planes, exactly as Lesson 6.1's scenario established. A client who sets one and believes they have both has a gap.

The full family of `allowManaged*Only` locks, which the course never assembles in one place:

| Lock | Governs |
|---|---|
| `allowManagedPermissionRulesOnly` | `allow` / `ask` / `deny` tool rules |
| `allowManagedMcpServersOnly` | The MCP server allowlist |
| `allowManagedHooksOnly` | Which hooks load |
| `sandbox.filesystem.allowManagedReadPathsOnly` | Filesystem read paths |
| `sandbox.network.allowManagedDomainsOnly` | Network domains |

Every one of these follows the same shape: **the managed allowlist becomes the only one consulted, while denylists still merge from all sources.** Learn the shape once and all five are predictable.

> 💡 **`strictPluginOnlyCustomization`** is the sledgehammer version and belongs in the same conversation: it blocks skills, agents, hooks and MCP servers from user and project sources entirely, so they can only arrive via plugins or managed settings. `true` locks all four; an array such as `["skills", "hooks"]` locks only the named ones. This is the enforceable form of the Course 5 plugin-governance story.

⚠️ **`disableBypassPermissionsMode` is the exception to the managed-only pattern** — it works from **any** scope. A developer can set it in their own settings to lock themselves out of bypass mode. Useful to know when a security team asks whether individuals can opt into stricter policy than the org requires. They can.

### The Ownership Line

The two-bucket split is the structure to reach for whenever a client asks who is responsible for what.

**Anthropic owns — cannot be disabled or reconfigured by any customer:**

| Layer | Contents | In a security review |
|---|---|---|
| **Model safety** | Constitutional AI, RLHF safety training, weight-level refusal, usage policy enforcement | The line you point to when a client asks whether they can weaken the model's safety behaviour. They can't — **and that's a feature, not a gap.** |
| **Platform integrity** | Runtime classifiers, pre-release evaluation, platform-level protections | Applied universally, not per-tenant. The client doesn't configure or see these, so they don't belong in the client's section of the questionnaire. |

**The client configures:**

| Layer | Contents | In a security review |
|---|---|---|
| **Operation gating** | Allow / ask / deny rules, role-based access, connector consent, permission policies | Where your work as the consultant is visible. The allow/ask/deny model *and who can change it* is the heart of the client's section. |
| **Audit and governance** | Managed settings, SSO and SCIM, retention windows, Compliance API access, review workflows | Maps directly onto FinCo's three non-negotiables — Okta SSO, traceability, written review — each with a configurable control. |

> 💡 **Why the split is worth memorising as a *structure*, not a list.** A security questionnaire asks dozens of questions that all reduce to "can you turn this off?" Sorting each into the right bucket answers it immediately: Anthropic's layer is *"no, and deliberately so"*; the client's layer is *"yes, here's the key and here's who holds it"*. Getting a question into the wrong bucket is how consultants end up promising configurability that doesn't exist.

### Roles and Consent

| Role | Scope |
|---|---|
| **Primary Owner** | Full organisational control, billing, access to all settings. **One per organisation.** The seat for the person who answers for the whole deployment. |
| **Owner** | Member management, connector approval, managed-settings configuration. The operational admin role for day-to-day governance — this is who actually edits `managed-settings.json`. |
| **Admin** | Delegated administration — invite and remove members, modify roles, enable native and custom integrations. |
| **Member / User** | Uses Claude Code and configures personal settings within the admin's boundaries. Cannot override managed settings. |

*At FinCo:* Primary Owner is one accountable person client-side; Owner sits with the security or platform team; the 1,800 developers are members, working freely inside guardrails they cannot loosen — which is precisely what the security team's non-negotiables require.

**Connector consent** is a separate gate. OAuth-scoped MCP connections require approval before per-user resource access activates. The distinction matters: **the allowlist says which servers may exist; consent governs whether a given user's resources can actually be reached.** Two gates, not one.

⚠️ **Three corrections to the roles material.**

1. **The course's own two panels disagree on how many roles there are.** Its "Roles" panel says *"Four built-in roles: Primary Owner, Owner, Admin, Member"*, but the numbered walkthrough covers only three and spends the fourth slot on connector consent. **Admin is a real, separate role** — available on Team and Enterprise — and it is the one the walkthrough drops.
2. **The base role is documented as "User", not "Member".** The roles article and the members CSV export both label it `User`. Anthropic's own surfaces mix the two words, so treat them as the same role; just don't be thrown when a client's export says something different from the course.
3. 🚨 **The lesson's summary paragraph is backwards.** It reads: *"the Owner controls settings in the managed-settings.json file... The Primary Owner controls settings that users can configure within the bounds the Owner sets."* Primary Owner sits **above** Owner, not inside its bounds. The intended and correct statement is the one the paragraph ends on: **if it's in managed settings, only an Owner or Primary Owner can change it; if it's user-configurable, the user can change it, but only within the constraints the Owner has already set.** Lesson 6.1 confirms the role gate independently — server-managed settings require Owner or Primary Owner, and **the Admin role cannot view or edit them**.

Point 3 is worth carrying into a client conversation: the person who can *invite members* is not necessarily the person who can *change policy*. That separation is a control in its own right, and clients frequently assume "admin" means both.

### Custom Roles and Groups

The four defaults are a starting point; custom roles and groups are how governance scales.

| | **Roles** | **Groups** |
|---|---|---|
| **What they are** | Access controls — what a user can do | Collections of users — multi-purpose |
| **Built-ins** | Primary Owner, Owner, Admin, Member/User | — |
| **Beyond built-ins** | Admins can create custom roles | Created manually or synced from your IdP via SCIM |
| **Other jobs** | — | Govern spend limits by team or department; control which plugins reach which users |

**Custom roles are Enterprise-only** — a plan gate the course omits. The documented workflow is: create custom roles → assign them to groups → set members' role to **"Custom"**, at which point they have *no* default permissions and their access is determined entirely by the custom roles their groups carry. Custom roles can also grant **admin permissions** for specific areas such as billing or privacy **without making someone an Owner**, which is the clean answer to "our finance lead needs billing visibility but must not touch policy".

> ⚠️ **"Roles are additive — a user in multiple groups accumulates all roles from each"** is the course's claim and its stated reason for assigning groups carefully. I could not confirm accumulation semantics in the documentation, in either direction. The **advice** is sound regardless and the reasoning behind it is the examinable part: the right question on most deployments is not *"what role does this person need?"* but **"which group owns this function, and does this person belong in it?"** Don't state the accumulation rule as a documented guarantee in a design document.

**Governing connectors and skills by group, today.** There is no per-connector role control yet. The current path is to **bundle approved tools into an enterprise plugin and assign that plugin to groups via RBAC** — engineers get pre-approved connectors by default, governed and deployed before anyone logs in. That is what Day 1 access governance looks like at scale.

**On the roadmap:** connector-level role controls — restricting which roles may use a specific connector, or which capabilities within it — are not yet available. The planned model starts with on/off access per connector, then scoped capabilities within it. When a client asks whether they can control connector access by role, flag it as coming and offer the plugin-plus-RBAC pattern as the answer for now.

### What Lesson 6.2 Leaves Out

**Workspace trust gates project allow rules.** `permissions.allow` and `permissions.additionalDirectories` in a project's `.claude/settings.json` **grant capability**, so they apply only after the developer accepts the workspace trust dialog for that repository. Until then Claude Code reads them but doesn't apply them. `deny` and `ask` are unaffected, because they only restrict. The trust dialog lists exactly which allow rules and directories the folder would grant, so it doubles as a review step — a good detail for a security team worried about a malicious repository shipping its own permissions.

Trust is saved per workspace, keyed on the git repository root. **Trusting a parent directory doesn't apply a nested project's allow rules**, and starting Claude Code in a home directory holds trust for that session only.

**Remote Control and web sessions are org-level toggles, not permission rules.** On Team and Enterprise plans an Owner enables or disables both organisation-wide from the Claude Code admin settings. Remote Control can additionally be disabled per device via `disableRemoteControl`; **web sessions have no per-device key**. If a client wants web sessions off, that is an admin-console decision, not something you can write into `managed-settings.json`.

---

### Exam Focus: Permission Distinctions

- **Three categories: allow runs silently, ask prompts, deny blocks.** The value is deliberate categorisation, **not asking about everything** — that framing is the answer to the "does Claude always ask before bash?" question.
- **Allow non-destructive and high-frequency; ask on irreversible and network-leaving; deny on catastrophic.** Apply the principle rather than memorising the five examples.
- **Ask vs deny is a judgement-call test.** Legitimate but risky → ask. Never acceptable → deny. A shared-repo push is *ask*, because blocking it would break the job.
- **Evaluation is deny → ask → allow, first match wins, and specificity never breaks the tie.** A deny rule can't carry allowlist exceptions.
- **Deny wins from any scope**, not just from managed. A user-level deny beats a project-level allow.
- **`allowManagedPermissionRulesOnly: true` locks the permission model to admin rules** — but **not** the MCP allowlist, which needs `allowManagedMcpServersOnly`. Two planes, two keys.
- **Members configure their own settings; they cannot override managed settings.** Both halves are true simultaneously, which is what the true/false item is testing.
- **Two buckets: Anthropic owns model safety and platform integrity; the client configures operation gating and audit/governance.** Anthropic's layer cannot be turned off — present that as a feature.
- **Groups are multi-purpose, not access containers.** Roles *and* spend limits *and* plugin distribution — a group can exist purely for spend attribution with no role attached. "One group maps to one set of permissions" is false.
- **Custom roles are Enterprise-only**, and the "Custom" member role means *no default permissions at all* — access comes entirely from group-assigned roles.
- **No connector-level role control yet.** The current answer is an enterprise plugin assigned to groups via RBAC.

---

### Check Your Understanding: The Permission Model

**1. "A user with Member role can configure their own personal `settings.json` file."**

✓ **True.** Members control their personal settings layer. They cannot override managed settings, or shared project settings they lack write access to. Both halves hold at once — the managed layer sits above everything the individual can touch.

**2. "An admin can use `managed-settings.json` to prevent users from setting their own allow/deny rules."**

✓ **True.** `allowManagedPermissionRulesOnly: true` locks the permission model to admin-defined rules; users can no longer add or modify `allow`, `ask` or `deny` entries.

*Refinement:* it doesn't reach the MCP server allowlist — and note that the person who can do this is an **Owner or Primary Owner**, not the Admin role, per Lesson 6.1's role gate. The statement uses "admin" loosely.

**3. "Claude Code always asks for user approval before running any bash command."**

✗ **False.** Operations in the allow category run silently; only ask and deny trigger a prompt or block.

*Refinement:* it's false by default too, not only after configuration — there is a **built-in set of read-only bash commands** that don't require approval out of the box. The statement fails on both readings, which is why it's a safe answer either way.

**4. "In Claude Enterprise, groups function purely as access control containers — one group maps to one set of permissions."**

✗ **False.** Groups are multi-purpose: they govern access via roles, control spend limits by team or department, and determine which plugins are distributed to which users. **A group can exist purely for spend attribution with no role assignment at all** — which is the cleanest disproof of "purely access control".

---

### Scenario Question: Classify the Three Operations

> A FinCo developer's standard workflow includes three recurring operations: automatically running the test suite after saving files, pushing commits to the corporate GitLab host, and calling an internal Jira API to update ticket status. How should you classify these three for a standard Claude Code deployment at FinCo?

| Option | Verdict |
|---|---|
| **A** · All three as allow | ✗ Ignores that two of the three are irreversible or leave the environment. |
| **B** · Test → allow, GitLab push → ask, Jira API → ask | ✓ **Correct.** |
| **C** · Test → allow, push → allow, Jira API → ask | ✗ Treats a push to a shared corporate host as routine. It is irreversible and visible to every other developer. |
| **D** · All three as ask | ✗ Gates a non-destructive, high-frequency operation. Constant prompts train developers to approve without reading — this *reduces* real security. |

**Why B.** Test runs are non-destructive and high-frequency, so automating them costs nothing in risk and saves constant interruption. Pushes are irreversible and reach shared infrastructure, so they get a deliberate sign-off. The Jira call leaves the local environment, so it warrants an ask on first run even though it's routine.

> 💡 **D is the instructive wrong answer.** It looks like the cautious choice and it is framed as "maintain audit coverage", but prompt fatigue is a real failure mode: a developer who approves forty prompts a day stops reading them, and the one that mattered slips through. **Over-gating degrades security rather than adding to it.** That argument is worth having ready, because a nervous security team will propose exactly option D in a real kickoff.

⚠️ **One nuance the course glosses.** "Ask on first use" for the Jira call describes the *"Yes, don't ask again"* affordance rather than a distinct rule type — bash approvals persist per repository and per command, so the second call won't prompt. There is no `askOnce` category. If FinCo's requirement is that **every** call to an internal API is confirmed, that is a hook, not a permission rule.

---

## Lesson 6.3: Sandboxed Bash Execution and Filesystem Scoping

**Objective:** configure filesystem and network boundaries for a client's deployment, and explain why sandboxing enables autonomous operation rather than limiting it.

### What Sandboxing Buys You

| | What it does | Why it matters |
|---|---|---|
| **Define boundaries** | Explicitly scope which directories and network hosts are reachable | No ambiguity about what the agent can touch during an autonomous task |
| **Reduce approval prompts** | Claude operates inside the scope without interrupting | **Good scoping increases autonomy.** Inside a trusted boundary there is nothing to ask about, so the prompts that remain are the ones that matter |
| **Contain failure** | No access outside the defined scope | A bounded blast radius is what makes autonomous operation defensible in a security review. The boundary *is* the answer to "what's the worst case?" |

> 💡 **The framing to carry into a client conversation.** The sandbox is not a restriction on capability — it is what lets you *authorise* autonomous operation with confidence. A security team that hears "we're limiting what it can do" pushes back on scope; one that hears "we're defining the blast radius so we can safely stop asking" leans in. Same configuration, opposite reception.

The mechanism behind the autonomy claim is worth naming precisely: **the operating system enforces the boundary on the running process**, so it holds regardless of what the model chose to run *"and even if an allowed command does more than its name suggests."* That is a materially stronger guarantee than a permission prompt, which is evaluated against the command *string* before it runs.

### What the Sandbox Actually Covers

🚨 **The sandbox applies to Bash commands only.** The documentation is unambiguous: *"Sandboxing provides OS-level enforcement that restricts what Bash commands can access at the filesystem and network level. **It applies only to Bash commands and their child processes.**"*

The course says the sandbox "defines what Claude Code can touch". It defines what Claude Code's **shell** can touch. Claude's built-in `Read`, `Edit` and `Write` tools are governed by **permission rules**, not by the sandbox.

This lands directly on the lesson's own exercise. Putting `~/.aws/credentials` in `sandbox.filesystem.denyRead` blocks a *bash* read — `cat ~/.aws/credentials` fails. It does **not** stop Claude reading the same file with its Read tool. To actually close that path you need both:

```json
{
  "permissions": {
    "deny": ["Read(~/.aws/**)", "Read(./.env)", "Read(./.env.*)"]
  },
  "sandbox": {
    "filesystem": {
      "denyRead": ["~/.aws", "~/.ssh"]
    }
  }
}
```

The two layers are designed to be used together — *"paths from both `sandbox.filesystem` settings and permission rules are merged together into the final sandbox configuration"* — and the docs list `Read`/`Edit` deny rules and `WebFetch` domain rules alongside the sandbox keys as the complementary half.

> ⚠️ **This is the same finding Course 2 flagged**, arriving from the other direction: *"the built-in Bash sandbox is the narrowest layer and does not cover the built-in file tools."* Two courses now depend on it, which makes it the single most reusable correction in the package. **"It's sandboxed" is never a complete security answer — name the boundary.**

⚠️ **Platform support: macOS, Linux and WSL2 only. Native Windows is not supported** — on Windows you run Claude Code inside a WSL2 distribution. macOS uses the built-in Seatbelt framework with nothing to install; Linux and WSL2 need two packages. FinCo runs Jamf for macOS so the pilot is fine, but any Windows developers in a 1,800-person estate are a rollout question the lesson never raises. `/sandbox` opens a panel that reports what's missing.

### Scope Configuration: The Four Keys

✅ **All four key names in the course are correct**, which is worth stating plainly because the course hedges twice — *"key names are correct as of this writing, confirm against current documentation"* and *"illustrative, verify the exact key names"*. Verified against the current sandboxing reference: `sandbox.filesystem.allowWrite`, `sandbox.filesystem.denyWrite`, `sandbox.filesystem.denyRead`, `sandbox.network.allowedDomains` and `sandbox.network.deniedDomains` all exist as documented.

| Key | What it does |
|---|---|
| `sandbox.filesystem.allowWrite` | **Grants write access to paths *outside* the working directory** |
| `sandbox.filesystem.denyWrite` | Blocks writes to specific paths — sync folders, paths that must not be modified |
| `sandbox.filesystem.denyRead` | Blocks reads of specific paths — credential stores, sensitive files |
| `sandbox.filesystem.allowRead` | **Re-allows reading specific paths inside a `denyRead` region** *(course omits this)* |
| `sandbox.network.allowedDomains` | Which domains Bash commands can reach. Supports wildcards, e.g. `*.finco.internal` |
| `sandbox.network.deniedDomains` | Blocks specific domains **even when a broader `allowedDomains` wildcard would permit them** |

Deny beats allow here exactly as it does in the permission system, and for the same reason — which is why `allowRead` exists as a deliberate carve-out mechanism rather than a general-purpose allowlist.

⚠️ **`allowWrite` does not mean what the course says it means.** The course describes it as *"project working directories where Claude Code may read and write… typically the project root and its subdirectories"*, and its worked example sets `"allowWrite": ["~/finco-app"]` for the project directory. But by default *"commands inside the sandbox can write only to the working directory and the session temp directory."* The working directory is **already writable**. `allowWrite` is for paths *outside* it — the documented examples are `kubectl`, `terraform` and `npm` needing to write to caches or config outside the repo.

So the course's example config is not wrong so much as **inert**: it grants something already granted. The real question `allowWrite` answers is "which caches and config directories does the toolchain need?", and getting that list wrong is the most common cause of a sandbox that blocks legitimate builds. Answer the exam with the course's mapping; write the client's config from the toolchain's actual needs.

> 💡 The session temp directory is writable by default and `$TMPDIR` points at it for sandboxed commands. Note the asymmetry: unsandboxed commands keep your shell's `$TMPDIR`, so **sandboxed and unsandboxed commands resolve `$TMPDIR` differently**. To pass temporary files between them, write under the working directory instead. This is an obscure but genuinely time-consuming debugging trap.

### Protecting Credentials Properly

The course handles `~/.aws/credentials` with `denyRead`. There is a dedicated block that does the job better.

**`sandbox.credentials`** declares credential files and environment variables to protect from sandboxed commands, each with a `mode`:

```json
{
  "sandbox": {
    "credentials": {
      "files": [
        { "path": "~/.aws/credentials", "mode": "deny" },
        { "path": "~/.ssh", "mode": "deny" }
      ]
    }
  }
}
```

🚨 **There is no built-in credential deny list.** *"Only the files and variables you list are restricted."* Nothing protects `~/.aws/credentials`, `~/.ssh` or `GITHUB_TOKEN` unless you write them down. If a client assumes credential stores are protected out of the box, they are wrong, and this is worth stating explicitly in a security questionnaire.

**`deny` versus `mask` is the interesting choice.** `deny` removes the credential entirely — which also breaks the tools that need it, such as `gh` or `npm`. `mask` shows sandboxed commands a **per-session sentinel value**, and the sandbox proxy swaps in the real credential on outbound requests to hosts listed in `injectHosts`. *"The command and anything it logs never hold the real credential, but its requests still authenticate."*

That is the answer to the FinCo-shaped objection "we can't block the token, our tooling needs it". Two caveats: masking files is Linux and WSL2 behaviour (**macOS blocks the file instead**), and it requires `network.tlsTerminate` so the proxy can see request contents — without it, authentication simply fails, though nothing leaks.

> 💡 To strip Anthropic and cloud provider credentials from **all** subprocesses regardless of sandboxing, set `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`. Broader than the sandbox and worth knowing when the sandbox isn't available.

### The FinCo Pilot Scope

The exercise sorts five resources. All five verdicts are correct:

| Resource | Verdict | Reasoning |
|---|---|---|
| `~/finco-app` | **Allow** | The project working directory — what the task needs |
| `~/Dropbox` | **Deny** *(write)* | A cloud sync folder is a data-exfiltration path, blocked even inside an allowed parent |
| `~/.aws/credentials` | **Deny** *(read)* | A credential store has no place in an assisted coding task |
| `npm.finco.internal` | **Allow** | Approved internal tooling the task needs |
| `registry.npmjs.org` | **Deny** | The security team wants public registries explicitly blocked, with an audit record |

The course's resulting config, corrected for the two issues above — `allowWrite` scoped to what actually sits outside the working directory, and credentials moved to their dedicated block with the permission-rule counterpart:

```json
{
  "permissions": {
    "deny": ["Read(~/.aws/**)"]
  },
  "sandbox": {
    "filesystem": {
      "denyWrite": ["~/Dropbox"],
      "denyRead": ["~/.aws"]
    },
    "credentials": {
      "files": [{ "path": "~/.aws/credentials", "mode": "deny" }]
    },
    "network": {
      "allowedDomains": ["npm.finco.internal"],
      "deniedDomains": ["registry.npmjs.org"]
    }
  }
}
```

Reproduce the course's version in the exam; hand a client this one.

### Network Egress Prompts by Default

⚠️ **The default is not deny — it is prompt.** *"The first time a command needs a new network domain, Claude Code prompts for approval."* No domains are pre-allowed; `allowedDomains` exists to **avoid the prompt**, not to create a boundary that otherwise wouldn't exist.

That distinction decides the second scenario question. Two documented ways to make unlisted domains fail instead of prompting:

| Setting | Behaviour |
|---|---|
| `sandbox.network.strictAllowlist: true` | *"Denies sandboxed commands access to any host outside the allowlist instead of prompting."* Requires v2.1.219+. Settable in user, managed or CLI settings — **no effect in a repository's `.claude/settings.json`** |
| `sandbox.network.allowManagedDomainsOnly: true` | Only managed `allowedDomains` and `WebFetch(domain:...)` allow rules count. *"Non-allowed domains are blocked automatically without prompting"* |

The allowlist both consult is the same one: `allowedDomains` plus domains from `WebFetch(domain:...)` allow rules. Note that `strictAllowlist` applies to **sandboxed commands only** — in-process tools like `WebFetch` still follow their own permission rules.

⚠️ **"This is not a per-developer setting" is wrong as stated.** The course says network egress *"is an org-level admin control… not a per-developer setting"*. `strictAllowlist` is settable at **user** scope; what it cannot be set from is **project** scope (`.claude/settings.json` and `settings.local.json` are ignored). The right sentence is "not a per-*repository* setting" — and the reason it functions as an org control is `allowManagedDomainsOnly`, which makes the managed allowlist exclusive. The course's *conclusion* is achievable; the mechanism it names isn't the one that achieves it.

### Enforcing the Sandbox Organisation-Wide

🚨 **The sandbox fails open by default.** *"If the sandbox cannot start because dependencies are missing or the platform is unsupported, Claude Code shows a warning and runs commands without sandboxing."* Set **`sandbox.failIfUnavailable: true`** to make that a hard failure — *"intended for managed deployments that require sandboxing as a security gate."*

For FinCo this is not optional. A Linux developer missing the two sandbox packages, or anyone on native Windows, gets **unsandboxed execution with a warning** — precisely the state the security review was meant to rule out. This is the third fail-open default in Course 6, after `forceRemoteSettingsRefresh` (6.1) and the version keys' invalid-value handling. **The pattern is worth naming for the client: Claude Code's defaults favour availability over enforcement, and every one of them has an opt-in switch.**

💡 **Configuring the sandbox at managed scope locks it automatically.** *"When managed settings configure `sandbox.filesystem` at all, or list any `sandbox.credentials.files` entry with `mode: deny`, only managed settings can set the key."* There is no separate lock to remember here — unlike permissions and MCP, which need their explicit `allowManaged*Only` keys. To relax such a deployment you must set `"disabled": true` in managed settings.

Note also `sandbox.filesystem.disabled`, which turns the filesystem layer off while keeping network isolation (v2.1.216+). It is settable from user, managed and CLI settings but **not** project settings — and a `credentials.files` deny entry's read block **holds even when filesystem isolation is disabled**.

### What Lesson 6.3 Leaves Out

**`/sandbox` is not a permission mode**, and the distinction is examinable. Permission modes decide *whether a tool call runs and whether you're prompted*; the sandbox restricts *what a Bash command can access once it runs*. The sandbox's **auto-allow mode** — which approves Bash commands because the boundary contains them — is a different thing from **auto mode**, which uses a classifier to review actions. They work independently and can be combined.

**`--dangerously-skip-permissions` skips protected-path checks too.** A small number of things still prompt: explicit ask rules, connector tools the organisation set to `ask`, MCP tools marked `requiresUserInteraction`, removing `/` or the home directory, and cross-session messaging safeguards. Everything else goes through. Worth knowing before a developer asks why the flag exists.

**Anthropic's baseline egress controls.** The course asserts that Anthropic enforces domain allowlists, URL sanitisation and exfiltration defence across all deployments. That fits the two-bucket model from Lesson 6.2 — it belongs in Anthropic's bucket, not the client's — but I could not find it stated in those terms in the Claude Code documentation. Use the two-bucket structure to frame the answer; don't quote the three specific mechanisms as a documented commitment.

---

### Exam Focus: Sandbox Distinctions

- **Sandboxing enables autonomy, it doesn't limit it.** Clear boundaries mean fewer prompts, not more. If an option frames the sandbox as a capability restriction, it is the distractor.
- **The boundary is the answer to "what's the worst case?"** That is the sentence for a security review.
- **Four keys, two planes:** `sandbox.filesystem` (`allowWrite`, `denyWrite`, `denyRead`) and `sandbox.network` (`allowedDomains`, `deniedDomains`). Deny beats allow on both, **even inside an allowed path**.
- **Settings are policy; prompt instructions are guidance.** A boundary belongs in `managed-settings.json`, never in CLAUDE.md. This is Course 4's enforcement-layer rule reappearing, and it decides the first scenario outright.
- **Grant what the task needs, deny what could exfiltrate.** Sync folders and public registries are the archetypal denies; credential stores are the archetypal `denyRead`.
- **An explicit deny is an audit record**, not just a technical control. That's why "allow the internal registry *and* deny the public one" beats "allow the internal registry only" — the security team asked for evidence, not just an outcome.
- **A proxy is a network architecture decision, separate from sandbox configuration.** If a proxy is agreed, you allowlist the *proxy host* and deny public registries — you never deny the internal registry.
- 🚨 **Client-facing:** the sandbox covers **Bash only**. Pair `sandbox.filesystem` with `Read`/`Edit` permission deny rules, and set `failIfUnavailable: true` or it fails open.

---

### Scenario Question: Where a Filesystem Boundary Belongs

> A client's security team wants Claude Code to run tests and commit to Git, but needs to prevent it from touching the cloud sync folder at `~/Dropbox`. Where does this configuration belong?

| Option | Verdict |
|---|---|
| **A** · A CLAUDE.md project instruction | ✗ CLAUDE.md is context, not enforcement. Natural-language guidance can be misread, and it cannot survive a developer editing the file. |
| **B** · `managed-settings.json` with a directory deny rule | ✓ **Correct.** Admin-enforced; cannot be overridden by the developer, a project file, or an instruction. |
| **C** · The user's personal `settings.json` | ✗ Right mechanism, wrong owner. The developer could remove it, so it isn't a control the security team can rely on. |
| **D** · Not configurable | ✗ It is configurable at multiple layers. |

**Why B.** The recurring principle: **settings files are policy; prompt instructions are guidance.** When a security team asks where a control lives, the answer should be settings, not instructions.

> 💡 **C is the more interesting wrong answer than A.** A is wrong on *mechanism* — a well-briefed candidate rules it out immediately. C is wrong only on *ownership*, and it would genuinely work on the developer's machine today. That's the distinction the question is really testing: a control the subject of the control can remove is not a control. The same reasoning decides most "where does this belong" questions in the track.

---

### Scenario Question: Internal Registry Access

> During FinCo's pilot, a developer reports that Claude Code cannot reach the internal npm registry (`npm.finco.internal`). The security team has also asked you to ensure Claude Code cannot reach public package registries directly. What is the correct sandbox configuration approach?

| Option | Verdict |
|---|---|
| **A** · Add `npm.finco.internal` to `allowedDomains` **and** public registries to `deniedDomains` | ✓ **Correct.** Grants the access the developer needs and creates the explicit block record the security team requires. |
| **B** · Remove all network restrictions | ✗ Solves the developer's problem by discarding the requirement. |
| **C** · Add `npm.finco.internal` to `allowedDomains` only | ✗ *(defensible, and closer to right than it looks)* |
| **D** · Block `npm.finco.internal` and route package operations through a proxy | ✗ Backwards. If a proxy is agreed you allowlist the **proxy host** and deny public registries — you never deny the resource the developer needs. |

**Why A.** Two requirements, two configuration steps. The deny entry is doing governance work rather than technical work: the security team asked for public registries to be *explicitly blocked*, and an explicit rule is what appears in an audit.

⚠️ **C is wrong for a different reason than the course gives.** Its stated rationale is *"Claude Code will be blocked from everything else by default"* — and by default it is **not** blocked, it **prompts**. So C leaves a developer able to approve `registry.npmjs.org` at the prompt, which is exactly what the security team asked you to prevent.

But note where that leaves the real configuration: if you set **`strictAllowlist: true`** or **`allowManagedDomainsOnly: true`**, then unlisted domains *are* denied without prompting, and C's mechanism becomes sound. **A is still the better answer** — the explicit deny survives someone later widening the allowlist with a wildcard, since `deniedDomains` blocks *"even when a broader `allowedDomains` wildcard would otherwise permit them."* For a real FinCo deployment: do all three.

---

## Lesson 6.4: SSO, SCIM and IP Allowlisting

**Objective:** guide a client through SSO setup, choose the right provisioning model, and configure network-level access controls before go-live.

### Why Identity Matters

Without SSO you have Claude accounts. With SSO you have a governed workforce.

SSO — **SAML 2.0 or OIDC** — routes all users through the client's identity provider. **Domain capture** ensures every user on the company domain lands in the right workspace, with no shadow personal accounts. The governance payoff is one identity, one audit trail, one off-boarding flow: when a developer leaves, Claude access is deprovisioned with everything else.

> 🚨 **SSO without domain capture still leaves a gap.** Users can access Claude with personal accounts on the company domain. Domain capture is what closes it. This is the lesson's central principle and it recurs in the go-live checklist — SSO and domain capture are two controls, not one.

### Before You Enable SSO

🚨 **The lesson's largest omission, and it is a change-management problem rather than a technical one.** Enabling *"Require SSO for Claude"* has a documented consequence for anyone with an existing account who is **not** added to the SSO application:

> *"These users will be unable to access their existing Free/Pro/Team/Max accounts. Please note that these accounts are not deleted, but will be inaccessible as users are unable to log in via SSO."*

And the corresponding instruction:

> *"Advise employees who won't be added to the SSO application to save or export their conversation history if SSO will be enforced."*

At FinCo's scale this is a real task with a real deadline. Some proportion of 1,800 developers will have signed up for a personal Pro account on their work email during evaluation. On the day SSO is enforced, every one of them who isn't in the Okta application loses access to their history — not deleted, but unreachable. **Communicating an export deadline before the cutover belongs on the go-live plan**, and it is the kind of thing that turns a clean technical rollout into a bad week.

⚠️ **Three actions are effectively irreversible.** Worth knowing before you advise a client to click:

| Action | Consequence |
|---|---|
| **Domain verification** | Permanent at the parent organisation level — no other parent organisation can claim that domain afterwards |
| **Detaching from a parent org** | Cannot be self-initiated; requires Anthropic support, and it **clears that organisation's domain verification and SSO/SCIM configuration** |
| **Restricting organisation creation** | *"Irreversible once toggled"* |

⚠️ **One IdP per parent organisation.** All linked organisations must use the same identity provider. For a bank that grows by acquisition — which is most banks — that constrains how subsidiaries can be brought in, and it is a question to ask in pre-kickoff rather than discover at merge time. Merge proposals also **expire after 14 days** if not approved.

**Prerequisites, in order:** verify the domain → configure SSO → then configure JIT or SCIM. The provisioning guide states plainly that it *"assumes you have already completed the steps in Set up single sign-on."* Provisioning is not an alternative to SSO; it sits on top of it.

### Provisioning Models

| Model | What it does | Plans | Right for |
|---|---|---|---|
| **SCIM** *(recommended)* | IdP-driven sync across the full lifecycle: provisioning, group changes, deprovisioning | **Enterprise and Console only** | Production at any scale |
| **JIT** | User created automatically on first SSO login | Team, Enterprise, Console | Getting started |
| **Manual** | Admin-managed seat invitations | All | Pilots of 20–50 users |

**The deciding factor is automated deprovisioning.** When someone leaves, access is revoked by the IdP without anyone remembering to do it — which is exactly what a security review wants to see at scale.

🚨 **SCIM is not available on Team plans.** The course never states a plan gate. A client scoping Team who has been told SCIM is the production default will need to move to Enterprise to get it. Since Lesson 6.2 established that **custom roles are also Enterprise-only**, and 6.1 noted managed policy settings sit with Enterprise in the plan comparison, this is the third Enterprise-gated control in Course 6 — worth consolidating into one upgrade conversation rather than three.

⚠️ **The course overstates JIT's weakness in two ways.**

1. *"JIT creates accounts but doesn't remove them. No deprovisioning."* The documented behaviour: *"users removed from your IdP app can no longer log in, but remain in the user list until they attempt to log in or are manually removed."* **Access is cut at the IdP.** What persists is the *record*, not the entitlement. That is a housekeeping and seat-billing problem, not the open door the course implies.
2. *"No group management."* JIT roles *"update manually or upon next login **if group mappings enabled**"* — so group mappings exist, they simply apply at next login rather than being pushed.

The honest comparison is therefore narrower and more defensible: **SCIM's advantages are automatic user-list cleanup, role and seat-type changes propagating from group membership, and no manual admin action** — not "JIT leaves former employees with access". Overstating the gap is how a consultant loses credibility with an identity team who already runs JIT elsewhere.

⚠️ **SCIM deprovisioning is not instantaneous.** *"Microsoft Entra only pushes SCIM changes every 40 minutes, so there may be a delay before changes appear."* FinCo uses Okta, so the specific number may differ, but the general point holds: SCIM revocation is *eventual*, on the IdP's push schedule. If a client asks "how fast is access revoked when someone is terminated?", the answer is a schedule, not "immediately" — and if they need immediate, that is what session timeout and tenant restrictions are for.

### The SCIM Rollout Pattern

Pilot 50–100 users → monitor for 2–4 weeks → expand by department → go org-wide.

> 💡 **"Run identity configuration in parallel with pilot design, not after it."** This is the same lead-time discipline Course 3 taught about network access and Vertex Model Garden approval: the work that blocks go-live is rarely the work that looks hardest. Identity involves a different team from the one running the pilot, so a serial plan adds weeks for no reason.

### Network and Session Controls

| Control | Answers | Notes |
|---|---|---|
| **IP allowlisting** | *"Who can reach Claude at all"* | Restricts access to approved IP ranges. Effective for on-premises and VPN-gated environments. A request from outside the ranges never connects |
| **Tenant restrictions** | *"Which Claude org they may use"* | Stops a developer on the corporate network signing into a personal or unsanctioned workspace — the shadow-AI gap IP allowlisting alone leaves open |
| **Domain capture** | *"Where company-domain logins land"* | Forces every login on the company domain into the governed workspace, without per-user configuration |
| **Session security** | *"How long a session stays useful"* | Session timeout and re-authentication intervals. Limits the window a hijacked or unattended session remains valuable |

✅ IP allowlisting and configurable session security are both confirmed as real Enterprise controls — *"network-level access control by restricting Claude to approved IP ranges"* and *"session timeout, re-authentication, and session management policies"* respectively.

> 💡 **The layering is the examinable idea.** IP allowlisting and tenant restrictions are not alternatives and not redundant. IP allowlisting is a **perimeter** control — it decides whether the request connects. Tenant restrictions are an **identity-routing** control — they decide which organisation the connected request may authenticate into. A developer inside the VPN passes the first and is still stopped by the second. Both belong in scope wherever shadow AI is a concern.

### Where Tenant Restrictions Actually Live

🚨 **Tenant restrictions are not an admin console setting.** The course's checklist presents the network controls with admin-console paths. Tenant restrictions are configured **on the customer's own network proxy**:

> *"When enabled, your network proxy injects an HTTP header into requests to Claude."*

```
anthropic-allowed-org-ids: <org-uuid-1>,<org-uuid-2>
```

Anthropic validates the header and blocks access from any organisation not in the list, returning a **403 — "Access restricted by network policy. Contact IT Administrator."** It applies across **claude.ai, the desktop app, API key authentication and OAuth tokens**, and is available to **Enterprise plans and Console organisations**.

Three practical consequences for an engagement:

1. **It is network engineering work, not a console toggle.** A different team, a change window, and a lead time — the same class of dependency Course 2 flagged about firewall rules. Raise it early.
2. **It requires the corporate proxy to be in the path.** For FinCo, whose tooling routes through VPN, that holds. For a client with developers on unmanaged home networks, it does not, and the control silently doesn't apply.
3. **You need the org UUIDs**, the same identifiers `forceLoginOrgUUID` uses — found at `claude.ai/admin-settings/organization`, or `platform.claude.com/settings/organization` for Console organisations.

### The Pair That Answers FinCo's Non-Negotiable

FinCo's second non-negotiable is *"every developer account must trace back to Okta."* Lesson 6.1 gave the client-side half; this lesson gives the network-side half, and **neither is sufficient alone**.

| Control | Layer | Enforcement quality |
|---|---|---|
| `forceLoginMethod` + `forceLoginOrgUUID` | Managed settings, on the device | **Client-side.** Lesson 6.1: *"not a security boundary"* — bypassable by a modified client, an older version, or the unenforced startup window. Also doesn't apply to Bedrock sessions |
| **Tenant restrictions** | The corporate network proxy | **Server-validated.** Anthropic checks the header and returns 403. A developer cannot remove a header their employer's proxy injects |

The documentation makes the relationship explicit — the authentication page points at tenant restrictions precisely *"to restrict which organizations your users can access with credentials the client supplies."*

> 💡 **This is the strongest architectural answer in Course 6 so far, and it is worth assembling deliberately for the questionnaire.** The managed-settings pin is the *policy statement*; tenant restrictions are the *enforcement*. Present them together and FinCo's identity requirement has an answer that survives the follow-up question "and what if a developer doesn't want to comply?" Present only the first and the honest answer is "we ask nicely".

### Plan Gates at a Glance

Consolidated across Course 6, because the course states none of them:

| Capability | Team | Enterprise | Console |
|---|---|---|---|
| SSO (SAML 2.0 / OIDC) | ✅ | ✅ | ✅ |
| JIT provisioning | ✅ | ✅ | ✅ |
| **SCIM provisioning** | ❌ | ✅ | ✅ |
| **Tenant restrictions** | ❌ | ✅ | ✅ |
| **Custom roles** *(6.2)* | ❌ | ✅ | — |
| Server-managed settings *(6.1)* | ✅ | ✅ | — |

### What Lesson 6.4 Leaves Out

**Session timeout is a compensating control, not just hygiene.** The checklist correctly files it as post-launch, and for a go-live decision that is right. But note where it becomes load-bearing: because SCIM deprovisioning runs on the IdP's push schedule, a terminated employee's *existing session* is what shortens the exposure window. If a client's security team asks about immediate revocation on termination, session timeout is part of the honest answer alongside the SCIM schedule.

**The exact console paths are not documented.** The course gives confident menu paths — *Admin console → SSO settings*, *→ Domain management*, *→ Provisioning*, *→ Network controls*, *→ Security settings*. These read as illustrative rather than verified; the identity and access controls live under their own documentation section and the guide doesn't specify menu paths for all of them, and tenant restrictions aren't in the console at all. Use the paths as a mental model of *what* to configure; check the console for *where* on the day.

---

### Exam Focus: Identity Distinctions

- **SSO gives you one identity, one audit trail, one off-boarding flow.** That triple is the governance case in a sentence.
- 🚨 **SSO alone is not enough — domain capture closes the personal-account loophole.** The course states this twice, which means it is examinable. Any option offering SSO *without* domain capture is incomplete.
- **SCIM is the answer whenever automated deprovisioning or group sync is a requirement, regardless of size.** The decision tree collapses to that one condition — size only decides whether manual is *temporarily* survivable.
- **JIT creates but doesn't clean up. Manual doesn't scale past 20–50.** Both are starting points, never destinations.
- **IP allowlisting = who can reach Claude. Tenant restrictions = which Claude org they may use.** The cleanest pairing in the lesson, and the distractor is using one where the question describes the other. Shadow AI on the corporate network is *always* the tenant-restrictions answer.
- **Four controls before go-live: SSO, domain capture, SCIM, IP allowlisting.** Session timeout is post-launch tuning; manual invitations are the wrong approach at scale, not merely a slower one.
- **Run identity configuration in parallel with pilot design**, not after it — same lead-time discipline as network access in Course 2 and Model Garden approval in Course 3.
- 🚨 **Client-facing:** tenant restrictions are configured on the **client's proxy**, not in the admin console; **SCIM needs Enterprise**; and **enforcing SSO locks existing personal accounts out** — communicate an export deadline.

---

### Check Your Understanding: The Go-Live Checklist

> FinCo has 1,800 developers, uses Okta, and requires all corporate tooling to route through VPN. Which identity and access controls must be in place before any developer uses Claude Code in production?

| Control | Verdict | Reasoning |
|---|---|---|
| **SSO through Okta** | ✅ **Required** | Without it, developers authenticate directly with Anthropic, bypassing Okta entirely. Non-negotiable given FinCo's second requirement. |
| **Domain capture** | ✅ **Required** | Prevents sign-ups with personal addresses. Without it, accounts created during the pilot never fall under corporate governance. |
| **SCIM provisioning from Okta** | ✅ **Required at this scale** | Manual seat management for 1,800 developers is not viable and creates audit gaps when people leave or change teams. |
| **IP allowlisting to corporate VPN** | ✅ **Required given the posture** | Adds a network-layer enforcement point alongside SSO. FinCo already routes corporate tooling through VPN, so the control matches an existing constraint. |
| **Session timeout configuration** | ⏳ **Post-launch** | Tuning, not a blocker. Schedule it in the 30-day review. |
| **Manual seat invitations to all developers** | ❌ **Wrong approach** | Not a slower path to the same place — it is the thing SCIM exists to replace. |

**The reasoning that generalises:** each required control closes a distinct gap. SSO governs *authentication*, domain capture governs *account creation*, SCIM governs *the lifecycle*, IP allowlisting governs *the perimeter*. Drop any one and a specific, nameable hole opens. Session timeout narrows an existing window rather than closing a gap — which is exactly why it can wait.

> ⚠️ **Two additions for a real FinCo go-live.** **Tenant restrictions** belong on this list too, since IP allowlisting alone leaves the shadow-AI gap the lesson itself describes — and they need proxy work with its own lead time. And the **existing-account export deadline** is a go-live communication task, not a control, but it will cause more noise on cutover day than anything else here.

---

## Lesson 6.5: ZDR, Custom Retention and Data Usage Policy

**Objective:** answer a client's data retention questions accurately, and identify when ZDR or a BAA needs to be in the engagement scope.

> 💡 **Cross-reference.** Course 3 covers ZDR scope and the two-halves retention split from the deployment-architecture angle. This lesson approaches the same ground from the client-conversation angle. Where the two disagree, the divergence register resolves it — and on one number they do disagree with the course, in the same direction.

### Three Levers, Often Confused

Clients routinely ask for all three when they need one.

| Lever | Type | What it does |
|---|---|---|
| **No-training commitment** | **Default** | Enterprise data is never used to train Claude models. Applies to all commercial plans by default — no agreement, no configuration |
| **Custom data retention** | **Admin-set** | Admins configure retention windows per surface, from 1 day to indefinite, in the admin console. Not the same as ZDR |
| **Zero Data Retention** | **Contract** | Anthropic stores no inputs or outputs. Requires a separate Anthropic agreement — **not self-serve** |
| **HIPAA path** | **Contract** | BAA plus ZDR. With both in place the BAA automatically extends to Claude Code |

**What no-training does *not* do:** it doesn't change how long data is stored or who can access it. A client worried about retention or staff access needs a different lever — this one is already on.

> 🚨 **The most common client confusion: they ask for ZDR when they want custom retention.** ZDR means Anthropic holds nothing. Custom retention means you control how long it's held. Both coexist with the no-training commitment every commercial client already has.

⚠️ **The lesson contradicts itself on what ZDR requires.** Two passages say ZDR *"requires a separate BAA and custom contract"* and that *"ZDR is a contract-level agreement that requires a BAA."* **Backwards.** ZDR requires an agreement with Anthropic, arranged through the account team after an eligibility review — **no BAA involved**. The BAA is a *HIPAA* instrument. The dependency runs the other way: HIPAA coverage *for Claude Code* requires ZDR, not the reverse. Healthcare customers can sign a BAA for the Claude API with **no** ZDR requirement at all.

🚨 **The no-training commitment does not cover consumer plans.** *"We will train new models using data from Free, Pro, and Max accounts when this setting is on (**including when you use Claude Code from these accounts**)."* If a client's developers run Claude Code on personal Max subscriptions — which is common, and often invisible to the security team because that usage never touches an org API key — the no-training answer they were given is **false for those sessions**. Worth checking during discovery, and a strong argument for the `forceLoginMethod` / `forceLoginOrgUUID` pin from Lesson 6.1.

### Parsing the Client Ask

When a security officer says *"can you ensure Anthropic does not keep any of our code?"*, it is almost always about **custom retention** — who can access conversation data and for how long. It is rarely about ZDR.

> **The diagnostic question:** *"Are you concerned about Anthropic staff accessing your data, or about data being used to train future models?"* The answer tells you whether standard enterprise protections already address the concern, or whether a ZDR contract discussion is warranted.

| What the client says | The control that answers it |
|---|---|
| *"How long does Anthropic hold our conversations, and can we control that?"* | **Custom retention** — duration and control, admin-configurable, no contract |
| *"We need a guarantee our code is never used to improve your models."* | **No-training** — already on, by default, on every commercial plan. The reassuring answer is that they have it |
| *"For this workload, Anthropic must not store our inputs or outputs at all."* | **ZDR** — the genuine case. Flag that it needs a separate agreement and isn't self-serve |
| *"We handle PHI and need Claude Code covered under our BAA."* | **BAA + ZDR** — a BAA alone doesn't cover Claude Code |

> 💡 **Why the diagnostic question is the actual skill.** Three of these four asks sound identical when a client phrases them casually, and the wrong reading is expensive in both directions: promising ZDR starts a procurement cycle the client didn't need, while offering a retention setting to someone who genuinely needs ZDR loses the deal at legal review. **The question separates *storage* from *training*, which is the axis the four levers actually differ on.**

### What ZDR Actually Covers

🚨 **"Anthropic stores nothing at all" is not what a ZDR arrangement delivers, and this is the lesson's most consequential simplification.** The documented scope is narrower than the phrase implies.

**ZDR covers:** the Messages and Token Counting APIs for eligible features; **Claude Code** used either with API keys from a Commercial organisation or through Claude Enterprise with ZDR enabled; and Claude Platform on AWS on request.

**ZDR explicitly does *not* cover:**

| Not covered | Consequence |
|---|---|
| **Claude Team and Enterprise product interfaces** | 🚨 A ZDR organisation's **claude.ai chat is still retained**. The only exception is Claude Code used through Enterprise with ZDR |
| Console and Workbench | Any prompt testing sits outside the arrangement |
| Claude Managed Agents | Stateful — session transcripts persist until deleted |
| Consumer plans (Free, Pro, Max) | Including Claude Code from those accounts |
| Claude for Excel | Not currently eligible |
| **Fable 5 and Mythos 5** | Require 30-day retention — see below |
| Stateful API features | Batch (29-day), Files (until deleted), code execution (up to 30-day containers), MCP connector, Agent Skills |
| CORS | *"Not supported for organizations with ZDR arrangements"* — browser calls must route through a backend proxy |
| Flagged content and legal holds | Up to **2 years**, regardless of arrangement |

Also: **if metrics logging is enabled in Claude Code, productivity data such as usage statistics is exempted from ZDR** and may be retained. A client who has both ZDR and an analytics dashboard should know those two things are in tension.

⚠️ **ZDR fails open; HIPAA fails closed.** This asymmetry is worth memorising:

> Under HIPAA readiness, the API **blocks** a request using a non-eligible feature and returns a `400`. Under ZDR, *"the API does **not** block these features; using one is a choice to step outside your ZDR arrangement for that specific data."*

So a developer at a ZDR client can silently take data outside the arrangement by calling the Files API, and nothing will warn them. That is a genuine finding for a security questionnaire — and the fourth fail-open default in Course 6.

### Default Retention by Surface

The course's table, annotated:

| Surface | Course's claim | Status |
|---|---|---|
| **Claude.ai Enterprise** | Admin-configurable, minimum 30 days, **indefinite by default** | Plausible — claude.ai chat, file and project content *"follows your organization's retention policy set in Organization settings > Data and privacy"*, so the setting exists |
| **Claude Code** | Admin-configurable; **indefinite if no policy set** | ⚠️ **Contradicted.** The Claude Code data usage page states commercial users (Team, Enterprise, API) get a **"Standard: 30-day retention period"** |
| **Cowork** | Chat history local to the device, no server-side retention | Not verified against documentation |
| **Office Agents** | 30-day product-enforced deletion, not admin-configurable | Not verified against documentation |

🚨 **On the Claude Code number the course and the documentation disagree, and Course 3's notes side with the documentation** — they already record 30 days server-side for commercial plans plus 30 days of local plaintext transcripts under `~/.claude/projects/`, tunable with `cleanupPeriodDays`.

The practical guidance: **do not quote either default to a client. Open their console and read the configured value.** "Indefinite by default" and "30 days standard" produce opposite answers to a security team's most-asked question, and being wrong in the reassuring direction is the worse failure. The course's underlying advice survives regardless — **confirm the retention policy is deliberately set before go-live**, rather than assuming a default exists that suits the client.

> 💡 The **local** half is the part clients never think to ask about and the part that earns trust when you volunteer it. Transcripts sit in **plaintext** on the developer's laptop for 30 days by default. For FinCo, that reframes part of the retention question as an endpoint-management question — which is the same move the Cowork row makes.

### The Retention Numbers Nobody Asks About Until Audit

None of these appear in the lesson, and each is a plausible questionnaire item:

| Data | Retention |
|---|---|
| Compliance API **Activity Feed** and remote session transcripts | **6 years** |
| Transcripts shared via `/feedback`, `/bug` or `/share` | **5 years** |
| Session-quality survey transcripts, if the user opts in | Up to **6 months** |
| Content flagged by trust and safety, or under legal hold | Up to **2 years**, even with ZDR or HIPAA |
| Local Claude Code transcripts (`~/.claude/projects/`) | 30 days, plaintext, `cleanupPeriodDays` |

The 6-year figure is the one to have ready: a client asking *"how long is the audit trail available?"* is asking a retention question with a much longer answer than the conversation-retention one they asked five minutes earlier. The 5-year `/feedback` figure is worth a policy decision too — `DISABLE_FEEDBACK_COMMAND=1` exists, and organisations with ZDR or a HIPAA agreement never see the transcript-share prompt at all.

### The HIPAA Path

✅ **The course's claim is confirmed, and it is a sharp, non-obvious fact worth having exactly right:** a BAA alone does not cover Claude Code. With a BAA executed **and ZDR activated**, the BAA automatically extends to Claude Code, applying to that customer's API traffic through it. ZDR is enabled per organisation, so each organisation needs it separately.

⚠️ **What the course omits is why this is unusual.** For the Claude **API**, the standard arrangement is **HIPAA readiness** — a signed BAA plus a HIPAA-enabled organisation, self-serve from the Console. The documentation is explicit that *"if your organization handles PHI, HIPAA readiness is the arrangement to use; **you do not also need ZDR**."* HIPAA readiness applies broader safeguards — encryption, access controls, audit logging across the lifecycle — rather than requiring deletion.

**Claude Code is the exception.** It is listed under "What HIPAA readiness does not cover", which is precisely why the ZDR route exists for it. So the correct framing for a healthcare client:

- **Claude API workloads** → BAA + HIPAA readiness. ZDR not required.
- **Claude Code** → BAA + **ZDR**. HIPAA readiness does not reach it.

Three further facts a healthcare engagement will hit:

1. **HIPAA readiness is permanent.** *"Once enabled for your organization, the configuration is permanent and cannot be disabled by an administrator."*
2. **It is enforced at organisation level**, and non-eligible features are blocked outright. *"If you need both HIPAA-ready and general-purpose API access, use separate organizations for each."* That is an architecture decision, not a setting.
3. Standard-BAA enablement is self-serve in **Console → Settings → Privacy**; a negotiated BAA goes through the account team.

### Covered Models: The ZDR Trade-Off

**Claude Fable 5 and Claude Mythos 5 are designated Covered Models and require 30-day data retention, so they are not available under ZDR at all.** A request from an organisation whose retention configuration doesn't meet the requirement returns a `400 invalid_request_error`.

There is a documented escape: a ZDR organisation can enable **30-day retention for a single workspace** — Console → Settings → Workspaces → Privacy controls — making those models available there while every other workspace keeps zero retention.

> 💡 **This is the sharpest trade-off in the lesson and the course doesn't mention it.** "We want ZDR *and* we want your newest models" is a request a client can genuinely make, and the answer is a workspace-level carve-out rather than a yes or a no. It also means **model availability is now a data-governance decision**, which is a new axis on the model-selection conversation from Course 1.

### What Lesson 6.5 Leaves Out

**Bedrock and Vertex change who the data processor is.** The ZDR and HIPAA arrangements described here apply to the Claude API, *"where Anthropic is the data processor. On Amazon Bedrock and Google Cloud's Agent Platform, the cloud provider is the data processor."* For **FinCo, who are AWS-native and likely heading to Bedrock, this reframes the entire lesson**: their retention and compliance controls come from AWS, not from Anthropic, and the answer to "what's your retention policy?" is partly a question for their own AWS team. HIPAA readiness is not available on Bedrock or Vertex from Anthropic at all.

**Cowork and Office Agents rows are unverified.** Both are plausible and neither contradicts anything I found, but I could not confirm the local-only storage claim or the fixed 30-day Office Agents window in the documentation. Use them as exam answers; verify before putting them in a client deliverable.

---

### Exam Focus: Data Control Distinctions

- **Three levers, three levels of the relationship:** no-training is a **policy** applied by tier, custom retention is a **setting**, ZDR is a **contract**. Identifying which level a concern maps to tells you whether you're pointing at a settings screen or starting a procurement conversation.
- **ZDR ≠ no-training.** The classic true/false trap. No-training is automatic on commercial plans; ZDR is about *storage*, and going further than training.
- **The vague "do you keep our data?" is almost always custom retention.** Ask the diagnostic question — staff access, or model training? — before recommending anything.
- **ZDR is not self-serve.** Separate agreement, per organisation, after eligibility review. **Raise it in the sales cycle, not at go-live**, or the client waits on a contract.
- **A BAA alone does not cover Claude Code — ZDR must also be active**, and then the BAA extends automatically. Raise both with the Anthropic AE early when healthcare is in scope.
- **Custom retention runs 1 day to indefinite** and needs no agreement. "Delete Claude Code data after 7 days" is therefore **true** and self-serve.
- **Confirm the retention policy is deliberately set before go-live.** Don't assume a default that suits the client exists.
- 🚨 **Client-facing:** ZDR does **not** cover claude.ai Team/Enterprise chat, Console/Workbench, Managed Agents or stateful API features; **flagged content is retained up to 2 years regardless**; ZDR **fails open** where HIPAA fails closed; and **Fable 5 and Mythos 5 are unavailable under ZDR**.

---

### Check Your Understanding: Data Controls

**1. "ZDR means the organisation's data is not used to train Claude models."**

✗ **False.** That is the **no-training commitment**, which all commercial plans include automatically. ZDR goes further and different: Anthropic doesn't *store* inputs or outputs. They are separate controls and explaining them as such is what prevents the confusion this whole lesson is about.

*Refinement:* the statement is also false in a second way — no-training is **not** universal. Free, Pro and Max accounts *do* train when the setting is on, including Claude Code used from them.

**2. "An Enterprise customer can configure Claude Code to delete conversation data after 7 days."**

✓ **True.** Custom retention is admin-configurable from 1 day to indefinite, in the console, with no separate agreement.

*Refinement:* the documented **standard** for Claude Code on commercial plans is a 30-day retention period, so "7 days" is a tightening rather than a change from indefinite. Either way the answer to the question as asked is true, and it's true because custom retention needs no contract — which is the point being tested.

**3. "For a healthcare client, both a BAA and ZDR are required for Claude Code to fall under HIPAA coverage."**

✓ **True**, and this is the one worth memorising verbatim. A BAA alone is not sufficient for Claude Code; ZDR must also be activated, after which the BAA extends automatically.

*Refinement:* the requirement is specific to **Claude Code**. For Claude API workloads the standard path is HIPAA readiness, where *"you do not also need ZDR."* Claude Code is explicitly excluded from HIPAA readiness, which is exactly why it takes the ZDR route.

---

## Lesson 6.6: SOC 2 Type II, HIPAA and Client Controls

**Objective:** answer a client security questionnaire, direct them to the right compliance artefacts, and explain where Anthropic's responsibility ends and the client's begins.

### The Certification Stack

SOC 2 Type II is the baseline. The full stack covers more ground than most clients expect.

| Certification | What it covers | Who asks for it |
|---|---|---|
| **SOC 2 Type II** | General security controls, annually audited | Every enterprise client |
| **ISO 27001:2022** | International information security management | Enterprise and global clients |
| **ISO 27017 / 27018** | Cloud-specific controls and cloud privacy | Thorough security teams |
| **CSA STAR Level 2** | Independently assessed cloud security | Cloud-focused security teams |
| **UK Cyber Essentials** | UK baseline security scheme | UK public sector and supply chain |
| **HIPAA (BAA available)** | Protected health information | Healthcare clients |
| **FedRAMP High** | US government cloud — **Claude for Government only** | Federal agencies |
| **GDPR** | EU personal data | European clients |
| **NIST 800-171** | Government contractor data | Government contractors |
| **ISO 42001:2023** | **AI management systems** | Clients evaluating AI governance maturity |

✅ The stack is confirmed. ISO 42001:2023 is worth naming explicitly — it is the **AI-specific** management-system certification, and it is the strongest single signal for a client whose question is about AI governance maturity rather than general security. Most security teams don't know to ask for it, which makes volunteering it a credibility move.

⚠️ **FedRAMP has a second path the course doesn't mention.** The course's caveat is right — FedRAMP High authorisation belongs to **Claude for Government**, not standard Enterprise, and Claude for Government is available to government customers *and their contractors*. But Claude models running in **Amazon Bedrock in AWS GovCloud (US) are approved for FedRAMP High and DoD Impact Level 4 and 5 workloads**. So "can we use Claude in a FedRAMP High environment?" has two answers depending on the deployment path, and the cloud-native route is the one a client already on GovCloud will prefer. Confirm *which product and which path* before quoting coverage — the course's instinct is correct, its map is incomplete.

### How to Use the Trust Centre

Every artefact — reports, attestation letters, certificates and questionnaire responses — lives at **`trust.anthropic.com`**. Direct every security questionnaire and CIO conversation there.

> 💡 **The reason is not just accuracy, it's liability.** Answering certification questions from memory puts a date-stamped claim in writing on your side of the engagement. The trust centre is always current, and pointing to it moves the assertion to the party that owns it. This is the same principle as Course 3's *"certifications are self-serve — never promise a legal request cycle for documents available today."*

🚨 **But "publicly available" overstates it, and the course's true/false item marks that word true.** The trust centre is a **public index**; the artefacts behind it are **request-gated, and several are under NDA**. Documented examples: the 2025 SOC 2 Type 2 and CSA STAR L2 report, ISO 27001 and ISO 42001 certificates, HIPAA reports and the Claude for Government FedRAMP High authorisation package are all obtained by **requesting copies** through the portal; third-party **NIST 800-171r3 attestation letters are available under NDA**; and the full Claude for Government ATO package is available on request through a public-sector contact.

The distinction matters on a call. *"It's public, go download it"* followed by the client's security analyst hitting an NDA gate is a small, avoidable credibility loss. The accurate sentence is: **"Everything is at trust.anthropic.com — the index is open, and you request the reports themselves through the portal. A few come under NDA, which your legal team can turn around quickly."** That answer is just as reassuring and it survives contact with reality.

### The Ownership Model, Assembled

The same two-bucket split from Lesson 6.2, now stated as the answer to the questionnaire's underlying question.

| | Contents | Configurable? |
|---|---|---|
| **Anthropic owns — the model floor** | Constitutional AI, RLHF safety training, usage policy enforcement, runtime classifiers, platform integrity, pre-release evaluation | **No.** Universal, non-negotiable, cannot be turned off |
| **The client configures — the governance layer** | Managed settings, SSO and SCIM, retention windows, audit log access, connector governance, IP allowlisting, permission rules | **Yes — and should be.** This is where the engagement deliverables live |

> 💡 **"Who is responsible for what?" is nearly every security questionnaire's real question**, however it is phrased. Sorting each item into a bucket answers it immediately, and the two buckets have different *shapes* of answer: Anthropic's is *"no, and deliberately so"*; the client's is *"yes, here is the key, here is who holds it, and here is what we set it to."* The second shape is where a consultant's work becomes visible.

**The reframe worth rehearsing:** when a security team asks *"can our administrators reconfigure your safety classifiers?"*, the answer is no — and **that is reassurance, not a limitation.** A floor no customer configuration can go below is precisely what they want from a vendor. Deliver it as a feature.

### Running the Questionnaire

Four real questions, and how to route each:

| Question | Route |
|---|---|
| *"Do you hold a current SOC 2 Type II attestation, and can we see the report?"* | **Trust centre.** Yes it's held — but never quote certification details from memory |
| *"Can our administrators disable or reconfigure your runtime safety classifiers?"* | **Anthropic owns it.** Part of the model floor, universal and non-negotiable |
| *"Who sets how long our conversation data is retained, and where?"* | **Client configures it.** Retention windows are admin-set — the engagement's deliverables |
| *"You list FedRAMP High. Does that cover the standard Enterprise plan we're buying?"* | **Trust centre, plus the caveat.** FedRAMP High is Claude for Government. Confirm which product they need rather than implying coverage |

> 💡 **Three routes, and the fourth question shows why you need all three.** The FedRAMP item is the only one that combines a route with a *correction* — and answering it well means volunteering an inconvenient fact before the client discovers it. That is the behaviour the course rewards throughout the track: **naming the gap beats the technically-true-but-incomplete answer**, the same principle Course 3 taught about parity gaps and the gap memo.

### Operational Controls: Audit Logs and the Compliance API

The two controls a client security team asks about most — and the two the course conflates.

🚨 **The audit log export is much narrower than the course describes.** The course says audit logs *"track user activity, conversations, and admin changes with a rolling 180-day window and SIEM export available."* The documented feature is:

> *"a separate feature in claude.ai > Organization settings > Data and privacy that lets **owners and primary owners** download a **CSV** of organization events. It's significantly narrower than the Compliance API: **a capped lookback window, CSV download only, and no access to chat, file, or project content**."*

Three corrections in one sentence:

1. **It does not cover conversations.** Explicitly *"no access to chat, file, or project content."*
2. **There is no SIEM export from this feature** — CSV download only. SIEM correlation is a **Compliance API** capability.
3. **The 180-day figure is unverified.** The documentation says "a capped lookback window" without stating the number.

**The Compliance API is the real answer** for anything ongoing. *"Standardize on the Compliance API for ongoing programmatic use."* What it actually provides:

| | |
|---|---|
| **Available to** | Claude Enterprise **and** Claude Console customers — not Enterprise-only |
| **Covers** | Activity Feed; the directory of users, roles and groups across linked organisations; each organisation's effective settings; and for claude.ai organisations the underlying **chats, files, projects and remote sessions** — including Cowork session transcripts |
| **Two key types** | A **Compliance Access Key** (created in claude.ai) reaches every endpoint; an **Admin API key** (created in Console) reaches the **Activity Feed only** |
| **Retention** | ✅ **6 years** for the Activity Feed and remote session transcripts, confirming the course's "up to 6-year" figure. Note that claude.ai chat, file and project content follows the **organisation's retention policy** instead |
| **Rate limit** | 600 requests per minute per parent organisation |
| **Used for** | DLP, eDiscovery, legal hold, SIEM correlation |

⚠️ **The two-key distinction is an easy and expensive mistake.** A client whose IT team provisions an Admin API key from the Console will find they can read the Activity Feed and nothing else — no chats, no files, no directory. If the requirement is eDiscovery or DLP over content, they need a **Compliance Access Key created in claude.ai**. Get this wrong in a design document and the gap surfaces during the first legal hold.

> 💡 **Configure access before go-live, because the logs start accumulating from first use.** The course's operational point stands and is the practical one: retention windows only help if the collection was switched on. This is the same "set it deliberately before go-live" discipline as Lesson 6.5's retention policy.

### What Lesson 6.6 Leaves Out

**Inference hooks (beta) are the real-time governance control**, and the course never mentions them. Where the Compliance API retrieves records *after the fact*, inference hooks act **inline**: the organisation's own AI security server receives each governed prompt **before inference** and can **deny it in real time**.

For a regulated client this is a materially different capability from an audit trail — it is the difference between detecting a policy violation and preventing one. It also completes Course 6's enforcement ladder, which is worth assembling in one place:

| Layer | When it acts | From |
|---|---|---|
| CLAUDE.md | Guidance only | Course 4 |
| Permission rules | Before a tool call | Lesson 6.2 |
| Hooks | On lifecycle events, locally | Course 5 |
| Sandbox | OS-level, once a command runs | Lesson 6.3 |
| Managed settings | Before Claude runs | Lesson 6.1 |
| **Inference hooks** | **Before inference, server-side** | *(undocumented in the course)* |
| Compliance API | After the fact | Lesson 6.6 |

**The Analytics APIs are a separate family.** There are two — the Claude Enterprise Analytics API and the Claude Code Analytics API — returning aggregated usage and cost for IT, FinOps and platform teams. The Compliance API returns per-event records for security, legal and compliance. *"The two API families answer different questions, use different keys, and are provisioned separately."* If a client asks for "the audit and usage data", that is **two provisioning requests**, not one.

### The Course Artefact: OTel Config and Dashboard Spec

The Course 6 deliverable is the pair of documents that give a client's ops team visibility from day one:

1. **Adapt the OTel reference config** for the client environment — confirm the OTLP endpoint, set the service name, verify the connection to the collector.
2. **Design a three-metric dashboard spec** using the activation scorecard as the frame. For each metric define the **name**, the **data source**, and **what a healthy baseline looks like**.
3. **Commit both to the client project directory** so the ops team can pick them up after go-live.

> 💡 **Why the baseline column is the one that matters.** A metric without a healthy baseline is a number nobody acts on. The dashboard's job at handover is to reduce time-to-first-alert, and an alert needs a threshold. This is also the artefact that turns the engagement from a deployment into something the client's team can own — which is the same argument Course 5 made for the slash command catalogue.

---

### Exam Focus: Compliance Distinctions

- **SOC 2 Type II is the baseline every enterprise client opens with.** Answer *"yes, audited annually"* and route to the trust centre.
- **Route every certification question to `trust.anthropic.com`.** Never answer from memory — the page is current and the assertion belongs to the party that owns it.
- **FedRAMP High is Claude for Government, not standard Enterprise.** The single most likely compliance trap in this lesson. Confirm the product before quoting coverage.
- **ISO 42001:2023 is the AI-specific certification.** The answer when the question is about AI governance maturity rather than general security.
- **Two buckets: Anthropic owns the model floor, the client configures the governance layer.** *"Who is responsible for what?"* is the questionnaire's real question, and this split is the answer.
- **Safety classifiers cannot be reconfigured by system prompt or setting.** Deliver "cannot be turned off" as **reassurance, not limitation**.
- **Compliance API: up to 6 years, for DLP, eDiscovery and legal hold.** Configure access **before go-live** — logs accumulate from first use.
- **Compliance has two chapters:** what Anthropic certifies, and what the client configures. Knowing which chapter answers which question is the whole lesson.
- 🚨 **Client-facing:** the trust centre index is public but **the artefacts are request-gated, some under NDA**; the **audit log export is CSV-only with no conversation content and no SIEM export** — standardise on the Compliance API; and a Console **Admin API key reaches the Activity Feed only**.

---

### Check Your Understanding: Compliance Posture

**1. "FedRAMP High authorisation applies to all Claude Enterprise plans."**

✗ **False.** FedRAMP High is specific to **Claude for Government**. Standard Enterprise plans are not FedRAMP-covered. Confirm which product a client needs before quoting coverage.

*Refinement:* there is a second route the course omits — Claude models in **Amazon Bedrock in AWS GovCloud (US)** are approved for FedRAMP High and DoD IL4/IL5 workloads. So the honest full answer is "not on standard Enterprise; here are the two paths that do carry it."

**2. "A client's system prompt can reconfigure Anthropic's runtime safety classifiers to permit content that violates the usage policy."**

✗ **False.** Runtime safety classifiers are Anthropic-owned and cannot be reconfigured through system prompts or settings files. This is the floor no customer configuration can go below.

*Refinement:* answer it directly and **frame it as a feature**. A security team asking this usually wants to hear that the answer is no — they are testing whether the vendor's floor holds, not hoping to lower it.

**3. "SOC 2 Type 2 reports and other compliance artefacts are publicly available at `trust.anthropic.com`."**

⚠️ **The course marks this true. Treat it as true for the exam and imprecise in practice.**

The trust centre is the right destination and it is the authoritative source — that is the point being tested, and the alternative answers (quote from memory, promise a legal cycle) are both worse. But the artefacts are **requested through the portal rather than downloaded openly**, and some — including third-party NIST 800-171r3 attestation letters — are **under NDA**. Answer "true" on the exam; say *"the index is open, you request the reports through the portal, a few come under NDA"* in the room.

---

## Course 6 Wrap-Up

Course 6 covers the full arc from Day 0 policy to the compliance conversation. Six lessons, and the through-line is that **every claim you make to a security team should name its enforcement layer**.

**The three-sentence summary of the course:**

1. **Managed settings are the policy layer** — above everything including CLI flags, but a *client-side control*, so MDM enrolment and network-side enforcement are what make it real.
2. **Permissions, the sandbox and identity are three independent boundaries** — tool access, execution scope and who can log in — and each needs configuring separately because each fails open by default.
3. **Compliance has two chapters**: what Anthropic certifies, and what the client configures. Route the first to the trust centre; the second is the engagement.

**The pattern that recurs in every lesson, and the one most worth taking into a client room:**

> 🚨 **Claude Code's defaults favour availability over enforcement.** Managed settings fetch fail-open (`forceRemoteSettingsRefresh`), version pins fail open on an invalid value, the sandbox runs commands unsandboxed if it can't start (`failIfUnavailable`), and ZDR doesn't block non-eligible features the way HIPAA does. **Four separate fail-open defaults, each with an opt-in switch.** Naming the pattern once is more credible than discovering it four times, and it is the single most useful thing this course gives you for a security review.

**The three claims to soften with a CISO**, all flagged in the divergence register:

- Managed settings *"cannot be overridden"* → **cannot be *loosened***, and the OS protecting the file on an MDM-enrolled device is the actual guarantee.
- ZDR *"Anthropic stores nothing"* → it does not cover claude.ai Team/Enterprise chat, Console, Managed Agents or stateful API features, and flagged content is retained up to two years regardless.
- Trust centre artefacts *"publicly available"* → the index is public, the reports are request-gated and some are under NDA.

**The FinCo thread, resolved.** Their three non-negotiables map onto specific controls, and two of the three have answers the course doesn't give in full:

| Requirement | The answer |
|---|---|
| Data processing stays in approved AWS regions | A cloud-native path, most likely **Bedrock** — which changes the whole stack: server-managed settings become unavailable (6.1), the data processor becomes **AWS not Anthropic** (6.5), and HIPAA readiness doesn't apply |
| Every account traces back to Okta | **SSO + domain capture + SCIM** (6.4) for identity, and the pairing of **`forceLoginOrgUUID` (policy) with tenant restrictions (enforcement)** (6.1 + 6.4) — noting that on Bedrock the login pin doesn't apply and **AWS IAM** carries it |
| Written security review | The **two-bucket ownership model** (6.2, 6.6) as the questionnaire's structure, the **trust centre** for artefacts, and the **Compliance API** for the audit trail — with **inference hooks** as the real-time control if they want prevention rather than detection |

---

## Course 6 Progress

| Lesson | Status |
|---|---|
| 6.1 The policy file users cannot override | ✅ Filed |
| 6.2 Permission by design | ✅ Filed |
| 6.3 Sandboxed bash execution and filesystem scoping | ✅ Filed |
| 6.4 SSO, SCIM and IP allowlisting | ✅ Filed |
| 6.5 ZDR, custom retention and data usage policy | ✅ Filed |
| 6.6 SOC 2 Type II, HIPAA and client controls | ✅ Filed |

**Course 6 complete.** The next course in the track is **Administration and Measurement** — org-level settings, seat and access management, pulling usage data from the API, the reporting structure for adoption and ROI, audit logs, and the operational rhythm of a running deployment.
