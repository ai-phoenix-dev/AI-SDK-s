# Anthropic Developer and Architecture Package

*An exam-preparation knowledge base for the Anthropic developer and architecture certification track. Built from the Skilljar Anthropic course material and fact-checked against official Anthropic documentation. Each lesson captures the core knowledge, followed by exam-style questions, answers, and the tricks and distinctions the exam is likely to test.*

**Last updated:** 28 July 2026

---

## Table of Contents

- [How to Use This Document](#how-to-use-this-document)
- [The Courses](#the-courses)
- [Where the Course Material Diverges from Current Docs](#where-the-course-material-diverges-from-current-docs)
- [Cross-Course Exam Cheat Sheet](#cross-course-exam-cheat-sheet)

---

## How to Use This Document

This package is a hub. The notes themselves live in one document per course, each organised lesson by lesson. Every lesson has:

1. **Knowledge notes** — the substance of the lesson, rewritten as reference material.
2. **Exam focus** — the distinctions and "trick" points the assessment tends to probe.
3. **Check your understanding** — the course's activity questions with answers and *why* each answer is correct, because the exam tests the reasoning, not just the letter.

💡 **Revision tip:** cover the answer column and attempt every question cold before reading the explanations. The wrong options are usually plausible-sounding misconceptions — knowing *why* they're wrong is what carries you through reworded exam variants.

⚠️ **On the fact-check notes.** Where the course material contradicts current Anthropic documentation, the discrepancy is flagged inline in a warning block rather than silently corrected. The rule throughout: **answer the exam with the course's framing; use the documented behaviour for real client work.** Every such flag is indexed in [the divergence table below](#where-the-course-material-diverges-from-current-docs).

---

## The Courses

| Course | Contents | Status |
|---|---|---|
| **[Course 1: Product Foundations](./Developer%20Package%20-%20Course%201%20Product%20Foundations.md)** | What Claude Code is and the agentic loop · model selection and the effort lever · the seven deployment paths | ✅ Complete (3 lessons) |
| **[Course 2: Installation and Environments](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md)** | Pre-kickoff checklist and install · IDE integrations · terminal patterns and env vars · security boundaries and sandboxing · headless mode and CI/CD | ✅ Complete (5 lessons) |
| **[Course 3: Deployment Architecture](./Developer%20Package%20-%20Course%203%20Deployment%20Architecture.md)** | Choosing the deployment path and defending it · parity gaps and the gap memo · corporate proxy, TLS inspection and managed settings · the LLM gateway pattern and per-team chargeback · the security questionnaire, ZDR scope and residency | ✅ Complete (5 lessons) |
| **[Course 4: Configuration and Customisation](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md)** | The four configuration scopes and precedence · CLAUDE.md as persistent project memory · shared vs local settings and permission evaluation order · custom slash commands as team artefacts · output styles and the engagement phase | ✅ Complete (5 lessons) |
| **[Course 5: Extensibility](./Developer%20Package%20-%20Course%205%20Extensibility.md)** | MCP servers and the connection model · approved-server governance and the MCP allowlist · reaching systems the laptop can't · skills and the progressive-disclosure model · authoring skills that trigger · hooks as the enforcement layer · subagents and orchestration · packaging it all into a versioned plugin | ✅ Complete (8 lessons) |
| **Course 6: Security and Governance** | Authentication, access management, audit logging, data residency and the compliance posture to defend in client security reviews | ⏳ Not yet filed |

**Course artefacts built across the track:**

- **Installation Configuration Pack** — the leave-behind for a client's IT and DevOps leads. The *settings section* comes from Lesson 2.4 (sandbox scoping, network controls, authentication method); the *container spec section* from Lesson 2.5 (devcontainer definition, headless invocation pattern, CI integration path).
- **CLAUDE.md + Slash Command Catalogue** — a configured CLAUDE.md and a custom slash command, ready to deploy on an engagement. Lesson 4.2 contributes the *repo-level CLAUDE.md* (Build & Test, Architecture with `@` references, Code Style); Lesson 4.4 contributes the *command and its catalogue entry* — the catalogue being the thing you actually hand over at engagement close. **Completed across Course 4** as a five-part deliverable: scope decision map (4.1), CLAUDE.md (4.2), `settings.json` with permission rules (4.3), slash command (4.4) and output style (4.5).

---

## Where the Course Material Diverges from Current Docs

The consolidated register of every flagged discrepancy. Worth reading straight through before the exam — knowing which facts are course-specific is what stops a documentation-accurate answer from costing you a mark, and vice versa on a client call.

| Course topic | What the course says | What current docs say | How to handle it |
|---|---|---|---|
| Sonnet 4.6 effort ceiling (1.2) | Effort "goes up to high" | Sonnet 4.6 supports low/medium/high/**max**; `xhigh` arrived with Opus 4.7 and is Opus-only | Exam: course framing. Client work: the documented ladder. |
| Microsoft's cloud-native path (1.3) | "Microsoft Azure AI Foundry" | Now **Microsoft Foundry** | Both names are exam-acceptable. |
| Network endpoints (2.1) | Five endpoints | Also requires `mcp-proxy.anthropic.com`, `storage.googleapis.com`, `bridge.claudeusercontent.com`, `code.claude.com`, and Datadog telemetry hosts | Memorise the five. Send IT the full list. |
| Settings hierarchy (2.2) | Four levels: managed → CLI flags → project → user | Five: `.claude/settings.local.json` sits between CLI flags and shared project settings | **Resolved by the course itself in Lesson 4.1**, which teaches the full five-level order and matches the docs exactly. Memorise the five. |
| Shift+Tab modes (2.3) | Three modes | Cycles the standard modes **plus any custom modes** a deployment enables | Answer three; don't be surprised by more. |
| `CLAUDE_CODE_MAX_TURNS` (2.3) | An environment variable for turn limits | Not in the env-vars reference; turn limits are documented as the `--max-turns` flag | Verify before putting it in a client config. |
| Isolation matrix — web access (2.4) | Bash sandbox does not restrict web access | The Bash sandbox **does** restrict network for Bash subprocesses via proxy; in-process calls like `WebFetch` are permission-gated instead | Don't recite the course cell to a security team. |
| Isolation matrix — MCP/hooks (2.4) | Sandbox runtime does not restrict MCP servers or hooks | The sandbox runtime "constrains every tool, hook, and MCP server in the session, not only Bash" | Its real coverage is close to the container column. |
| Managed deny rules (2.4) | Cannot be overridden by local config | Permission arrays **merge across scopes** by default; locking requires `allowManagedReadPathsOnly` and/or `allowManagedDomainsOnly` | Set the locks before promising immutability. |
| ~~`permissions.defaultMode` (2.4)~~ ✅ **Resolved** | A settings key taking `default`/`acceptEdits`/`plan`/`auto` | **Confirmed on re-check (4.3)** — documented in both the settings and permission-mode references; full value set adds `dontAsk` and `bypassPermissions` | No longer a divergence. One catch: `defaultMode: "auto"` is honoured only from user or managed settings, never project or local. |
| Structured output (2.5) | Schema goes in the prompt; add retry and validation | A `--json-schema` flag exists for structured-output validation | Exam: schema-in-prompt. Pipelines: the flag. |
| Practice exercise (2.5) | `claude -p --stdin` | No `--stdin` flag in the CLI reference — piping into `claude -p` works without it | Drop `--stdin` if you hit an unknown-flag error. |
| Zero data retention (3.1) | An Enterprise-direct capability | Also on Console and Claude Platform on AWS for qualified accounts, and on Bedrock/Vertex/Foundry **subject to cloud provider agreements** | Exam: Enterprise direct. CISO call: on a cloud path retention follows the provider agreement — confirm eligibility with the account team. |
| Claude on the web (3.1) | Bundled only with Enterprise | Comes with **Teams as well as Enterprise** | True that Enterprise is the only one of the four *paths* that bundles it; false as a statement about plans. |
| **Microsoft Foundry routing (3.1, 3.5)** | Requests route to Anthropic-operated infrastructure, unlike Bedrock and Vertex — taught as "the single most valuable fact in the course" | **Depends on the hosting option.** "Hosted on Azure": prompts and completions stay in Azure, only usage metadata and safety-flagged content egress. "Hosted on Anthropic": requests do route to Anthropic infrastructure | The biggest correction in the package. Exam: the course's version. Real call: **ask which hosting option they're provisioning** before ruling Foundry out on residency. |
| WebSearch availability (3.1) | Unavailable on cloud-provider paths | Unavailable on **Amazon Bedrock specifically**; available on Foundry and Claude Platform on AWS, partial on Google's platform | Don't generalise the Bedrock gap to all cloud paths. |
| Bedrock/Vertex lead times (3.1) | Bedrock access immediate; Vertex Model Garden 24–48h | Not confirmable in Anthropic docs | Fine as planning heuristics, not as quotable SLAs. |
| Background task model (3.2) | On cloud paths they default to the **primary** model rather than a cheaper Haiku-class one | Inverted: background tasks normally use the **small/fast Haiku-class** model, and on cloud paths Claude Code falls back to the **default Sonnet** model | The cost point holds; the mechanism is a Haiku→Sonnet fallback. Describe it correctly in a client memo. |
| `CLAUDE_CODE_CERT_STORE` default (3.3) | `system` | **`bundled,system`** — both stores | Lesson 2.3's table is the correct one; 3.3's code comment drifts. |
| Proxy vars and settings files (3.3) | OS-level only — "cannot be set via Claude Code's settings files", so MDM is the only org-wide route | *"All environment variables shown on this page can also be configured in `settings.json`"* — including managed settings | MDM is still a fine delivery route; "impossible via settings" is wrong. |
| LiteLLM's status (3.4) | Anthropic's **reference implementation** for gateways | Not identified as such in the gateway docs, which describe a gateway protocol and Anthropic's own gateway | LiteLLM is a legitimate option; don't claim official blessing to a client. |
| LiteLLM advisory (3.4) | Versions 1.82.7/1.82.8 compromised with credential-stealing malware | **Verified true** via LiteLLM's own security notice, PyPI and several security vendors — *not* via Anthropic docs | Genuine guidance. Cite the external sources, not Anthropic, if a client asks. |
| Managed file paths (4.1, 4.2) | macOS and Linux only for `managed-settings.json`; macOS only for the managed `CLAUDE.md` | Both exist on **Windows** — `C:\Program Files\ClaudeCode\` for each, plus Group Policy at `HKLM\SOFTWARE\Policies\ClaudeCode`, the `%USERPROFILE%\.claude\` user path, and `managed-settings.d/` drop-ins that merge alphabetically | The Windows gap matters — Windows is natively supported (2.1). |
| Keybindings location (4.1) | "Editor keybindings" given as a user-scope `settings.json` example | `settings.json` has only `editorMode` (`normal`/`vim`); full keyboard customisation lives in a separate `~/.claude/keybindings.json` | Notification keys in the same list *are* real. Only keybindings are misplaced. |
| **Org-wide MCP deployment (5.1)** | Goes through `managed-settings.json` | A **standalone `managed-mcp.json`** in the system directories holds the org-wide server set; `managed-settings.json` carries only the *policy* keys (`allowedMcpServers`, `deniedMcpServers`, `allowManagedMcpServersOnly`) | Definitions in one file, control in the other. Get it wrong and IT deploys a file that does nothing. |
| `claude mcp add <name>` (5.1) | `claude mcp add linear` shown as a complete command | Every documented form takes a **URL** (`--transport http`/`sse`) or a **command after `--`** (stdio). A directory-connector shorthand may exist but isn't documented | Learn the explicit forms — they always work. |
| MCP transports (5.1) | Only stdio named | HTTP (**recommended** for remote), stdio, WebSocket — and **SSE is deprecated** | Don't let a client standardise on SSE. |
| **"MCP tunnel" / "remote MCP relay" (5.1, 5.2, 5.3)** | Three names across three lessons for a bridge to unreachable internal systems | **Neither term is a documented feature.** The course describes ordinary **remote-MCP-server deployment** (host it in-network, expose over HTTP, reach it via VPN). A real **MCP Tunnels** feature exists but is the *opposite* architecture — an outbound-only reverse tunnel needing **no** inbound access or VPN | Don't say "the relay" to a platform team; describe the architecture. **Don't confuse the two:** if the client won't open inbound access, the course's pattern doesn't help and MCP Tunnels is what to investigate. |
| **Plugin install commands (5.8)** | `/plugin install @org/plugin-name` · `/plugin browse` · `/plugin update @org/plugin-name` · `/plugin install ./dir/` | **All four wrong.** Correct: `/plugin install plugin-name@marketplace-name` (the `@` splits plugin from *marketplace*); no `/plugin browse` — use `/plugin` → Discover tab; `claude plugin update <plugin>`; local dev via **`claude --plugin-dir ./my-plugin`** | Learn the corrected forms — these are the commands you actually type. |
| **MCP version pinning (5.8)** | "Pin MCP server versions in the manifest so the CoE controls promotion" | **No such field exists** in `plugin.json` or `.mcp.json`. Real mechanism is two layers: pin the package in the server's `args` (`@playwright/mcp@1.2.3`), then bump `plugin.json`'s `version` | A CoE following the course would believe it had pinning and have none. |
| Plugin manifest fields (5.8) | `name`, `version`, `description` — "the three required fields" | **Only `name` is required.** But set `version` regardless: it pins the plugin so *"users only receive updates when you bump it"* | **The trap:** with an explicit `version`, pushing commits without bumping has no effect. |
| **Plugin SCIM/RBAC pitch (5.8)** | Create → publish → assign to SCIM groups, then developers get the config **automatically**; framed as RBAC | Real but on a **different surface** (claude.ai Organization settings, Team/Enterprise). And: *"SCIM group membership alone does not trigger automatic plugin provisioning. Admins must explicitly map installation preferences to groups."* Not "RBAC" in any documented sense | Correct the pitch. **The stronger, enforceable answer is managed settings:** `strictKnownMarketplaces`, `blockedMarketplaces`, `enabledPlugins`, `extraKnownMarketplaces`. |
| **Subagent network claim (5.7)** | Tell IT: *"subagents do not make outbound API calls to spin up — proxy restrictions typically apply to HTTP/S calls, not in-process spawning"* | **Only the spawning is in-process.** A running subagent makes the same outbound Claude API requests as any other turn, **subject to identical proxy, firewall and TLS-inspection rules.** No documented carve-out | **Don't say this to a network team** — one packet capture disproves it. Say: spawning is in-process, but subagent traffic is ordinary Claude Code API traffic and must be allowlisted the same way. Still ask what's blocked. |
| **Subagent MCP inheritance (5.7)** | Subagents do *not* see MCP connections from the main session "unless explicitly passed" | **Backwards.** *"Subagents inherit the built-in tools and MCP tools available in the main conversation."* The `mcpServers` field is for adding servers **not** in the main session | Don't describe a boundary that isn't there — a subagent reaches the client's Jira and internal APIs by default. |
| **Subagent directory (5.7)** | A bare `agents/` at the project root | **`.claude/agents/`** (project) or `~/.claude/agents/` (user). Five locations in priority order; a bare `agents/` is valid **only inside a plugin** — likely the source of the error | Follow the diagram literally and Claude never finds the subagent. |
| Subagent spec format (5.7) | Metadata shown with no `---` fences; two fields | Must be **YAML frontmatter**. 16 documented fields, incl. `permissionMode`, `skills`, `mcpServers`, `memory`, `background`, `isolation`. `name` is required but **need not match the filename** | The two-field emphasis is still right teaching; the format isn't. |
| Subagent retry (5.7) | "No automatic retry" | No automatic retry **of the task** — but request-layer retries happen first (*"retries for a server error ran out"*). The `{ status: 'error' }` shape is **illustrative, not a documented schema** | Precise version: no automatic retry of the task, not "no retry at all". |
| Orchestration patterns (5.7) | Two: subagents vs parallel terminal instances | **Four.** Also **background agents** (independent sessions, no terminal attached) and **agent teams** (teammates that message each other and self-coordinate) | If a client needs coordination *between* parallel workstreams, neither of the course's options fits. |
| **Hook exit code 2 (5.6)** | *"Only a `PreToolUse` hook exiting with code 2 prevents Claude from proceeding"* | **Exit 2 blocks on many events** — `PreToolUse`, `PermissionRequest`, `UserPromptSubmit`, **`Stop`**, **`SubagentStop`**, `TaskCreated`, `ConfigChange`, `PreCompact` and more. It does *not* block on `PostToolUse`, `SessionStart`, `Notification`, `FileChanged` | The principle: **an event can only block if something remains to be stopped.** The "PreToolUse blocks / PostToolUse reacts" teaching is right; the word "only" is false. |
| Hook config examples (5.6) | Two JSON blocks containing `#` comments | **JSON has no comments** — both blocks fail to parse as printed | The annotations are useful; keep them as prose, not in the file. |
| Hook event count (5.6) | "20+ lifecycle events" | **28 or more**, and all five "advanced governance" events the course names (`SessionStart`, `PermissionRequest`, `PermissionDenied`, `FileChanged`, `ConfigChange`) **are real** | Course *understates* the surface. Check before telling a client something isn't possible. |
| Hook `type` values (5.6) | Only `"type": "command"` shown | Five types: `command`, `http`, `mcp_tool`, `prompt`, `agent` | `http` and `prompt` enable patterns the course never mentions. |
| Hook exit code 1 (5.6) | "Failure, non-blocking — error surfaces in Claude's context, execution proceeds" | **Not explicitly documented** | Treat as course framing; exit 0 and 2 are the documented pair. |
| `when_to_use` field (5.5) | Not mentioned; all trigger phrasing goes in `description` | Docs split the job: `description` = *what it does and when*; **`when_to_use`** = *"trigger phrases or example requests"*. They share the 1,536-char budget | Put example requests in `when_to_use`, core purpose in `description`. |
| Skill-creator (5.5) | An ad-hoc prompt: *"Build a Skill for [task]. Here are 5 examples."* | An official **`skill-creator` plugin** exists — but for **evaluating and iterating** existing skills (should-trigger/should-not-trigger prompts, benchmark reports), not scaffolding | Use both: the prompt to draft, the plugin to verify the description fires correctly. |
| `SKILL.md` size (5.5) | No guidance given | **Under 500 lines**, moving detail to bundled files — a *different* budget from CLAUDE.md's 200 lines, because SKILL.md loads only when relevant | Two artefacts, two limits, two reasons. |
| Diagnosing a skill (5.5) | "Verify Claude loaded the Skill" — no method given | **`/skills`** menu and **`/context`** (which reports the Skills listing size as the model receives it). Over-triggering has a documented fix: `disable-model-invocation: true` | `/context` turns "it never loads" from a guess into a diagnosis. |
| Skill `name` frontmatter (5.4) | `name: API Documentation Standards` shown as the skill's identity | Valid, but `name` is only the **display label** — **the directory name determines the command** (`/api-documentation-standards`) | Name the *directory* deliberately: lowercase, hyphenated. |
| "Anthropic's marketplace" for skills (5.4) | Implies a skills marketplace to check before building | **No separate skills marketplace.** Skills are distributed via the **plugin** marketplace; Anthropic's are at `github.com/anthropics/skills` (Apache 2.0), installed with `/plugin marketplace add anthropics/skills` | Don't clone into `.claude/skills/` — that's for custom skills you author. |
| MCP config key names (5.3) | `.mcp.json` uses `"type"`; CLI uses `--transport` | ✅ Both correct — but **they are different words for the same idea** in the two contexts | Muscle memory from one produces a broken config in the other. |
| Internal endpoints and TLS (5.3) | Not mentioned | **No documented guidance** on custom CAs, self-signed certs or corporate PKI for MCP connections | Material gap: Course 3 established TLS inspection is standard in regulated environments. Raise it as a known unknown before the install clinic. |
| MCP boundary claim (5.3) | *"Carries only MCP protocol traffic… the security boundary is at the MCP server"* — the scripted answer to a security objection | Architecturally sound, **not published as a formal security property** | Same handling as the OAuth claim: give it as design rationale, not as a citation. |
| **Five-layer defence-in-depth model (5.2)** | An Anthropic security framework, with MCP allowlisting in Layer 2 | **Not a documented Anthropic framework.** The security docs organise the same ground as permission architecture, built-in protections and threat mitigations | Useful structure for a security conversation; **don't attribute it to Anthropic** in front of a team who may go looking for it. |
| **OAuth scope guarantee (5.2)** | Stated flatly: an OAuth-scoped server means Claude reaches only what the developer already can — *"if a developer can't read a private repo, neither can Claude"* | Architecturally sound and consistent with how OAuth works, but **not published as a scope-limiting guarantee** | Exam: True. CISO call: present it as *how the OAuth flow works*, not as a documented Anthropic commitment — there's no citation to give. |
| Egress vs MCP subprocess (5.2) | Egress allowlists block an unapproved server's calls — the layers work independently | **Undocumented** whether Claude Code's `sandbox.network.allowedDomains` constrains a stdio server's subprocess traffic | Credit the *client's* network egress controls, which certainly do apply; don't credit the sandbox setting. |
| Restricting user MCP installs (5.2) | The admin "sets the override policy to deny" in `managed-settings.json` | **No such key.** Three real mechanisms: deploy `managed-mcp.json` (exclusive control), `allowManagedMcpServersOnly: true` (user allowlists ignored), or `deniedMcpServers` | Name the actual mechanism when writing a client's config. |
| CLAUDE.md's injection point (4.5) | CLAUDE.md is "injected into the system prompt once, at session start" | **Output styles** modify the system prompt; **CLAUDE.md is added as a user message *after* it** | Practically the same (both load once); mechanically different — and it's why a style can override Claude's engineering persona and CLAUDE.md can't. |
| Output styles and subagents (4.5) | Not mentioned | Styles apply to the **main conversation only** — a subagent runs its own system prompt. **A fork is the exception**, inheriting the parent's full prompt | Surfaces as "why isn't the format applying?" on subagent-heavy workflows. |
| **Commands vs skills (4.4)** | Custom slash commands presented as their own feature | *"**Custom commands have been merged into skills.**"* `.claude/commands/deploy.md` and `.claude/skills/deploy/SKILL.md` both create `/deploy` and work the same way; command files keep working, but the docs have consolidated onto skills | Learn the lesson as taught — it's current. On new client work, a skill directory is the richer artefact. **This also explains why several command features are only documented on the skills page.** |
| Command namespacing (4.4) | `security/audit.md` → `/security:audit` | **Unconfirmable either way.** Commands docs show only the flat case; colon namespacing is documented for nested `.claude/skills/` dirs and uses a *working-directory-relative path* (`/apps/web:deploy`), not the parent folder | Answer `/security:audit`. Don't promise it to a client — type `/` and check the picker. |
| Command frontmatter (4.4) | `description` and `allowed-tools` only | Also `argument-hint`, `disable-model-invocation`, `model`, `effort`, `disallowed-tools`. **`description` is used by Claude to decide when to apply the command**, not just as a picker label | `disable-model-invocation: true` is the answer to "what stops Claude running `/deploy` itself?" |
| Command arguments (4.4) | `$ARGUMENTS` only | Positional `$ARGUMENTS[N]` / `$N` also documented — **zero-based**, so `$0` is the first argument | Course version is right, just incomplete. Mind the zero-based indexing. |
| **MCP servers in settings files (4.3)** | "Approved MCP server configurations" belong in `.claude/settings.json`; test a new server by adding it to `.claude/settings.local.json` | **Neither file takes server definitions.** They live in `~/.claude.json` (user), `.mcp.json` (project) and `managed-mcp.json` (managed). `settings.json` carries only *control* keys — `deniedMcpServers`, plus managed-only `allowManagedMcpServersOnly` and `allowAllClaudeAiMcps` | The course's *scope* answer is right (personal, project-scoped, uncommitted) — the file name is wrong. Exam: its answer. Client work: an uncommitted `.mcp.json`. |
| `model` scope (4.3) | "That's a user setting" — excluded from the shared project file | `model` is a normal settings key and **is settable at project scope** | The advice is defensible; the restriction is not a fact. Don't state it as one. |
| `@` imports in CLAUDE.md (4.2) | Presented as a frictionless way to reference docs instead of copying them | Behaviour confirmed (loaded at launch, recursive, **max four hops**) — but the **first external import in a project triggers an approval dialog**, and declining leaves imports disabled | Don't promise a client the pattern is transparent; it needs a one-time approval on each machine. |
| Enterprise `claudeMd` key (4.2) | Not mentioned — managed memory is a deployed file | Managed CLAUDE.md content can live **inside `managed-settings.json`** via the `claudeMd` key, honoured only at managed scope | One artefact to ship instead of two, where IT already deploys managed settings. |
| **Scope of a model preference (4.1)** | Scenario rewards "Local scope" while describing the path `~/.claude/` — the **user**-scope path — and marks user scope wrong, though the lesson body lists model preference as a *user*-scope example | Local is `.claude/settings.local.json` (in-repo, git-ignored); user is `~/.claude/settings.json` (all projects) | **Course-internal contradiction.** Exam: pick the option worded *"stays with the individual, never reaches the repo"*. Client work: all projects → user; this repo only → local. |

---

## Cross-Course Exam Cheat Sheet

The highest-yield facts across everything filed so far.

**Product foundations**

- Claude Code is the **same model** as chat, given tools and a loop — not a different or smaller model tier. The agentic loop is **Observe → Plan → Act → Verify**, with Verify feeding back into Observe.
- All four surfaces run the **same agent with the same capabilities**; they differ in access scope, not capability.
- **Model selection is an architecture decision; effort tuning is a performance lever** — try effort before escalating tier. Tiered beats uniform, and single-model answers are near-always distractors.
- **Claude for Enterprise is SaaS, so it offers no regional control** — a hard data-residency requirement forces a cloud-native path. This is the most-tested deployment fact.

**Installation and environments**

- Windows is **natively supported** — WSL is an option for Linux toolchains or sandboxing, not a requirement.
- **Network/firewall access is the first thing to raise with IT**, because firewall changes take days; everything else is faster to fix.
- The VS Code extension **includes the CLI** (one install); JetBrains needs **CLI + plugin** (two installs).
- **`ANTHROPIC_API_KEY` overrides subscription login when set** — the classic silent blocker. Auth precedence: `ANTHROPIC_AUTH_TOKEN` > `ANTHROPIC_API_KEY` > browser login.
- **`/clear` resets the conversation, not the files.** Slash commands run inside a session; `--continue`, `--resume` and `-p` are flags used when starting one.
- **Isolation has layers** — the built-in Bash sandbox is the narrowest and does not cover the built-in file tools. "It's sandboxed" is never a complete security answer; name the boundary.
- Security teams need **active configuration, not default behaviour**: "we enforce and test that it can't", never "it probably won't".
- **Headless mode is a flag (`-p`), not a product.** Structured output needs `-p` + `--output-format json` + the schema described in the prompt; `--bare` is the reproducibility flag for CI.

**Deployment architecture**

- **The path is a one-way door, chosen in pre-kickoff (Day -14 to Day 0)** — it sets billing, auth, usage data location, and which features exist at all. Reversing it re-runs procurement, security and finance.
- **An unburned commitment (EDP / CUD / MACC) is the strongest single pull** toward the matching cloud path, because that spend is already considered spent. Ask procurement, not just IT. Marketplace spend approves in days; a new vendor in months.
- **Vertex's Model Garden approval (24–48 hours) is the lead-time trap** — file it on Day 1, not the week of kickoff.
- **On cloud paths you own two things Anthropic would otherwise hand you:** model version pinning (via the `ANTHROPIC_DEFAULT_*_MODEL` settings) and building the usage dashboard.
- **Naming the trade-off is the graded behaviour.** In scenario questions the answer that states the gap explicitly beats the technically-true-but-incomplete one — "functionally nothing" is never right. Same principle in the gap memo: name the gap, place the moment, and **lead with the mitigation**.
- **A corporate proxy gets traffic out of the building; an LLM gateway governs model traffic.** They stack. SOCKS is unsupported; NTLM/Kerberos must be handled by a gateway.
- **`api.anthropic.com` is required on every path**, including Bedrock, because of the WebFetch domain safety check (`skipWebFetchPreflight: true` opts out). **`NODE_TLS_REJECT_UNAUTHORIZED=0` is never the right answer** — trust the corporate root CA via `NODE_EXTRA_CA_CERTS`.
- **Managed settings sit above everything**, including command-line arguments, and can't be overridden by developers — `forceLoginOrgUUID` enforces SSO, `requiredMinimumVersion` pins a version floor.
- **A gateway does what a proxy can't:** central auth, per-team attribution, budget enforcement *at the request boundary*, model routing, and audit logging. Recommend it before the first surprising invoice. The go/no-go acceptance criterion is that it forwards `anthropic-beta` and `anthropic-version` untouched.
- **The training answer is a qualified no** — "not under commercial terms, unless you explicitly opt in" (the Development Partner Program, first-party API only).
- **Retention has two halves.** Server-side: 30 days for commercial plans. Local: transcripts in **plaintext** at `~/.claude/projects/` for 30 days, tunable with `cleanupPeriodDays`. Volunteering the local half is what earns trust with an endpoint team.
- **ZDR is per-org, Enterprise-only, after eligibility review** — and it *disables* Claude Code on the web, remote sessions and `/feedback`. Flagged sessions still retain up to 2 years. "ZDR plus web access" is the trap.
- **Certifications are self-serve at `trust.anthropic.com`** — never promise a legal request cycle for documents available today.

**Configuration and customisation**

- **Five scopes, in precedence order: managed → CLI flags → local → project → user.** Managed **outranks command-line flags** — a developer cannot flag their way past policy. This is the single most likely trap in the course.
- **Permissions merge across scopes instead of overriding**, and within the merged set **deny beats allow absolutely.** A developer can grant themselves more locally; they can never remove a deny rule set above them.
- **Scope is an ownership question, not a technical one** — who controls it, who should it affect, can they override it. The scenario answers all follow from that.
- **"Survives a reinstall" / "cannot be overridden" = managed. "Travels with the repo" = project. "Stays on the machine" = local/user.** These three phrases decide almost every scope question.
- **`model` and `outputStyle` are read once at session start**; everything else reloads live. Use `/model` mid-session.
- **`/status` shows the loaded setting sources and `claude doctor` names the offending file and field** — the diagnosis path for "my settings aren't applying".
- **Memory concatenates; settings override.** Every CLAUDE.md in the hierarchy is read, root-down. Nothing replaces anything beneath it.
- **CLAUDE.md is context, not enforcement.** "Must", "guaranteed", "regardless of what Claude decides" all point to **hooks** (lifecycle events) or **managed settings** (before Claude runs) — never to memory. Choosing the wrong layer is how a client believes a policy is enforced when it is only suggested.
- **Ancestor CLAUDE.md files load at launch; subdirectory files load on demand** when Claude reads a file there. That asymmetry is what keeps a monorepo's context lean.
- **Managed policy memory can't be excluded** — `claudeMdExcludes` reaches user, project and local only. Same shape as managed settings.
- **Shorter is more effective: under 200 lines, specific and verifiable.** Bloat degrades adherence, so pruning is maintenance. `/init` is non-destructive — it suggests improvements rather than overwriting.
- **Permissions evaluate deny → ask → allow → default ask**, first match wins. **Deny is absolute and unbeatable**; the default is *ask*, so an incomplete allow list costs friction, never safety. `ask` is a real third array, not just a stage.
- **"Everyone who clones gets it" = `settings.json`. "Without affecting anyone else" = `settings.local.json`. "Every machine, every repo" = managed.** User settings are the distractor for a team baseline — they need manual distribution and miss new joiners.
- **MCP servers are defined in `.mcp.json` / `~/.claude.json`, never in `settings.json`** — which carries only control keys like `deniedMcpServers`.
- **`$schema`, `companyAnnouncements` and `permissions.ask` are all real keys.** Put the `$schema` line in every client settings file: one line, free validation.
- **A command is a Markdown file in `.claude/commands/`** — no registration, no restart, filename becomes the name. **Commands have been merged into skills**: both forms create the same `/command` and work the same way.
- **Specific beats brief in every command question.** `$ARGUMENTS` + `allowed-tools` + output format + audience beats a short "flexible" prompt — brevity just moves the work to invocation time.
- **`.claude/commands/` = team artefact. `~/.claude/commands/` = personal library.** But note the collision precedence **inverts** the settings order: for commands, personal beats project.
- **`description` decides whether Claude reaches for the command**, so vague descriptions cost more than picker clarity. `disable-model-invocation: true` keeps a human in the loop for `/deploy`-style side effects.
- **CLAUDE.md is what Claude knows; output styles are how it communicates.** Format and tone → style. Project facts → memory. Durable team-wide formatting → a custom style in the repo, never CLAUDE.md.
- **Four built-in styles: Default, Explanatory, Proactive, Learning.** Explanatory adds **"Insights"**; Learning adds **`TODO(human)`** markers. **Proactive is a style, not a permission mode** — it still prompts, so it's the wrong lever for reducing prompts (that's `defaultMode`).
- **Match the style to the engagement phase:** Explanatory during adoption, Default for the delivery push. Most teams end up back on Default.
- **`keep-coding-instructions` defaults to `false`, which wipes the engineering persona.** A presentation-only custom style must set it to `true` explicitly — the single most costly omission in Course 4.
- **Output style is read once at session start** and `/output-style` was removed in v2.1.91 — `/config` (which writes to `settings.local.json`) or the setting directly.

**Extensibility**

- **MCP has three primitives: tools, resources, prompts.** Resources come in via `@` mentions; prompts appear as `/mcp__server__prompt`. It is not a tools-only story.
- **Scope determines the file: `.mcp.json` (project), `~/.claude.json` (local *and* user, keyed differently), `managed-mcp.json` (org-wide).** The org file is *not* `managed-settings.json` — that holds only the allow/deny policy keys.
- **stdio servers inherit the laptop's own network path**, VPN included. That's the answer to any "no external network calls" constraint — the transport type is the architectural decision.
- **OAuth-scoped servers give Claude the user's own permissions**; static keys, service accounts and `headersHelper` credentials may reach further. "What can Claude see?" always resolves on the auth method.
- **`/mcp` is both the inventory command and the OAuth login path.** MCP tool output is capped near **25,000 tokens** by default (`MAX_MCP_OUTPUT_TOKENS`), and tools are deferred until needed, so server count costs context rather than a hard limit.
- **The MCP default is unrestricted** — *"anyone running Claude Code can connect any MCP server they choose."* Every governance question starts there.
- **`allowManagedMcpServersOnly: true` is what makes an allowlist enforceable** — without it, user allowlists merge and a developer can broaden your list. **`managed-mcp.json` is stronger still: exclusive control**, no other servers usable at all.
- **Deployment (`managed-mcp.json`) and filtering (`allowedMcpServers`) are separate planes** — configure both. Allowlist entries are **objects** (`serverUrl` / `serverCommand`), not strings, and support `*` wildcards.
- **MCP governance is a Day 0 prerequisite** alongside SSO/SCIM and spend reporting. The two independent levers are *what can be installed* and *where it can call*.
- **Three different problems, three different answers: reachability** (host the server in-network, reach it over VPN), **approval** (the allowlist), **distribution** (`managed-mcp.json`). Most MCP scenario questions are really asking which one you're looking at.
- **`.mcp.json` uses `"type"`, the CLI uses `--transport`** — same idea, different word, and mixing them breaks the config. **SSE is deprecated; use HTTP.**
- **The security answer for an internal endpoint is "it carries only MCP protocol traffic — the boundary is at the MCP server."** Explain before conceding; log review answers a different question.
- **Two claims to soften with a CISO:** the OAuth scope guarantee and the MCP-boundary property are both sound architecture but **neither is documented as a commitment**. Give the reasoning, not a citation.
- **Progressive disclosure: description → body → bundled files.** Only descriptions load unconditionally, so a 10–20 skill library costs nothing per task. **The description is the trigger** — the highest-leverage line in any skill, capped at **1,536 characters** with `when_to_use`, so lead with the use case.
- **Three skill patterns, and reading the symptom is the graded skill:** drifting copies = *access* (Pattern 2), same task different answers = *consistency* (Pattern 1), consistently wrong output = *capability* (Pattern 3). Pattern 2 is the recurring distractor.
- **Skills bundle and execute scripts** — `${CLAUDE_SKILL_DIR}` in both body and `allowed-tools` runs them without extra prompts.
- **Check `github.com/anthropics/skills` before building one** — Apache 2.0, installed via `/plugin marketplace add anthropics/skills`.
- **Didn't load → fix the description. Loaded but wrong output → fix an instruction.** The cleanest diagnostic in Course 5, and `/context` tells you which one you're facing.
- **Descriptions are judged against the other skills installed**, not in isolation — a good description still fails if it can't be told apart from a sibling skill.
- **Consistent wrong behaviour is fixed by an explicit rule, not more examples.** Examples teach *format*; rules set *constraints*. Claude won't reliably infer a prohibition from example patterns.
- **`SKILL.md` under 500 lines** (vs CLAUDE.md's 200) — the larger budget is because skills load only when relevant.
- **`PreToolUse` blocks, `PostToolUse` reacts** — the most examinable hook distinction. **Exit 0 continues, exit 2 blocks**, but only on events where something remains to be stopped (never `PostToolUse`).
- **Pick the event whose firing frequency matches what you care about:** per-tool-call (`PostToolUse`), per-subagent (`SubagentStop`), per-session (`Stop`). That heuristic answers most hook questions.
- **Hook input is JSON on stdin, parsed with `jq`** — `$TOOL_INPUT` and `$EDITED_FILE` don't exist. Real env vars: `${CLAUDE_PROJECT_DIR}`, `${CLAUDE_PLUGIN_ROOT}`, `${CLAUDE_PLUGIN_DATA}`.
- **Hooks inherit the session's permissions** — arbitrary shell running automatically, so authorship is a security question. The CoE owns and versions them.
- **Subagents return results to a parent; parallel instances ship independently.** Two more patterns sit between them: **background agents** (independent sessions) and **agent teams** (teammates that message each other).
- **Subagent isolation is contextual, not network- or process-level.** They inherit the parent's **MCP servers and credentials by default**, and their API traffic obeys the same proxy rules. `isolation: worktree` isolates the filesystem only. **Never promise a client a boundary that isn't there.**
- **No automatic retry of a failed subagent task** — the main agent's instructions decide retry, skip or escalate, and unhandled failures stall the pipeline. **Atomic task design** means one failure doesn't invalidate unrelated work.
- **Limits worth knowing: 20 concurrent, 200 per session, 3 levels of nesting** — and subagents can spawn their own. Transcripts persist per-subagent and can be resumed, which is the real answer to "can we audit what it did?"
- **A plugin bundles Skills, hooks, MCP configs, subagents and commands into one versioned unit.** Only `plugin.json` goes in `.claude-plugin/`; every component directory sits at the plugin root. Install is **`plugin-name@marketplace-name`**.
- **The fitness test is *proven and approved*, not *built*** — two-plus users, security-approved MCP, team-wide value. "Experimental" never substitutes for security review.
- **Team plugin and CoE plugin: separate owners, separate cadences.** Coupling them means every team tweak needs a full CoE release.
- **Managed settings enforce plugin policy** — `strictKnownMarketplaces`, `blockedMarketplaces`, `enabledPlugins`, `extraKnownMarketplaces`. Managed-scope plugins are read-only to developers. **This is the enforceable governance answer**, unlike group-based install preferences.

> ⚠️ **Course 5 caveat.** Its concepts and scenario answers hold, but the specifics drift more than any other course — and several drifting details are ones you'd say aloud to a client's security or network team. Before any client conversation, re-read the 5.7 and 5.8 rows above.

---
