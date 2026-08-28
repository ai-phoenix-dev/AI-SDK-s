# Developer Package — Course 2: Installation and Environments

*Course 2 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 28 July 2026

---

## Table of Contents

- [Lesson 2.1: The Install Is One Command — Getting There Is the Work](#lesson-21-the-install-is-one-command--getting-there-is-the-work)
  - [The Pre-Kickoff Principle](#the-pre-kickoff-principle)
  - [Platform Support](#platform-support)
  - [The Install Commands](#the-install-commands)
  - [Authentication: The First Decision Point](#authentication-the-first-decision-point)
  - [The Four Common Blockers](#the-four-common-blockers)
  - [Verifying the Install](#verifying-the-install)
  - [Exam Focus: Installation Distinctions](#exam-focus-installation-distinctions)
  - [Scenario Questions: Pre-Kickoff Call and Install Errors](#scenario-questions-pre-kickoff-call-and-install-errors)
- [Lesson 2.2: The Extension Shows, the Terminal Runs — IDE Integrations](#lesson-22-the-extension-shows-the-terminal-runs--ide-integrations)
  - [The Two Integration Paths](#the-two-integration-paths)
  - [The Three Day-1 Capabilities](#the-three-day-1-capabilities)
  - [Configuration: /config and the Settings Hierarchy](#configuration-config-and-the-settings-hierarchy)
  - [Exam Focus: IDE Integration Distinctions](#exam-focus-ide-integration-distinctions)
  - [Scenario Question: The Cursor Developer](#scenario-question-the-cursor-developer)
- [Lesson 2.3: The Habits That Make Claude Code Stick — Terminal Patterns and Shell Setup](#lesson-23-the-habits-that-make-claude-code-stick--terminal-patterns-and-shell-setup)
  - [Authentication Before First Use](#authentication-before-first-use)
  - [The Environment Variable Reference](#the-environment-variable-reference)
  - [The Four Shortcut Categories and When to Teach Them](#the-four-shortcut-categories-and-when-to-teach-them)
  - [Bash Mode: Teach It First](#bash-mode-teach-it-first)
  - [Shell Piping: The Bridge to CI](#shell-piping-the-bridge-to-ci)
  - [Exam Focus: Terminal Pattern Distinctions](#exam-focus-terminal-pattern-distinctions)
  - [Check Your Understanding: Env Var Scenario and True/False](#check-your-understanding-env-var-scenario-and-truefalse)
- [Lesson 2.4: Isolation Has Layers — Security Boundaries and Sandboxing](#lesson-24-isolation-has-layers--security-boundaries-and-sandboxing)
  - [The Isolation Coverage Matrix](#the-isolation-coverage-matrix)
  - [The Four Sandbox Properties](#the-four-sandbox-properties)
  - [Sandbox Configuration in settings.json](#sandbox-configuration-in-settingsjson)
  - [Dev Containers: The Outer Boundary](#dev-containers-the-outer-boundary)
  - [Exam Focus: Security Boundary Distinctions](#exam-focus-security-boundary-distinctions)
  - [Scenario Question: The Security Questionnaire](#scenario-question-the-security-questionnaire)
  - [Course Artifact: The Installation Configuration Pack](#course-artifact-the-installation-configuration-pack)
- [Lesson 2.5: In the Pipeline, No Developer in the Loop — Headless Mode and CI/CD](#lesson-25-in-the-pipeline-no-developer-in-the-loop--headless-mode-and-cicd)
  - [Headless Mode Is a Flag, Not a Product](#headless-mode-is-a-flag-not-a-product)
  - [The Five Flags That Shape Every Headless Workflow](#the-five-flags-that-shape-every-headless-workflow)
  - [Three Patterns to Show a Client Team](#three-patterns-to-show-a-client-team)
  - [GitHub Actions: Two Steps and a Trigger](#github-actions-two-steps-and-a-trigger)
  - [Headless Authentication Is a Secrets Management Question](#headless-authentication-is-a-secrets-management-question)
  - [Exam Focus: Headless Mode Distinctions](#exam-focus-headless-mode-distinctions)
  - [Scenario Question: Designing the Right Pipeline Command](#scenario-question-designing-the-right-pipeline-command)
  - [Practice: Install and Run Across Three Environments](#practice-install-and-run-across-three-environments)
  - [Course Artifact: Container Spec Section](#course-artifact-container-spec-section)
- [Course Wrap-Up: Installation and Environments](#course-wrap-up-installation-and-environments)

---

## Lesson 2.1: The Install Is One Command — Getting There Is the Work

*Lesson 1 of 5 · Installation and Environments*

Before any developer on a client engagement runs Claude Code, the environment must be confirmed. This lesson covers the pre-kickoff checklist to send to IT, the clean install walk-through, and how to diagnose the errors that show up most often.

### The Pre-Kickoff Principle

Setup failures during a client kickoff are almost always avoidable. The 30-Day Activation Plan is explicit: **confirm blockers before kickoff, not at it** — one short call or checklist exchange with the client's IT team in the week prior.

Three things determine whether install day goes cleanly, and all three are answerable in advance without a developer present:

1. **Is the target OS supported?**
2. **Can the client's network reach Anthropic's endpoints?**
3. **How will Claude Code be authenticated for the developer cohort?**

> **Engagement principle:** if install day is the first time you're checking the environment, you're already behind.

### Platform Support

macOS, Linux, and Windows are all natively supported. Windows has two paths — know both before kickoff so you can advise the client's IT team on which fits their environment.

| Platform | Support | Notes |
|---|---|---|
| macOS | Native | Same install on Apple Silicon (M1+) and Intel. No setup beyond the curl command. Corporate proxy / custom CA: point `NODE_EXTRA_CA_CERTS` at the CA certificate file. |
| Linux | Native | Ubuntu 20.04+, Debian 10+, Alpine 3.19+ all supported. Proxy and certificate handling via standard environment variables: `HTTPS_PROXY` (or `HTTP_PROXY`) and `NODE_EXTRA_CA_CERTS`. |
| Windows (native) | Native — **no WSL or Linux layer required** | Runs from PowerShell or CMD. The simpler path for most teams: no IT provisioning beyond network access. Git for Windows is optional but recommended — without it, Claude Code uses PowerShell as its shell instead of Git Bash. Confirm that trade-off fits the team's workflow. |
| Windows (WSL) | Via WSL 2 (recommended) | The right choice when the team needs Linux toolchains or sandboxing unavailable on native Windows. Claude Code is installed *inside* the WSL environment and then behaves identically to the Linux install. Requires IT enablement on managed machines. |

### The Install Commands

The install is one command; what happens after it runs is the part to prepare for.

```bash
# macOS and Linux
curl -fsSL https://claude.ai/install.sh | bash
```

```powershell
# Windows — PowerShell (recommended)
irm https://claude.ai/install.ps1 | iex
```

```bat
:: Windows — CMD
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

### Authentication: The First Decision Point

After the install completes, Claude Code prompts for authentication. There are two paths, and the choice shapes the entire cohort setup and whether IT needs to be involved.

| Path | How it works | Standard for | IT involvement |
|---|---|---|---|
| **Browser-based login** | Developer presses Enter at the prompt; a browser opens; they sign in with their Anthropic account (Team or Enterprise subscription); a session token returns to the terminal. | Interactive developers on a Team or Enterprise plan. | None for key management — authentication stays at the individual level. |
| **API key entry** | Developer enters an API key directly at the prompt. | Headless use, CI pipelines, automated workflows — any scenario without a browser login. | Required: the key is created in the Anthropic Console, distributed securely (environment variable, secrets vault, or secure file), and rotated periodically. |

Mixed cohorts can use both. For enterprise deployments where multiple developers share a key, confirm the approach with IT before kickoff — it shapes the provisioning workflow.

💡 **From the current docs:** for CI and headless use there is also `claude setup-token`, which generates a long-lived OAuth token from a subscription account — worth knowing as a third option in real deployments, though the course frames authentication as the two paths above.

### The Four Common Blockers

Each of these can silently fail or produce misleading errors. Confirm them with the client's IT team before the developer cohort attempts setup.

| # | Blocker | What to confirm |
|---|---|---|
| 1 | **Network access** | Claude Code must reach Anthropic's endpoints: `api.anthropic.com` (Claude API), `claude.ai` and `platform.claude.com` (authentication), `downloads.claude.ai` (installer and auto-updater), `raw.githubusercontent.com` (changelog). Raise this with IT *first* — firewall rules take days to change. |
| 2 | **Proxy and certificate handling** | Claude Code respects standard proxy environment variables. Most enterprise setups (Zscaler, CrowdStrike) work without extra configuration if the root certificate is in the OS trust store. Custom CA and mTLS configurations are available if needed (full proxy setup is covered in Course 3, Lesson 3.3). |
| 3 | **Authentication architecture** | Decide browser login vs API key (or both) before install day, with IT's approval — it shapes the whole cohort setup. |
| 4 | **Windows: native vs WSL on managed machines** | Native Windows needs no IT involvement. WSL on managed IT images may not be enabled by default and may require an IT ticket. Establish the Windows path early. |

⚠️ **Fact-check — the endpoint list is a subset.** The current network configuration docs list additional required endpoints beyond the five the course names, including `mcp-proxy.anthropic.com`, `storage.googleapis.com`, `bridge.claudeusercontent.com`, `code.claude.com`, and Datadog telemetry endpoints. For the exam, the course's five are the ones to memorise; for a real IT checklist, send the full list from the current docs rather than the course's.

### Verifying the Install

> A successful install that hasn't been verified isn't a successful install. It's an assumption.

Run these in order after installation and authentication:

| Step | Command | What it tells you |
|---|---|---|
| 1. Version check | `claude --version` | Claude Code is installed and on PATH. If it returns "command not found", the PATH wasn't updated — close and reopen the terminal or source the shell profile. |
| 2. Configuration validation | `claude doctor` | Validates the configuration and lists any invalid settings with their source file and field name — the fastest way to catch a misconfigured policy or proxy before it becomes a support call. Run it on a representative machine before rolling out to the full team. |
| 3. In-session status | `/status` | Once Claude Code is running, confirms that proxy and gateway configuration is being applied — useful when setting up an LLM gateway or corporate proxy for the first time. |

### Exam Focus: Installation Distinctions

- **"Claude Code requires WSL on Windows" is false** — native Windows support (PowerShell/CMD) is the likely trap. WSL is an *option* for Linux toolchains or sandboxing, not a requirement.
- **Blockers are ranked by lead time.** Network/firewall access comes first in any IT conversation because firewall changes take days; everything else is faster to fix.
- **Authentication method is an architecture decision**, not an afterthought: browser login = interactive Team/Enterprise developers; API key = headless/CI/automation. Know which requires IT coordination (API keys — creation, secure distribution, rotation).
- **The verification sequence** is version check → `claude doctor` → `/status`, and `claude doctor` is the pre-deployment tool that names the offending settings file and field.
- **Git for Windows is optional** — its absence changes the shell (PowerShell instead of Git Bash), not whether Claude Code works.
- The pre-kickoff conversation is **with IT, not developers** — all three environment questions are answerable without a developer present.

### Scenario Questions: Pre-Kickoff Call and Install Errors

**Scenario 1 — the 30-minute IT call.** You have 30 minutes with the client's platform lead and IT contact. What do you ask about first?

| Option | Verdict | Why |
|---|---|---|
| **Network access: which endpoints does Claude Code need to reach?** | ✓ **Correct** | This is the blocker that gates everything — if the firewall blocks the installer, nothing else matters — and it's the hardest to fix on a tight timeline. Firewall rules take days. |
| How many developers, on what timeline? | ✗ | Useful rollout context, but it surfaces no blockers — it fits any deployment path without telling you whether the install will actually work. |
| Do you use WSL on developer machines? | ✗ | Only matters if the team chooses the WSL path, which you can't know until you understand their platform mix and network posture. |

**Scenario 2 — install error triage.** A developer ran the install on their Mac and got: `curl: (7) Failed to connect to claude.ai port 443: Connection refused`.

| Diagnosis | Verdict | Why |
|---|---|---|
| **Network is blocking outbound HTTPS to the installer URL** | ✓ **Correct** | The corporate network or firewall is preventing curl from reaching `claude.ai` — the blocker that should have been confirmed with IT before kickoff. Escalate to the IT contact with the blocked hostname. |
| The developer's internet is down | ✗ | Unlikely on a corporate network when others are unaffected — a quick ping rules it out. |
| The install server is temporarily down | ✗ | Possible but rare. If a second developer on the same network hits it too, the network is the issue; if it's isolated to one machine, a retry confirms. |

**Scenario 3 — post-install error.** A developer installed and authenticated successfully, then `claude --version` returns `command not found: claude`.

| Diagnosis | Verdict | Why |
|---|---|---|
| **The terminal's PATH wasn't updated after install** | ✓ **Correct** | The install script adds `claude` to PATH, but the shell doesn't reload until the terminal is restarted. Close and open a new terminal (or source the shell profile). |
| Authentication failed silently | ✗ | If authentication had failed, the install flow would have errored. Reaching the terminal without an install error means they're authenticated — the issue is almost always PATH. |
| They didn't run the install from their home directory | ✗ | The install script doesn't depend on the working directory — a plausible-sounding guess that sends the debugging in the wrong direction. |

💡 **Triage trick the exam rewards:** "does it affect one machine or the whole network?" separates network blockers from local ones, and "did they restart the terminal?" is the first question for any `command not found` after a clean install.

---

## Lesson 2.2: The Extension Shows, the Terminal Runs — IDE Integrations

*Lesson 2 of 5 · Installation and Environments*

Claude Code is not an IDE plugin in the traditional sense: the engine runs in the integrated terminal, and the IDE integration layers a native experience on top. VS Code developers get a dedicated panel via the extension; JetBrains developers pair a plugin with the CLI. Two entry points, same engine — **match the entry point to the developer's IDE**.

### The Two Integration Paths

| IDE family | What to install | Detail |
|---|---|---|
| **VS Code** | The extension only | `anthropic.claude-code`, from the VS Code Marketplace (Cmd/Ctrl+Shift+X, search "Claude Code") or directly via `vscode:extension/anthropic.claude-code`. The extension **includes the CLI** and adds a dedicated Claude Code panel. |
| **Cursor** | The same extension | Available at `cursor:extension/anthropic.claude-code` — identical functionality to the VS Code version. |
| **Other VS Code forks** | The same extension | Forks can install it from the Open VSX registry or the Extensions view. The same extension works across all VS Code-compatible editors. |
| **JetBrains** (IntelliJ, PyCharm, and the rest of the family) | **Two separate installs** | First the Claude Code CLI (the installer from Lesson 2.1), then the Claude Code plugin from the JetBrains Marketplace. The plugin enables the IDE integration (diff viewing, selection context, file references, diagnostics); the CLI provides the engine. Both are required — and the plugin needs a full IDE restart after installation. |

Sessions start by running `claude` from the integrated terminal. For a mixed cohort that means two setup paths: VS Code/Cursor developers install the extension; JetBrains developers install both the CLI and the plugin.

⚠️ **JetBrains flags for IT:** the integrated terminal must be enabled (some enterprise configurations restrict it by default), and the plugin requires a full IDE restart after installation. Raise both before the kickoff session.

### The Three Day-1 Capabilities

These are the moments that shift a developer's perception from "CLI tool" to "integrated into my workflow" — demonstrate all three on Day 1.

| # | Capability | What it does |
|---|---|---|
| 1 | **Diff viewing** | Code changes appear in the IDE's native diff viewer, not as terminal output — developers see exactly what changed, side by side, in the interface they already use for code review. Configurable via `/config`. |
| 2 | **Selection context** | The current selection and open tab are automatically shared with Claude Code. Highlight a function, type a prompt, and Claude Code already knows what you're talking about — no file path, no pasting. |
| 3 | **File reference shortcuts** | The `@app.ts#5-10` pattern pulls specific files and line ranges into the conversation. Insert the reference with **Option+K** (Mac) / **Alt+K** (Windows/Linux) in the VS Code extension, or **Cmd+Option+K** (Mac) / **Alt+Ctrl+K** (Windows/Linux) in JetBrains. Faster than copy-pasting, and precise rather than approximate. |

### Configuration: /config and the Settings Hierarchy

Running `/config` inside a session opens an interactive, tabbed settings menu (not a set of CLI flags). Demonstrate it early — it gives client developers a sense of agency over the tool and pre-empts the most common question ("why is it showing diffs in a separate tab?").

Settings exist at multiple levels. For enterprise deployments, confirm **which level owns a setting and whether users can override it**:

1. Enterprise managed settings (if deployed by the organisation)
2. Command-line flags
3. Project `.claude/settings.json`
4. User `~/.claude/settings.json`

⚠️ **Fact-check — the hierarchy has one more layer.** Current docs place `.claude/settings.local.json` (personal, per-project, not checked in) between command-line flags and the shared project settings, giving: managed → CLI flags → local project → shared project → user. The course's four-level list is the exam answer; know the five-level version for real deployments.

The settings most relevant to IDE integration are typically user-level:

| Setting | What it does |
|---|---|
| `autoConnectIde` | Automatically connects to an IDE when Claude Code is launched from an external terminal. |
| `autoInstallIdeExtension` | Installs the IDE extension automatically on first connect. |
| `externalEditorContext` | Surfaces Claude's last response in a read-only editor panel. |
| `editorMode` | Key-binding mode for the input prompt: `normal` or `vim`. |

💡 The `/config` menu updates with each Claude Code release — for the full current list of settings and defaults, point developers at the Claude Code documentation rather than memorising the menu.

### Exam Focus: IDE Integration Distinctions

- **The core asymmetry is the most-tested fact:** the VS Code extension *includes the CLI* (one install); the JetBrains plugin *does not include the engine* (two installs — CLI + plugin). "JetBrains developers only need the plugin" is the trap.
- **Claude Code is not an IDE plugin** — the engine runs in the integrated terminal in every IDE; the extension/plugin adds the native experience (diff viewer, selection context, shortcuts) on top.
- **Forks are first-class:** Cursor uses the identical extension (`cursor:extension/anthropic.claude-code`); other VS Code forks install from Open VSX. "Cursor isn't supported" is a distractor.
- **The three Day-1 capabilities** — diff viewing, selection context, file reference shortcuts — and which keystroke inserts a file reference in which IDE.
- **JetBrains has two IT flags:** integrated terminal may be restricted on enterprise configurations, and the plugin needs a full IDE restart.
- **Settings have an ownership hierarchy** — in enterprise scenarios, the question behind the question is "can the user override this?", which depends on the level that sets it.

### Scenario Question: The Cursor Developer

**Scenario:** At the kickoff session, a developer says: "I use Cursor, not VS Code. Most of the team is on VS Code but I switched last year. Will Claude Code work for me, or do I need to go back to VS Code?"

| Option | Verdict | Why |
|---|---|---|
| A · Cursor isn't supported; switch back to VS Code | ✗ | Wrong on the facts, and routing one developer to a different configuration creates friction and signals uncertainty. |
| **B · Cursor is supported — same setup as VS Code** | ✓ **Correct** | The extension is available at `cursor:extension/anthropic.claude-code` with identical functionality, including the same panel experience. No editor change, no second-class setup. |
| C · It might work, but check with IT first | ✗ | Hedging when the answer is a documented yes. When the answer is "yes, it works", say so directly — the engagement-skills point the course is making. |

💡 **Engagement note the course embeds here:** the *correct* answer also serves team dynamics — a confident "yes, same setup" keeps the cohort on one configuration story instead of fragmenting it.

---

## Lesson 2.3: The Habits That Make Claude Code Stick — Terminal Patterns and Shell Setup

*Lesson 3 of 5 · Installation and Environments*

The patterns that make Claude Code stick on an engagement are the ones that fit into existing developer habits. This lesson covers which terminal patterns to demonstrate on Day 1, which to teach in week two, and how to feed real data into Claude Code via the shell — the bridge to the CI pipelines in Lesson 2.5.

### Authentication Before First Use

The authentication method depends on the deployment architecture — confirm it before the first developer session, not during it:

- **Browser-based subscription login** — interactive developers on a Team or Enterprise plan.
- **API keys** — standard for CI, headless, and automated workflows. The key goes in the developer's shell profile (`~/.zshrc` or `~/.bashrc` on most client machines), or in a secrets store for headless/CI environments (Lesson 2.5).
- **Cloud-provider routing** (Bedrock, Vertex AI) — the third path, for clients who deploy through AWS or GCP.

⚠️ **The silent blocker:** when `ANTHROPIC_API_KEY` is set, it **overrides subscription login**. A developer who "can't log in with their Team account" may simply have a stale key exported in their shell profile. And when enabling multiple developers at once, confirm key distribution with IT in advance — walking into an enablement session without knowing whether keys are provisioned costs time that doesn't come back.

### The Environment Variable Reference

Many environment variables govern authentication, network routing, governance, and runtime behaviour. Don't teach them all on Day 1 — know where to look when a deployment silently blocks authentication or network traffic. The scenario-relevant ones:

| Variable | Category | What it does |
|---|---|---|
| `ANTHROPIC_API_KEY` | Auth | API key for authentication. Optional for interactive use with subscription login; required for headless/CI. Overrides subscription login when set. |
| `ANTHROPIC_AUTH_TOKEN` | Auth | Custom bearer token for the `Authorization` header — gateways, managed auth, externally provisioned credentials. Takes precedence over `ANTHROPIC_API_KEY`. |
| `ANTHROPIC_BASE_URL` | Deployment | Redirects Claude API traffic to an LLM gateway or corporate proxy (its Anthropic-format endpoint). |
| `CLAUDE_CODE_USE_BEDROCK` | Deployment | Set to `1` to route model traffic through Amazon Bedrock instead of the Claude API. |
| `CLAUDE_CODE_USE_VERTEX` | Deployment | Set to `1` to route through Google Vertex AI. Requires `ANTHROPIC_VERTEX_PROJECT_ID` and `CLOUD_ML_REGION`. |
| `ANTHROPIC_BEDROCK_BASE_URL` | Deployment | Overrides the Bedrock endpoint — typically to route Bedrock traffic through an LLM gateway. |
| `HTTPS_PROXY` / `HTTP_PROXY` | Network | Corporate proxy URL (`HTTPS_PROXY` first; `HTTP_PROXY` as fallback). Credentials can be embedded in the URL. |
| `NO_PROXY` | Network | Comma- or space-separated hosts that bypass the proxy; `*` bypasses it for all requests. |
| `NODE_EXTRA_CA_CERTS` | Network | Path to a custom CA certificate file — required when the network uses a CA not in the OS trust store (e.g. a TLS-inspection cert). |
| `CLAUDE_CODE_CERT_STORE` | Network | Which CA store Claude Code trusts: `bundled,system` (default), `bundled`, or `system`. |
| `CLAUDE_CODE_CLIENT_CERT` | Network | Client certificate for mTLS; pair with `CLAUDE_CODE_CLIENT_KEY`. |
| `DISABLE_TELEMETRY` | Governance | Disables telemetry reporting — for environments where outbound telemetry is restricted by policy. |
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` | Governance | Suppresses non-essential outbound traffic (telemetry, changelog fetches) — air-gapped or restricted-egress environments. |
| `DISABLE_AUTOUPDATER` | Governance | Prevents auto-updates — for clients who manage versions centrally or pin versions for stability. |
| `CLAUDE_CODE_MAX_TURNS` | Behaviour | Maximum agentic turns before Claude Code stops and asks for confirmation — cost control during a pilot, alongside permission settings. |

The full reference lives at `code.claude.com/docs/en/env-vars`.

⚠️ **Fact-check:** the current env-vars reference doesn't document `CLAUDE_CODE_MAX_TURNS` — turn limits appear in the docs as the `--max-turns` CLI flag (print/SDK mode). Keep the course's framing for the exam, but in a real deployment reach for `--max-turns` and verify the env var against the reference before relying on it. Everything else in this table is confirmed current.

### The Four Shortcut Categories and When to Teach Them

Not all shortcuts are equal — some change the interaction model, some are housekeeping. Sequence the enablement accordingly:

| Category | Keys / commands | What they do | When to teach |
|---|---|---|---|
| **Bash mode** | `!` prefix | Runs a shell command directly; the output is visible to Claude Code in the next prompt. | **First, Day 1** — it changes how developers think about the tool. |
| **Context management** | `/clear`, `/compact`, `/context` | `/clear` resets the conversation (not the files); `/compact` condenses context without losing the thread; `/context` visualises context-window usage. | **Week two**, after developers have hit a context limit and asked why the model seems to be forgetting things. |
| **Navigation** | `Esc`, `Esc Esc`, `Shift+Tab` | `Esc` cancels the current action mid-run. `Esc Esc` with an empty input opens a rewind menu (Fork conversation / Rewind code / Fork + Rewind); with text in the input it clears the draft instead. `Shift+Tab` cycles execution modes: **default**, **auto-accept edits**, **plan** (present proposed changes and wait for approval). | Plan mode is the one that matters for enterprise clients with strict code-review requirements. |
| **File context and session** | `@`, `--continue`, `/model` | `@` adds a file or folder to context by path. `--continue` (or `-c`) resumes the most recent conversation; `--resume <session-id>` a specific one — these are **CLI flags used when starting Claude Code, not slash commands**. `/model` switches the model mid-session without restarting. | When relevant — not Day 1 with everything else. |

💡 **Docs note:** `Shift+Tab` cycles default → accept-edits → plan *plus any custom modes the deployment enables* — the course's three is the exam answer, but don't be surprised by extra entries on a configured enterprise install.

### Bash Mode: Teach It First

Without bash mode, asking Claude Code to run a test or build means Claude decides what to run, the developer waits for output, then pastes it back. With bash mode, developers type the command they already know, it runs immediately, and the output is already in Claude's context — no intermediary step. That efficiency changes the engagement from "let's try this AI tool" to "this fits how I work."

```bash
# Run a command directly — output goes to Claude's context
! npm test

# Now ask Claude about the output — it already saw it
Fix the failing tests in the output above
```

### Shell Piping: The Bridge to CI

Shell piping works with Claude Code the same way it works with any Unix command: anything the shell can produce, Claude Code can consume — log files, git diffs, PR output, error messages. Combined with the `-p` flag for non-interactive use, these become the pipeline patterns in Lesson 2.5.

```bash
# Pass a log file to Claude for analysis
cat error.log | claude

# Pipe a PR diff for a security review
gh pr diff "$1" | claude -p --append-system-prompt "Review for security vulnerabilities"

# Pass git log output for a summary
git log --oneline -20 | claude -p "Summarise these commits for a release note"
```

### Exam Focus: Terminal Pattern Distinctions

- **`ANTHROPIC_API_KEY` overrides subscription login when set** — the classic silent-blocker diagnosis, and `ANTHROPIC_AUTH_TOKEN` outranks the API key in turn (auth precedence: token > key > login).
- **Know the env vars by category** (auth / deployment / network / governance / behaviour) — scenario questions describe a client environment and ask *which* variables need configuring before first use.
- **`/clear` resets the conversation, not the files** — "does /clear undo file changes?" is the trap; changes to files persist.
- **Slash commands vs CLI flags:** `/clear`, `/compact`, `/context`, `/model` run *inside* a session; `--continue`/`-c`, `--resume`, `-p` are flags *when starting* one. Mixing these up is a likely distractor.
- **Teaching sequence is itself examinable:** bash mode Day 1 (changes the mental model), context management week two (after the pain is felt), everything else when relevant.
- **Plan mode** is the Shift+Tab mode to name for enterprise clients with strict code-review requirements.

### Check Your Understanding: Env Var Scenario and True/False

**Scenario — select all that apply:** a client's network routes external traffic through a corporate HTTPS proxy, uses TLS inspection, and has a policy requiring pinned software versions. Which environment variables need configuring before the first developer authenticates?

| Variable | Needed? | Why |
|---|---|---|
| `ANTHROPIC_API_KEY` (or auth setup) | ✓ | Authentication is pre-session setup in any deployment. |
| `HTTPS_PROXY` | ✓ | The corporate proxy must be configured or nothing reaches Anthropic's endpoints. |
| `NODE_EXTRA_CA_CERTS` | ✓ | TLS inspection means a CA not in the OS trust store — traffic fails certificate validation without it. |
| `DISABLE_AUTOUPDATER` | ✓ | Pinned-version policy means the client controls updates centrally. |
| `CLAUDE_CODE_USE_BEDROCK` | ✗ | Deployment-path-specific — only relevant if this client routes through AWS. |
| `CLAUDE_CODE_MAX_TURNS` | ✗ | A cost control for once developers are active, not pre-session setup. |

**The reasoning pattern:** map each stated fact in the scenario (proxy → `HTTPS_PROXY`, TLS inspection → `NODE_EXTRA_CA_CERTS`, pinned versions → `DISABLE_AUTOUPDATER`) and rule out anything the scenario doesn't mention.

**True or false:**

| Statement | Answer | Why |
|---|---|---|
| Prefixing a command with `!` runs it in the shell and makes the output available to Claude Code in the next prompt. | **True** | That's exactly what bash mode does — command and output land in Claude's context. |
| Running `/clear` undoes any file changes Claude Code made during the session. | **False** | `/clear` resets the *conversation*. File changes persist — undoing them is what the Esc Esc rewind menu's "Rewind code" is for. |
| Shift+Tab cycles execution modes, including plan mode, where Claude Code describes what it will do before making changes. | **True** | Default → auto-accept edits → plan. |
| Shell piping works with Claude Code the same way as any Unix command — you can pipe output from `cat`, `git`, or any other tool directly into `claude`. | **True** | Claude Code behaves as a standard Unix citizen on stdin; this is the foundation of the CI patterns. |

---

## Lesson 2.4: Isolation Has Layers — Security Boundaries and Sandboxing

*Lesson 4 of 5 · Installation and Environments*

When a client's IT security team asks what Claude Code can access, the answer depends on which isolation boundary is in place. **"It's sandboxed" is not a complete security answer** — the correct answer is "it depends on which isolation layer we configure."

### The Isolation Coverage Matrix

Each isolation option covers different access surfaces. The built-in Bash sandbox restricts Bash subprocesses and child processes; it does **not** restrict Claude Code's built-in file tools, MCP servers, or hooks. Those surfaces require additional isolation: a sandbox runtime, a dev container, or a VM.

| Access surface | Built-in Bash sandbox | Sandbox runtime | Container / VM |
|---|---|---|---|
| Bash commands | ✓ Restricted | ✓ Restricted | ✓ Restricted |
| File tools (Read/Write) | ✗ Full access | ✓ Restricted | ✓ Restricted |
| MCP servers | ✗ Full access | ✗ Full access | ✓ Restricted |
| Hooks | ✗ Full access | ✗ Full access | ✓ Restricted |
| Web access | ✗ Full access | ✓ Restricted | ✓ Restricted |

⚠️ **Fact-check — two cells in this matrix are wrong in the current docs.** The table above is the course's version (memorise it for the exam), but for a real security questionnaire:

- **The Bash sandbox *does* restrict network access** — for Bash subprocesses, via a proxy. What it doesn't constrain is in-process network calls such as `WebFetch`, which are permission-gated instead. So "web access: full access" overstates the gap.
- **The sandbox runtime restricts MCP servers and hooks too.** The docs are explicit that running Claude Code through the sandbox runtime "constrains every tool, hook, and MCP server in the session, not only Bash" — so its column is closer to the container column than the course's matrix suggests.

The course's core principle survives both corrections intact: **specify which isolation boundary is in use, not just "sandbox."** Just don't recite the two wrong cells to a security team.

### The Four Sandbox Properties

Each is both a talking point in a security questionnaire and a configuration decision before deployment:

| # | Property | What it means |
|---|---|---|
| 1 | **Directory scoping** | Claude Code can be restricted to specific directories and cannot read or write outside that scope — not the developer's home directory, other codebases, or system files, unless explicitly permitted. |
| 2 | **Network allowlisting** | Outbound requests can be constrained to a defined allowlist of hosts; anything outside it is blocked. Particularly relevant in regulated industries where data-exfiltration controls are part of the security posture. |
| 3 | **Approval-free operation within bounds** | Operations inside the sandbox proceed without interrupting the developer. This preserves the productivity benefit — no approving every file read — while the scope of autonomous action stays explicitly bounded. |
| 4 | **Out-of-sandbox notification** | An operation that crosses the boundary is *surfaced*, not silently failed or silently escalated. The developer sees the attempt and decides whether to widen the sandbox or change approach. **This is the transparency property — it's what makes the boundary meaningful rather than opaque.** |

### Sandbox Configuration in settings.json

Sandbox controls are declarative, set at user level (`~/.claude/settings.json`) or deployed via managed settings. Three field groups do the work: `sandbox` (process isolation and filesystem bounds), `permissions` (tool-level allow/deny rules), and the nested `network` block (outbound domain allowlisting).

```json
{
  "sandbox": {
    "enabled": true,
    "filesystem": {
      "denyRead": ["/"],
      "allowRead": ["/project", "~/.claude"],
      "allowWrite": ["/project"]
    },
    "network": {
      "allowedDomains": [
        "api.anthropic.com",
        "*.client-internal.com"
      ]
    }
  },
  "permissions": {
    "allow": [
      "Bash(npm run test *)",
      "Bash(npm run lint)",
      "Read(/project/**)"
    ],
    "deny": [
      "Bash(curl *)",
      "Read(./.env)",
      "Read(~/.ssh/**)"
    ],
    "defaultMode": "acceptEdits"
  }
}
```

| Field | Why it matters in the security conversation |
|---|---|
| `sandbox.filesystem.denyRead` / `allowRead` | Sets the directory boundary — deny the root, then re-allow the project directory. This is what lets you say "it *can't* read SSH keys" rather than "it probably won't". |
| `sandbox.network.allowedDomains` | Outbound domain allowlist, wildcards supported (`*.client-internal.com`). Enforces egress policy rather than relying on firewall rules alone. |
| `permissions.deny` | Tool-level deny rules blocking bash patterns (`Bash(curl *)`) or file access (`Read(~/.ssh/**)`). |
| `permissions.defaultMode` | Permission mode on launch. The course lists `default`, `acceptEdits`, `plan`, `auto` — with `acceptEdits` recommended for teams who want edits auto-approved while still confirming bash commands. Docs add `dontAsk` and `bypassPermissions`. |

⚠️ **Two fact-check flags on this configuration:**

1. **"Managed deny rules cannot be overridden by local config" is not true by default.** Current docs say permission arrays **merge across scopes**, so local settings can widen policy. To actually lock it down, admins must set `allowManagedReadPathsOnly: true` (locks `allowRead` entries) and/or `allowManagedDomainsOnly: true` (locks the network allowlist). If you promise a security team that managed rules are immutable, set those flags — otherwise the promise isn't true.
2. **~~`permissions.defaultMode` couldn't be confirmed~~ — now confirmed.** ✅ Re-verified while filing [Lesson 4.3](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#what-deliberately-isnt-in-the-shared-file): it *is* a documented settings key, appearing in both the settings and permission-mode references, and takes `default`, `acceptEdits`, `plan`, `auto`, `dontAsk` and `bypassPermissions`. Safe to put in a client's config pack. **One documented catch:** `defaultMode: "auto"` is honoured only from *user or managed* settings — it is ignored when set at project or local scope, so a repository can't grant itself auto mode by being cloned.

### Dev Containers: The Outer Boundary

A dev container is the natural complement to sandbox configuration for clients who want reproducible, isolated developer environments. The container bounds the file system, network, and process scope *before* Claude Code's own sandbox controls apply — so both the tool and the environment are constrained, which is a strong answer to an isolation question. Anthropic provides an official dev container feature that handles the install automatically:

```json
{
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/anthropics/devcontainer-features/claude-code:1.0": {}
  }
}
```

⚠️ **The version-pinning trap:** the feature version pins **the install script, not the Claude Code release**. Claude Code auto-updates inside containers by default — for a client with a pinned-version policy, you must also set `DISABLE_AUTOUPDATER`. Full documentation: `code.claude.com/docs/en/devcontainer`.

### Exam Focus: Security Boundary Distinctions

- **The single most-tested idea:** isolation has layers, and the Bash sandbox is the *narrowest* one. "Claude Code is sandboxed, so it can't read SSH keys" is false — the built-in Bash sandbox doesn't cover the built-in file tools. File-tool access needs an explicit `permissions.deny` rule or a broader layer.
- **MCP servers and hooks are the surfaces that escape the built-in sandbox** — per the course matrix, only a container/VM restricts them. (Docs put the sandbox runtime there too.)
- **Know the three field groups** — `sandbox`, `permissions`, `network` — and the deny-root-then-allow-project pattern for filesystem scoping.
- **A dev container is an *outer* boundary**, applied before Claude Code's own controls — not a replacement for them.
- **Container version pinning requires `DISABLE_AUTOUPDATER`** — the feature tag alone doesn't pin the release.
- **The framing point the course keeps making:** security teams need *active configuration*, not default behaviour. "By default it doesn't" is the wrong register; "we configure, enforce and verify that it can't" is the right one.

### Scenario Question: The Security Questionnaire

**Scenario:** the client's IT security lead asks: "Could a developer accidentally configure Claude Code to read files outside their project directory — say their SSH keys or credentials in their home folder?"

| Option | Verdict | Why |
|---|---|---|
| A · No — Claude Code only reads files in the active tab | ✗ | Factually wrong. Claude Code's file tools are not limited to what's open in the IDE. |
| **B · With explicit deny rules configured, no — and we verify that before deployment** | ✓ **Correct** | Deny rules for sensitive paths are set in the permissions config, the Bash sandbox restricts shell commands, and the configuration is tested before rollout. |
| C · Yes, unless the developer runs it with restricted permissions | ✗ | Misplaces the control at the OS level and puts the burden on the individual developer rather than on deployed configuration. |

**Why B's *framing* is the real lesson.** B is only directionally correct as written — "by default, no" implies **passive safety**, which is not a safe answer for a security questionnaire. The answer a security lead needs is:

> "We configure explicit deny rules for sensitive paths like `~/.ssh/**`, enable the Bash sandbox to restrict shell commands, and verify these rules before deployment. Access is governed by active configuration, not default behaviour."

That's the shift from *"it probably won't"* to *"we enforce and test that it can't."* And note the layer distinction the course closes on: the built-in Bash sandbox covers bash commands, but **file-tool access to SSH keys requires an explicit `permissions.deny` rule or a broader isolation layer** (container/VM). Confirm which layer is in use before claiming the boundary.

### Course Artifact: The Installation Configuration Pack

This lesson contributes the **settings section** of the Installation Configuration Pack:

1. **Document the sandbox configuration** — filesystem scope, permitted network domains, denied tools. One config block per deployment environment; dev, staging and production may differ.
2. **Record the authentication method** — OAuth, API key, or SSO via SAML/SCIM — plus any proxy configuration. IT will ask for this before approving the rollout.
3. **Note which isolation layer applies** — Bash sandbox, sandbox runtime, or container/VM. The choice shapes both the config syntax and the security questionnaire answers.

---

## Lesson 2.5: In the Pipeline, No Developer in the Loop — Headless Mode and CI/CD

*Lesson 5 of 5 · Installation and Environments*

Once a client team has Claude Code running interactively, the next question is always "can we automate this?" The answer is a flag.

### Headless Mode Is a Flag, Not a Product

**Headless mode is not a separate product or a different tool.** Adding `-p` makes Claude Code run non-interactively: it takes the prompt from the command-line argument, executes, and exits. No waiting for input, no interactive session. That's what makes Claude Code composable with shell scripts, CI pipelines, pre-commit hooks, and any automated workflow — the same binary, the same authentication, the same model, just invoked without a human in the loop.

💡 **Worth emphasising to a client team** who assumes a CI integration means a new deployment to manage: there is nothing new to deploy.

### The Five Flags That Shape Every Headless Workflow

| Flag | What it controls | When to reach for it |
|---|---|---|
| `-p` | **Non-interactive mode.** Takes the prompt as a string argument: `claude -p "Your prompt here"`. | Any time Claude Code runs in a script or automated workflow. Required for pipeline use. |
| `--allowedTools` | **Tool restriction** for this execution — comma-separated: `--allowedTools "Bash,Read,Edit"`. | When the pipeline should be limited: a code review that reads files but doesn't execute shell commands. |
| `--append-system-prompt` | **Pipeline instructions** — a system-level instruction for this execution ("this is a security review", "always output JSON", "focus only on changed files"). | How you specialise the same tool for different pipeline stages. |
| `--output-format json` | **Structured output** rather than prose. Specify the expected schema in the prompt itself. | When output feeds another system — a dashboard, a ticket, a database. |
| `--bare` | **Reproducible CI mode.** Disables local hooks, skills, plugins, MCP servers, auto memory, and CLAUDE.md loading for this execution. | When you need identical behaviour across environments regardless of individual developers' machines: `claude -p --bare 'Your prompt here'`. |

💡 **Docs additions worth knowing:** `--output-format` accepts `text`, `json`, or `stream-json`; `--allowedTools` and `--allowed-tools` are both accepted; and `-p` has the long form `--print`.

⚠️ **Fact-check — a `--json-schema` flag exists.** The course teaches schema-in-the-prompt as the only option, and adds that production pipelines need retry and validation logic because the shape isn't guaranteed. Current docs document a `--json-schema` flag for structured-output validation, which is the stronger tool for a real pipeline. Answer the exam with schema-in-the-prompt; build client pipelines with the flag.

### Three Patterns to Show a Client Team

These are functional, not illustrative — show them running rather than described.

```bash
# Pattern 1: Automated code review on a PR
# Pipes a PR diff in with a security-review system prompt; JSON output suits
# posting back to the PR or feeding a dashboard.
gh pr diff "$1" | claude -p \
  --append-system-prompt "Review for security vulnerabilities" \
  --output-format json

# Pattern 2: Test-and-fix loop
# Tool access limited to what the job needs, no extraneous permissions.
claude -p "Run test suite, fix any failures" \
  --allowedTools "Bash,Read,Edit"

# Pattern 3: Structured extraction
# Schema defined in the prompt so downstream tooling can parse it directly.
claude -p 'List all API endpoints in this codebase. Output a JSON array where each item has "path" (string) and "method" (string).' \
  --output-format json
```

### GitHub Actions: Two Steps and a Trigger

The client's team almost certainly already uses GitHub Actions — this is an addition to their existing workflow, not a replacement.

Run `/install-github-app` from an active Claude Code session to install the GitHub app to the client's organisation. Developers then trigger Claude Code on any issue or PR by tagging **`@claude`** in a comment; it reads the context and responds, with no manual pipeline configuration for the basic case.

**For custom pipeline workflows** — which run without waiting for a developer to tag `@claude` — the workflow YAML has four building blocks:

| # | Block | Detail |
|---|---|---|
| 1 | **Trigger** | On every pull request, on a schedule, or on a custom event. |
| 2 | **Environment** | `ANTHROPIC_API_KEY` injected from GitHub Secrets. |
| 3 | **Claude command** | The task flags: `-p`, `--output-format json`, `--allowedTools`. |
| 4 | **Output handling** | Post results as a PR comment, save to a file, or pipe to another action. |

> The distinction to hold onto: the basic `@claude` trigger reads PR context and responds **in prose**; a custom workflow defines **the exact task, the structure of the response, and where the response goes**.

### Headless Authentication Is a Secrets Management Question

Headless Claude Code authenticates via `ANTHROPIC_API_KEY` — no browser, no interactive login. In GitHub Actions that means adding the key as a repository or organisation secret and referencing it as `${{ secrets.ANTHROPIC_API_KEY }}`. The same pattern applies in GitLab CI (CI/CD variables), Jenkins (credentials store), and elsewhere.

💡 **The engagement point:** the client's DevOps team will recognise this immediately — it's exactly how they handle any other API key in their pipelines. Frame it as a secrets management question, not a Claude Code question. (For unattended runs, `claude setup-token` OAuth credentials are an alternative to a raw API key, though the Actions docs still show the API-key pattern.)

### Exam Focus: Headless Mode Distinctions

- **`-p` is the on/off switch** — headless is a flag on the same binary, not a separate product or deployment. Any answer implying a new component to install is wrong.
- **Each flag does one job.** Structured output needs **two** flags plus prompt design: `-p` for non-interactive execution, `--output-format json` for the format, and the schema described in the prompt. `--output-format json` alone leaves the shape undefined — the consuming dashboard won't know what to parse.
- **`--bare` is the reproducibility flag** — it strips hooks, skills, plugins, MCP servers, auto memory and CLAUDE.md so behaviour doesn't vary with whatever a given developer has configured. If a question mentions "consistent across environments" or "reproducible CI", this is the answer.
- **`--allowedTools` is least-privilege** for pipelines — the review job that reads but doesn't execute.
- **`/install-github-app` and `@claude`** — the two things to remember about the basic GitHub integration; basic trigger returns prose, custom workflow returns what you define.
- **CI auth is `ANTHROPIC_API_KEY` from the platform's secret store** — a familiar pattern, not a special mechanism.

### Scenario Question: Designing the Right Pipeline Command

**Scenario:** the engineering lead says: "We want Claude Code to review every PR automatically and output a structured JSON report our internal security dashboard can consume. What's the right combination of flags?"

| Option | Verdict | Why |
|---|---|---|
| A · `-p` only | ✗ | `-p` handles non-interactive execution but says nothing about output format — you'd get prose. |
| B · `--json-schema` only | ✗ | Doesn't address non-interactive execution at all; a schema alone won't run the job in a pipeline. |
| **C · `-p` + `--output-format json` + schema in the prompt** | ✓ **Correct** | Two flags each doing a distinct job, plus prompt design: `-p` runs it without waiting for input, `--output-format json` makes the output JSON rather than prose, and the expected fields, types and nesting are specified in the prompt. |
| D · `-p` + `--allowedTools` | ✗ | Tool restriction is good practice but doesn't produce structured output. |

**The caveat the course attaches to the correct answer:** schema guidance in the prompt *shapes* output but doesn't guarantee it — for production pipelines, build in validation and retry logic rather than assuming the shape always matches.

⚠️ **Note on option B:** `--json-schema` is a real, documented flag, so B is a weaker distractor in reality than the course implies. It's still wrong here because it omits `-p`, and C remains the exam answer — but in a real pipeline, pairing `--json-schema` with `-p` is the more robust build than describing the schema in prose.

### Practice: Install and Run Across Three Environments

The course closes with a hands-on exercise that ties all five lessons together.

| Environment | What to do | What it proves |
|---|---|---|
| **1 · CLI (local)** | Install per Lesson 2.1 and verify with `claude --version`. | The baseline install is clean. |
| **2 · IDE integration** | Install the VS Code or JetBrains integration per Lesson 2.2, open a small file, ask a question about it, confirm the response appears inline. | The interactive tool works — this one isn't about headless commands. |
| **3 · Dev container** | Create a `devcontainer.json` or Docker config including Claude Code, start the container, verify `claude --version` inside it. | The isolation concepts from Lesson 2.4 in practice: the container *is* the sandbox. |

Then run a headless script end-to-end from the CLI, and again from inside the container:

```bash
echo "What does this function do?" | claude -p --output-format text
```

You're verifying three things: the prompt reaches Claude Code, it runs without waiting for input, and output appears. **Success is when both contexts produce output.**

⚠️ **Correction to the course's exercise:** it writes this command with a `--stdin` flag, which isn't in the current CLI reference — piping into `claude -p` works without it, as shown above. If you run the course's version verbatim and hit an unknown-flag error, drop `--stdin`.

**Success criteria:** `claude --version` returns a version string in all three environments; the IDE extension loads without errors and answers a simple query; the headless `-p` command produces output in both CLI and container contexts.

**What the exercise teaches:** why dev containers are a client advantage (reproducible, isolated, version-locked), what "headless" actually means in practice, and where the gaps in your environment are — usually **authentication in containers or shell context**.

### Course Artifact: Container Spec Section

This lesson contributes the **container spec section** of the Installation Configuration Pack:

1. **Record the devcontainer feature reference and any version-pinning flags.** If the engagement requires a controlled update cycle, document the override that disables automatic updates (`DISABLE_AUTOUPDATER` — see Lesson 2.4).
2. **Document the headless invocation pattern** — the non-interactive flag, output format, and the pipe-in source the team will use (`git log`, test output, build artefacts).
3. **Note the CI integration path** — the GitHub Actions trigger, workflow file location, and the `@claude` command pattern developers will use from a pull request.

Hand the settings section (Lesson 2.4) and the container spec section to the client's IT and DevOps leads — together they cover every requirement that must be resolved before a rollout can begin.

---

## Course Wrap-Up: Installation and Environments

You can now confirm pre-install requirements with a client's IT team (2.1), set up Claude Code across VS Code and JetBrains (2.2), teach the terminal patterns that drive adoption (2.3), frame the sandbox controls in a security conversation (2.4), and design a headless pipeline for a client's CI workflow (2.5). The **Installation Configuration Pack** is the leave-behind for the DevOps team.

💡 **Practice drill from the course:** install Claude Code in all three environments and run a headless script end-to-end, capturing the output. That single exercise confirms the setup is clean, the flags are right, and you can walk a client developer through the same process without hesitation.

**Up next:** *Deployment Architecture* — how Claude Code fits into a client's broader architecture: deployment paths, network topology, and the design decisions that separate a working pilot from an enterprise-grade rollout. Notes from that course will be filed as a Course 3 document alongside this one. The environment foundation built here is what Course 3 builds on.

---
