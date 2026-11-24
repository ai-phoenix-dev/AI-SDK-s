# Developer Package — Course 4: Configuration and Customisation

*Course 4 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 30 July 2026

---

## Table of Contents

- [Lesson 4.1: One Config Doesn't Fit All — The Four Scopes](#lesson-41-one-config-doesnt-fit-all--the-four-scopes)
  - [Why Four Scopes?](#why-four-scopes)
  - [The Four Scopes](#the-four-scopes)
  - [Reading the Paths: What the Tilde Means](#reading-the-paths-what-the-tilde-means)
  - [Precedence: Managed Wins, User Is the Last Resort](#precedence-managed-wins-user-is-the-last-resort)
  - [The Permission Merge Exception](#the-permission-merge-exception)
  - [Choosing Your Scope](#choosing-your-scope)
  - [Two Settings the Course Places Loosely](#two-settings-the-course-places-loosely)
  - [The Inspection Tools the Course Omits](#the-inspection-tools-the-course-omits)
  - [Exam Focus: Scope Distinctions](#exam-focus-scope-distinctions)
  - [Scenario Simulation: The Meridian Rollout](#scenario-simulation-the-meridian-rollout)
- [Lesson 4.2: CLAUDE.md Is the Project's Persistent Memory](#lesson-42-claudemd-is-the-projects-persistent-memory)
  - [The Memory Hierarchy](#the-memory-hierarchy)
  - [Subdirectory Files Load On Demand](#subdirectory-files-load-on-demand)
  - [What to Include — and What to Delete](#what-to-include--and-what-to-delete)
  - [Writing Instructions That Actually Work](#writing-instructions-that-actually-work)
  - [Large Repo Patterns](#large-repo-patterns)
  - [Context, Not Enforcement](#context-not-enforcement)
  - [Exam Focus: CLAUDE.md Distinctions](#exam-focus-claudemd-distinctions)
  - [Check Your Understanding: Four True/False Statements](#check-your-understanding-four-truefalse-statements)
  - [Scenario Simulation: The Whitmore Engagement](#scenario-simulation-the-whitmore-engagement)
  - [Course Artefact: The Repo-Level CLAUDE.md](#course-artefact-the-repo-level-claudemd)
- [Lesson 4.3: Two Files — One Shared, One Yours](#lesson-43-two-files--one-shared-one-yours)
  - [Same Format, Opposite Purposes](#same-format-opposite-purposes)
  - [A Well-Structured Shared Settings File](#a-well-structured-shared-settings-file)
  - [What Deliberately Isn't in the Shared File](#what-deliberately-isnt-in-the-shared-file)
  - [Permission Evaluation Order: Deny, Ask, Allow, Default](#permission-evaluation-order-deny-ask-allow-default)
  - [Exam Focus: Shared vs Local Distinctions](#exam-focus-shared-vs-local-distinctions)
  - [Check Your Understanding: The Fifteen-Developer Rollout](#check-your-understanding-the-fifteen-developer-rollout)
  - [Scenario Simulation: Permission Architecture at Apex](#scenario-simulation-permission-architecture-at-apex)
- [Lesson 4.4: If You Prompt It More Than Twice, Make It a Command](#lesson-44-if-you-prompt-it-more-than-twice-make-it-a-command)
  - [Commands Have Been Merged Into Skills](#commands-have-been-merged-into-skills)
  - [What a Command Actually Is](#what-a-command-actually-is)
  - [Building One](#building-one)
  - [Frontmatter: More Fields Than the Course Names](#frontmatter-more-fields-than-the-course-names)
  - [Arguments: `$ARGUMENTS` and the Positional Form](#arguments-arguments-and-the-positional-form)
  - [Namespacing: The One Claim I Couldn't Verify](#namespacing-the-one-claim-i-couldnt-verify)
  - [Team Commands vs Personal Commands](#team-commands-vs-personal-commands)
  - [Exam Focus: Slash Command Distinctions](#exam-focus-slash-command-distinctions)
  - [Check Your Understanding: Two Command Designs](#check-your-understanding-two-command-designs)
  - [Scenario Simulation: Command Design at Vantage](#scenario-simulation-command-design-at-vantage)
  - [Course Artefact: The Slash Command Catalogue Entry](#course-artefact-the-slash-command-catalogue-entry)
- [Lesson 4.5: Output Styles Change How Claude Talks](#lesson-45-output-styles-change-how-claude-talks)
  - [Two Different Levers: Knowledge vs Communication](#two-different-levers-knowledge-vs-communication)
  - [The Session-Start Constraint](#the-session-start-constraint)
  - [The Built-In Styles](#the-built-in-styles)
  - [Custom Output Styles](#custom-output-styles)
  - [`keep-coding-instructions`: Layer or Replace](#keep-coding-instructions-layer-or-replace)
  - [Exam Focus: Output Style Distinctions](#exam-focus-output-style-distinctions)
  - [Scenario Simulation: The Hartfield Activation](#scenario-simulation-the-hartfield-activation)
  - [Course Artefact: The Complete Configuration Deliverable](#course-artefact-the-complete-configuration-deliverable)
- [Course Wrap-Up: Configuration and Customisation](#course-wrap-up-configuration-and-customisation)

---

## Lesson 4.1: One Config Doesn't Fit All — The Four Scopes

*Lesson 1 of 5 · Configuration and Customisation*

Claude Code reads configuration from four places, and they do not carry equal weight. When the same setting appears in more than one of them, a fixed priority order decides which value applies. Knowing that order — and knowing which scope to reach for — is what separates a client deployment where the security policy holds from one where it quietly collapses the first time a developer edits a file.

### Why Four Scopes?

The four sources are **Managed** (deployed by IT, highest priority), **Local** (personal per-project overrides, git-ignored), **Project** (team-shared settings committed to the repo), and **User** (personal defaults that follow you across every project). Each scope can only be overridden by something above it in the chain.

> **The working rule: scope is an ownership question before it is a technical one.** Who controls this setting? Who should it affect? Can they override it? Answer those three and the right scope picks itself.

That framing is the point of the lesson. The instinct is to ask *what am I configuring* — the useful question is *who owns it*.

### The Four Scopes

Each scope has a fixed location and a defined audience. Those two facts are all you need to choose correctly on any engagement.

| Scope | File / location | Who it affects | Use it for |
|---|---|---|---|
| **Managed** | System-level (see paths below) | Every session on the machine, no exceptions | Client compliance requirements — anything that must not be overridable |
| **Local** | `.claude/settings.local.json` | Only you, only in this repo | Sandbox URLs, test credentials, experimental settings you're not ready to share |
| **Project** | `.claude/settings.json` | Everyone who clones the repo | Allowed and denied tools, hooks, approved MCP servers — the team baseline |
| **User** | `~/.claude/settings.json` | You, across all your projects | Preferred model, notification preferences, editor mode |

**Managed settings paths.** The course gives two:

| OS | Path |
|---|---|
| macOS | `/Library/Application Support/ClaudeCode/` |
| Linux | `/etc/claude-code/` |

⚠️ **Fact-check — the course's path list is incomplete, and Windows is the gap that matters.** Course 2 established that Windows is *natively* supported, so a Windows-heavy client will need the paths the course omits. Current docs also document:

- **Windows file:** `C:\Program Files\ClaudeCode\managed-settings.json`
- **Windows registry:** `HKLM\SOFTWARE\Policies\ClaudeCode` — the Group Policy route
- **Windows user scope:** `%USERPROFILE%\.claude\settings.json`
- **Drop-in directories** on all platforms: a `managed-settings.d/` subdirectory alongside the system file. Files there **merge alphabetically, with later files overriding earlier ones** — useful when several teams each own a slice of policy.

Note also that the file is named `managed-settings.json`; the course gives the directory only. This is the same table as [Lesson 3.3](./Developer%20Package%20-%20Course%203%20Deployment%20Architecture.md#managed-settings-the-org-level-policy-layer), where managed settings arrive as a network-policy delivery mechanism — here they arrive as the top of the configuration hierarchy. Same file, two jobs.

⚠️ **On Windows, `C:\ProgramData\ClaudeCode\` is the *old* path and no longer works.** The docs are explicit: *"the legacy Windows path `C:\ProgramData\ClaudeCode\managed-settings.json` is no longer supported as of v2.1.75"*, and administrators who deployed there must migrate the file to `C:\Program Files\ClaudeCode\`. This is worth carrying into a client conversation, because a great deal of third-party writing — and most people's memory — still gives `ProgramData`. On a Windows client that upgraded past v2.1.75, an org policy that appears to have silently stopped applying is very likely a file sitting at the dead path. `%ProgramData%` is also the more *natural-looking* location of the two (it is where machine-wide application data conventionally lives), which is exactly why the wrong answer is sticky.

💡 **Managed entries fail gracefully.** From v2.1.169, an invalid entry in managed settings is stripped individually rather than voiding the file — the rest of the policy still applies. Worth telling an IT lead who is nervous about pushing a config they can't test on every machine first.

### Reading the Paths: What the Tilde Means

Worth being precise about, because the paths *are* the concept — and on a client call you'll be reading them aloud to people on three different operating systems.

**`~` is shorthand for your home directory**, expanded by the shell. So `~/.claude/settings.json` resolves to:

| OS | Resolves to |
|---|---|
| macOS | `/Users/yourname/.claude/settings.json` |
| Linux | `/home/yourname/.claude/settings.json` |
| Windows | `%USERPROFILE%\.claude\settings.json` — i.e. `C:\Users\yourname\.claude\settings.json` |

**The leading dot** does nothing clever: it just makes the folder hidden in file browsers.

**Where a file sits on disk determines its reach.** That's the whole distinction:

```
/Users/you/
├── .claude/
│   └── settings.json            ← USER: you, in every project
│
├── work/payments-api/
│   ├── .claude/
│   │   ├── settings.json        ← PROJECT: everyone, this repo (committed)
│   │   └── settings.local.json  ← LOCAL: you, this repo only (gitignored)
│   └── src/
│
└── work/billing-service/
    └── .claude/
        └── settings.local.json  ← a different local file, different rules
```

**User settings live outside any project**, so Claude Code reads them whichever repo you open. **Local settings live inside one repo**, so they apply only there — and `billing-service` gets an entirely separate local file with entirely separate rules.

That geography is what the user-versus-local choice actually turns on:

| Reach for **user** scope when… | Reach for **local** scope when… |
|---|---|
| It's a personal preference you want **everywhere** — theme, editor settings, tools you use across all projects | It's a personal override **for one specific project** |
| | You're **testing a configuration** before sharing it with the team |
| | It's **machine-specific** and wouldn't work for anyone else |

💡 **This is the detail that resolves the Decision 2 confusion below.** The course's scenario blurs "local" and `~/.claude/`; the tree makes the difference concrete — inside a repo versus outside every repo.

### Precedence: Managed Wins, User Is the Last Resort

Claude Code walks this chain top to bottom and takes the first value it finds. The documented order, confirmed almost word for word against the course:

| # | Tier | Behaviour |
|---|---|---|
| 1 | **Managed** | *"Can't be overridden by anything."* Set by IT via MDM, Group Policy or the system-level file. This is where client compliance requirements belong. |
| 2 | **Command-line arguments** | Temporary session overrides — `--allowedTools`, `--model` and friends. Override every file-based setting, but only for that session, and never persisted. |
| 3 | **Local** | `.claude/settings.local.json`. Overrides project and user settings for your session, without touching the shared file. |
| 4 | **Project** | `.claude/settings.json`. The shared team baseline; overrides user settings. |
| 5 | **User** | `~/.claude/settings.json`. Applies when nothing above has set the value. |

🚨 **The counter-intuitive one: managed settings outrank command-line flags.** A developer cannot flag their way past organisational policy. That is the entire reason managed scope exists, and it is prime exam material — the plausible-sounding distractor is that a CLI flag, being the most explicit and most immediate instruction, wins.

> **Reconciling this with Course 2.** [Lesson 2.2](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#configuration-config-and-the-settings-hierarchy) taught a **four**-level hierarchy that omitted local scope, and the notes flagged it against the docs. This lesson teaches the full **five**-level order and matches current documentation exactly. The earlier list was the simplification; **this is the one to memorise.**

### The Permission Merge Exception

Everything above describes *override* behaviour. Permissions do not work that way, and this is the single most examinable idea in the lesson.

> *"Permission rules behave differently because they merge across scopes rather than override."* — confirmed verbatim in current docs.

Three consequences, all confirmed:

1. **Allow and deny lists combine.** A developer's `settings.local.json` allow rule **adds to** the project's list rather than replacing it. Nothing is lost when a lower scope adds rules.
2. **Deny takes absolute precedence over allow.** Where the two collide, deny wins — regardless of which scope each came from.
3. **A developer can expand their own permissions locally, but can never remove a deny rule set at project or managed scope.** A local allow rule cannot defeat a higher-scope deny.

That asymmetry is exactly what makes the model safe to hand to developers: local scope is a way to grant yourself more rope, never a way to cut a policy. It is the answer to the security question *"what stops someone editing their own config to get around this?"*

💡 **One documented wrinkle worth knowing:** workspace trust is required before *project*-scope allow rules take effect, but **not** for *local*-scope allow rules — the reasoning being that you wrote the local file yourself, whereas the project file arrived with someone else's code.

### Choosing Your Scope

On most engagements the two decisions that matter are whether a setting travels with the repo and whether it should stay private to one developer.

| | **Project scope** | **Local scope** |
|---|---|---|
| **File** | `.claude/settings.json` | `.claude/settings.local.json` |
| **Travels with the repo?** | Yes — committed to git | No — git-ignored |
| **Who gets it** | Every developer who clones | Only you |
| **Typical contents** | Pre-approved commands, denied tools, MCP servers, hooks | Sandbox URLs, test credentials, experiments |
| **Visible in code review?** | Yes — which is a feature | No |

Change a project setting once and it applies to everyone, automatically, on their next checkout. That property — plus review visibility — is why team standards belong there and nowhere else.

💡 **On the git-ignore behaviour, precisely.** The docs are narrower than the course's "git-ignored automatically": *when Claude Code itself saves a setting to this file* in a repository that doesn't already ignore it, Claude Code adds `**/.claude/settings.local.json` to your **global git excludes file**. Create the file by hand and nothing is ignored for you — you must add it yourself. Worth knowing before you promise a client's security lead that credentials in local settings "can't be committed".

💡 **Local settings resolve to the git repository root**, not the directory you launched the session from — so the same local file applies across worktrees of the same repo.

### Two Settings the Course Places Loosely

⚠️ **Keybindings are not a `settings.json` concern.** The course lists "editor keybindings" as an example of user-scope settings. In current docs, `settings.json` carries only `editorMode` (`normal` or `vim`); full keyboard customisation lives in a **separate `~/.claude/keybindings.json` file**. Notification preferences, by contrast, *are* genuine settings keys — `agentPushNotifEnabled`, `awaySummaryEnabled` and `spinnerTipsEnabled` are all documented.

💡 **`model` is read once at session start.** It is a real settings key at every scope, but changing it mid-session has no effect — use the `/model` command instead. `outputStyle` behaves the same way; every other setting reloads live. The course doesn't mention this, and it is precisely the sort of thing that makes a developer think their config "isn't working".

### The Inspection Tools the Course Omits

The lesson never says how to find out which scope a value actually came from. Two documented answers, both useful on a support call:

- **`/status`** lists **"Setting sources"** — the files and scopes currently loaded.
- **`claude doctor`** surfaces invalid entries **with the source file and field name**, which turns "my settings aren't applying" into a one-command diagnosis.

### Exam Focus: Scope Distinctions

- **Five tiers, in order: managed → CLI flags → local → project → user.** If a question offers four levels without local scope, that is the Course 2 simplification; the five-level order is what current docs state.
- **Managed settings beat command-line flags.** The most likely trap in the lesson. Policy is not overridable by the person the policy is about.
- **Permissions merge; they don't override.** And within the merged set, **deny beats allow, absolutely.** Expect this phrased as "can a developer allow something the project denies?" — no.
- **"Survives a reinstall" and "cannot be overridden" both mean managed scope.** Any wording about enforcement, compliance or policy points to the same answer.
- **Project scope = travels with the repo. Local scope = stays on the machine.** The discriminator in almost every scope question is whether the setting should reach other people.
- **Ask who owns it, not what it is.** The lesson's own framing, and the reasoning the scenario questions reward.

### Scenario Simulation: The Meridian Rollout

**Setup:** Day 3 of a Claude Code activation at Meridian Bank. Security and the development team both have requirements. Three decisions, 6 points available.

**Decision 1 — Security wants `curl` blocked** on every developer machine, and the policy must survive a developer uninstalling and reinstalling Claude Code.

| Option | Verdict | Why |
|---|---|---|
| **A · Managed scope** | ✓ **Strong call** | The only layer developers cannot override. An MDM-pushed policy lives outside the application's own directories, so **a reinstall doesn't touch it** — and project and user settings both apply beneath it. |
| B · Project `.claude/settings.json` deny list | ✗ | The correct file for a team baseline, the wrong one for a security control: it lives in a repo the developers can edit, and it covers only that repo. |
| C · User settings | ✗ | The lowest priority in the chain, and owned by the very person being restricted. |

**Decision 2 — A developer prefers a different model** for their own workflow, without affecting colleagues. Which scope?

| Option | Verdict | Why |
|---|---|---|
| **A · The scope that never touches the repo** | ✓ **Strong call (course answer)** | Stays on the developer's machine, teammates are unaffected, and the preference never leaks into version control. |
| B · User scope | ✗ *(per the course — but see below)* | Marked wrong in the scenario, despite the lesson body listing "preferred model" as a **user**-scope example. |
| C · Project `settings.json` | ✗ | Visible to the whole team and applied to all of them — the opposite of what was asked. |

⚠️ **The course contradicts itself here, and you should know which way to jump.** The scenario's correct option is labelled **"Local scope"** but describes the path **`~/.claude/`** — which is the **user**-scope path. Local scope is `.claude/settings.local.json`, inside the repo. So the winning option pairs the local label with the user location, while the lesson body calls model preference a *user*-scope example and the scenario marks user scope wrong.

**How to answer it:** the discriminator the label and the path both agree on is *"stays with the individual, never reaches the repo or the team"* — pick the option worded that way and don't read the path too closely. **For real client work the two genuinely differ:** a preference for *every* project is user scope (`~/.claude/settings.json`); a preference for *this repo only* is local scope (`.claude/settings.local.json`). And remember `model` is read at session start, so a mid-session edit changes nothing.

**Decision 3 — The team wants `docker run` pre-approved** for their deployment workflow, for every developer rather than one.

| Option | Verdict | Why |
|---|---|---|
| **A · Project `.claude/settings.json`** | ✓ **Strong call** | The allow rule travels with the repo, so every developer who clones it gets the pre-approval — **and the rule is visible in code review**, which is how a permission grant should be governed. |
| B · Local scope | ✗ | Per-developer and per-checkout; every new joiner would have to repeat it, undocumented. |
| C · Leave it unconfigured and approve manually | ✗ | Turns a one-line team standard into a prompt every developer answers by reflex several times a day — which is how approval fatigue starts. |

**The debrief — 6/6.** Each policy need matched to the right enforcement layer: non-negotiable to managed, personal to the individual, team standard to the repo. **That precision is what stops a client environment from being quietly overridden.**

---

## Lesson 4.2: CLAUDE.md Is the Project's Persistent Memory

*Lesson 2 of 5 · Configuration and Customisation*

Lesson 4.1 covered how the tool is configured. This one covers what Claude *knows* about the codebase. `CLAUDE.md` is the file that carries project context from session to session — so you stop re-explaining the same architecture, the same build command and the same deprecated pattern every time you open a terminal.

### The Memory Hierarchy

`CLAUDE.md` files live in several places, and — unlike `settings.json` — **they do not override each other. They concatenate.** Claude reads all of them, broadest scope first, so a project instruction lands in context *after* an org-wide policy.

> *"All discovered files are concatenated into context rather than overriding each other. Across the directory tree, content is ordered from the filesystem root down to your working directory."* — current docs, confirming the course exactly.

| Scope | Location | What belongs there |
|---|---|---|
| **Managed policy** | System-level (see paths below) | Organisation-wide instructions deployed by IT. Applies to every session on the machine and **cannot be excluded by developers**. |
| **User** | `~/.claude/CLAUDE.md` | Your preferences across all projects: coding style, error-handling approach, personal shortcuts. Follows you everywhere. |
| **Project** | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Architecture decisions, coding standards, build commands, common workflows. Committed to source control and shared. **The one to get right.** |
| **Local** | `./CLAUDE.local.md` | Personal project notes — sandbox URLs, test data, anything you don't want committed. Add it to `.gitignore`. |

⚠️ **Fact-check — the same Windows gap as Lesson 4.1.** The course gives only the macOS managed path. The full documented set:

| OS | Managed policy CLAUDE.md |
|---|---|
| macOS | `/Library/Application Support/ClaudeCode/CLAUDE.md` |
| Linux / WSL | `/etc/claude-code/CLAUDE.md` |
| Windows | `C:\Program Files\ClaudeCode\CLAUDE.md` |

💡 **The enterprise route the course doesn't mention: the `claudeMd` settings key.** Rather than deploying a separate file, an organisation can put managed CLAUDE.md content **directly inside `managed-settings.json`**. It loads at the same precedence as the managed file — before user and project memory. It is honoured **only** in managed settings; setting `claudeMd` at user, project or local scope has no effect. For a client whose IT team already ships `managed-settings.json` via MDM, this is one artefact to deploy instead of two.

> **`CLAUDE.local.md` is current, not deprecated.** Worth stating plainly, because the pattern looks superseded: the docs still document creating it at the project root, where *"it loads alongside `CLAUDE.md` and is treated the same way."* The one genuine alternative is for sharing personal instructions **across worktrees** — there the docs suggest importing from your home directory (`@~/.claude/my-project-instructions.md`) instead, since a gitignored file doesn't travel between worktrees.

### Subdirectory Files Load On Demand

This is the mechanism that makes the hierarchy work on a large repo, and the docs are precise about it:

> *"Claude also discovers `CLAUDE.md` and `CLAUDE.local.md` files in subdirectories under your current working directory. Instead of loading them at launch, they are included when Claude reads files in those subdirectories."*

There are therefore **two different loading behaviours**, and the course only describes one:

| Direction | When it loads |
|---|---|
| **Ancestors** — files above your working directory, walking up to the filesystem root | **At launch**, every session |
| **Descendants** — files in subdirectories beneath your working directory | **On demand**, when Claude reads a file in that directory |

That asymmetry is the whole point: a monorepo can carry a dozen module-level files without any of them costing context until they're relevant.

💡 **After `/compact`, the project-root CLAUDE.md is reloaded**; nested files reload only when Claude next reads a file in their directory.

### What to Include — and What to Delete

> **The inclusion test:** if you typed it into chat last session, it belongs in CLAUDE.md. **The pruning rule:** if Claude does it right *without* the instruction, delete the instruction.

Add an entry when:

1. Claude makes the same mistake twice.
2. A code review catches something Claude should have known about this codebase.
3. You type the same correction you typed last session.
4. A new team member would need the same context to be productive.

Keep it to facts Claude should hold in **every** session: build commands, naming conventions, architectural decisions, "always do X" rules. If an entry is a multi-step procedure, or only matters for one part of the codebase, it belongs in a **skill** or a **path-scoped rule** instead — not in memory that loads unconditionally.

🚨 **Bloat degrades adherence.** This is the counter-intuitive part and it is examinable: a longer CLAUDE.md does not mean a better-behaved Claude. More instructions dilute the ones that matter. Pruning is maintenance, not tidying.

### Writing Instructions That Actually Work

CLAUDE.md content is loaded as context, so *how* it is written determines how consistently it is followed. The test is verifiability.

| ✗ Vague — doesn't work | ✓ Specific — works |
|---|---|
| "Format code properly" | "Use 2-space indentation. Run `npm test` before committing." |
| Too abstract to act on; Claude may interpret "properly" differently each session, and **nothing about it can be verified** | Concrete enough that Claude can check whether it complied — **and so can a reviewer** |

**Size, confirmed against the docs:** *"target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."* The documented remedy when instructions outgrow that is **path-scoped rules**, so instructions load only when Claude works with matching files.

**Use `@path/to/file` imports rather than copying content in.** Confirmed behaviour:

- Imported files are **expanded and loaded into context at launch**, alongside the CLAUDE.md that references them.
- Imports are **recursive** — imported files can import others — to a **maximum depth of four hops**.
- They work in `CLAUDE.md`, `CLAUDE.local.md` and rules files at every scope.

⚠️ **The import gotcha the course omits: external imports need approval.** The first time Claude Code meets an external import in a project, it shows an approval dialog listing the files; **decline and the imports stay disabled.** User-level imports load without a dialog. Worth knowing before you tell a client the `@`-reference pattern is transparent — on their machine, on day one, it isn't.

💡 **An import still costs context.** Splitting a long file into imports organises it; it does not shrink what loads at launch. Only path-scoped rules and subdirectory files do that.

**Bootstrapping:** run **`/init`** in a new project and Claude analyses the codebase, drafting build commands, conventions and structure. Refine from there.

### Large Repo Patterns

Enterprise client repos are rarely a single codebase, and the hierarchy is built for that. A well-structured monorepo carries:

- **Monorepo root** — system overview, team structure, modernisation strategy. Loads every session.
- **Each service boundary** — API design and data models in `backend/`; UI patterns and the component library in `frontend/`. Loads on demand.
- **`test-cases/`** — coverage requirements and automation strategy. Loads on demand.

**When another team's memory files create noise, exclude them.** The `claudeMdExcludes` setting takes *"glob patterns or absolute paths of `CLAUDE.md` files to skip when loading memory"*:

```json
{
  "claudeMdExcludes": ["**/vendor/**/CLAUDE.md"]
}
```

🚨 **It applies at user, project and local scope only — a managed policy CLAUDE.md cannot be excluded.** The docs are explicit that this is deliberate: *"This ensures organization-wide instructions always apply regardless of individual settings."* Same principle as managed `settings.json` in Lesson 4.1 — the policy layer is not opt-out-able, and that is what makes it worth deploying.

### Context, Not Enforcement

The single most important idea in the lesson, and the one clients most often get wrong.

> *"Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead."*

Three layers, in increasing order of hardness:

| Layer | What it is | When to reach for it |
|---|---|---|
| **CLAUDE.md** | Guidance loaded as context. Followed, not guaranteed — *"there's no guarantee of strict compliance, especially for vague or conflicting instructions"* | The vast majority of team and project guidance |
| **Hooks** | Shell commands that run at **fixed lifecycle events**, regardless of what Claude decides | "Must run before every commit" / "after each file edit" |
| **Managed settings** | Policy applied **before Claude ever runs** — `permissions.deny`, sandbox settings | Blocking specific tools, commands or file paths |

So: *"format code properly"* is a CLAUDE.md line. *"Run the formatter before every commit"* is a hook. *"This tool may never run"* is managed settings. Choosing the wrong layer is how a client ends up believing a policy is enforced when it is only suggested.

> **Cross-reference:** `--bare` ([Lesson 2.5](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#the-five-flags-that-shape-every-headless-workflow)) disables CLAUDE.md loading entirely along with hooks, skills and MCP servers — which is exactly why it's the reproducible-CI flag. If memory is where your standards live, `--bare` runs without them by design.

### Exam Focus: CLAUDE.md Distinctions

- **Memory concatenates; settings override.** The clearest contrast in the course, and the likeliest trap. Nothing in the memory hierarchy replaces anything below it.
- **CLAUDE.md is context, not enforcement.** Any question containing "must", "guaranteed", "regardless of what Claude does" or "enforced" is pointing at **hooks** or **managed settings**, not memory.
- **Ancestors load at launch; subdirectories load on demand.** The mechanism that keeps monorepo context lean.
- **Managed policy memory cannot be excluded** — `claudeMdExcludes` covers user, project and local only. Same shape as managed settings: policy is not opt-out-able.
- **Personal notes never go in the project file.** Project CLAUDE.md is committed and shared; `CLAUDE.local.md` (gitignored) is the answer, and personal *preferences across projects* go to `~/.claude/CLAUDE.md`.
- **`/init` is non-destructive** — it suggests improvements to an existing file rather than overwriting it, so it's safe to run at any point in an engagement.
- **Shorter is more effective.** Under 200 lines, specific and verifiable, pruned when no longer needed.

### Check Your Understanding: Four True/False Statements

These are the misconceptions that surface most often when a client team first configures Claude Code.

| # | Statement | Answer | Why |
|---|---|---|---|
| 1 | "CLAUDE.md instructions are enforced — Claude must follow them regardless of what happens in the session." | **False** | Loaded as context, not enforced configuration. No guarantee of strict compliance, especially for vague or conflicting instructions. **For hard enforcement at a lifecycle event, write a hook.** |
| 2 | "A project CLAUDE.md is the right place for personal sandbox URLs and test data." | **False** | It's committed and shared with the team. Personal, machine-specific notes belong in `CLAUDE.local.md`, gitignored so they never leave your machine. |
| 3 | "Running `/init` in a project that already has a CLAUDE.md will overwrite it." | **False** | `/init` **suggests improvements** instead. Safe to run at any point — a good way to catch what Claude has inferred about the project that nobody wrote down. |
| 4 | "Developers can exclude an org-wide managed CLAUDE.md with `claudeMdExcludes`." | **False** | It works on user, project and local files only. Managed policy files cannot be excluded, **by design**. |

> **Notice all four are false.** The exam version will mix the polarity, so revise the *reason* rather than the pattern.

### Scenario Simulation: The Whitmore Engagement

**Setup:** Four days into a new engagement at Whitmore Group, configuring how Claude remembers this codebase. Three decisions, 6 points available.

**Decision 1 — The architecture log.** The platform team has a 60-page architectural decision log and wants Claude to know all of it.

| Option | Verdict | Why |
|---|---|---|
| A · Paste the full 60 pages into CLAUDE.md | ✗ | Blows the 200-line target by an order of magnitude, loads every session, and **reduces adherence to everything else in the file**. |
| **B · Write a 3-paragraph summary and `@docs/architecture.md`** | ✓ **Strong call** | Claude pulls the full detail when it's relevant without carrying it every session. **Signal over volume** — the governing principle of the whole lesson. |
| C · Skip architecture; just add build commands | ✗ | Solves the bloat problem by discarding the context the team actually asked for. |

**Decision 2 — A recurring mistake.** Two weeks in, Claude keeps suggesting a deprecated ORM pattern the team migrated away from six months ago.

| Option | Verdict | Why |
|---|---|---|
| A · Escalate to Anthropic as a model behaviour issue | ✗ | It isn't a model defect — it's missing project context. The codebase's history isn't visible to a fresh session. |
| **B · Add a "What NOT to do" entry naming the deprecated pattern** | ✓ **Strong call** | Exactly what that section is for. **An explicit prohibition is more reliable than hoping Claude infers the migration from the codebase** — and it satisfies the "same mistake twice" inclusion test. |
| C · Correct it every session in conversation | ✗ | The definition of an instruction that should have been written down — you're paying the same cost indefinitely. |

**Decision 3 — Scaling the file.** An engineer asks whether to split personal preferences out of a lengthening CLAUDE.md.

| Option | Verdict | Why |
|---|---|---|
| **A · Move them to `~/.claude/CLAUDE.md`** | ✓ **Strong call** | The repo file is for the project; personal preferences follow the individual across every project. **Mixing them pollutes shared context with one person's preferences** — which every teammate then loads. |
| B · Keep everything in one file for simplicity | ✗ | Simple for the author, costly for everyone else, and it accelerates the bloat that degrades adherence. |
| C · Personal preferences don't belong in Claude at all | ✗ | They do — just at user scope. |

**The debrief — 6/6.** Curated signal, not documentation storage. **Treating CLAUDE.md as a precision instrument rather than a wiki is the judgement this lesson is testing.**

### Course Artefact: The Repo-Level CLAUDE.md

Lesson 4.2's contribution to the course artefact — a configured CLAUDE.md plus a custom slash command, ready to deploy on a client engagement. Build it on a sample repo:

1. **`## Build & Test` first.** The exact commands to build and run tests. These are what Claude needs in *every* session, so they go at the top.
2. **`## Architecture`.** Two or three sentences on structure and any non-obvious decisions. Use `@path/to/doc` to reference existing documentation rather than duplicating it.
3. **`## Code Style`.** Two or three **specific, verifiable** rules. Apply the vague-to-specific test: if you'd have to make a judgement call to verify a rule, it's too vague to be useful.

---

## Lesson 4.3: Two Files — One Shared, One Yours

*Lesson 3 of 5 · Configuration and Customisation*

Both files use the same JSON format and both live in the project's `.claude/` directory. **The difference is entirely ownership and visibility** — and getting it wrong is how configuration drift starts on a client team.

### Same Format, Opposite Purposes

| | **`.claude/settings.json`** — shared | **`.claude/settings.local.json`** — personal |
|---|---|---|
| **Git** | Committed | Gitignored |
| **Reach** | Every developer who clones the repo | Only you, only this project |
| **Use for** | Permission allow/deny rules · hook definitions · approved MCP servers · company announcements | Personal permission-mode preferences · experimental config you're testing · machine-specific tool paths · excluding noise from other teams' CLAUDE.md files |

The last item on the personal list is `claudeMdExcludes` from [Lesson 4.2](#large-repo-patterns) — a good example of the ownership test in action. Another team's noisy memory files are *your* problem, not a fact about the repo, so the exclusion belongs in your file.

> **The governing rule: if it only works on your machine, it doesn't go in the shared file.**

Both files sit *inside* the repo, which is what separates them from user scope — see [the path geography in Lesson 4.1](#reading-the-paths-what-the-tilde-means) for why "inside one repo" versus "outside every repo" is the distinction that actually decides scope.

### A Well-Structured Shared Settings File

This is what you'd commit at the start of an engagement:

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(npm run lint)",
      "Bash(npm run test *)",
      "Bash(git status)",
      "Bash(git log *)"
    ],
    "deny": [
      "Bash(curl *)",
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)"
    ]
  },
  "companyAnnouncements": [
    "Review our coding guidelines at docs.acme.com/claude"
  ]
}
```

**Every element here checked out against the docs**, which is worth knowing because it makes this block safe to reuse verbatim in a client's config pack:

- **The `$schema` URL is exactly right** — `https://json.schemastore.org/claude-code-settings.json`. It gives autocomplete and inline validation in VS Code and Cursor. Include it in every project settings file you set up; it costs one line and catches typos that would otherwise fail silently.
- **`companyAnnouncements` is a real key** — an array of strings *"displayed to users at startup"*, cycled at random if you supply several. Settable at any scope.
- **The rule syntax is documented as written**: the trailing ` *` wildcard for prefix matching, `./`-prefixed paths and gitignore-style `**` globs for `Read` rules.

💡 **`WebFetch(domain:example.com)` is the documented form** for domain rules, and it supports wildcards — `WebFetch(domain:*.example.com)`. That's the syntax behind the Apex scenario below.

### What Deliberately Isn't in the Shared File

The course makes a point of three omissions. Two hold up; one doesn't.

| Omission | Verdict |
|---|---|
| **Environment variables with credentials** | ✓ Correct, and non-negotiable — never in a committed file |
| **A `defaultMode` override** | ✓ Broadly right, for a subtler reason than the course gives (below) |
| **The model preference — "that's a user setting"** | ⚠️ **Not accurate** |

⚠️ **Fact-check — `model` is settable at project scope.** The docs show `model` as a normal settings key and project settings are a documented place for it, so it is not a user-only setting. The course's *advice* is still defensible — a shared repo pinning everyone's model is usually a decision you want made deliberately rather than inherited — but don't state the restriction as a fact to a client, because it isn't one. (Remember from [Lesson 4.1](#two-settings-the-course-places-loosely) that `model` is read once at session start regardless of where it's set.)

💡 **The real `defaultMode` nuance, which the course gestures at without naming.** `defaultMode` can be set at *any* scope — but **`defaultMode: "auto"` is ignored when it comes from project or local settings**, and honoured only from user or managed settings. The reason is elegant: it stops a repository from granting itself auto mode simply by being cloned. So "don't put `defaultMode` in the shared file" lands on the right answer; the actual mechanism is that the most permissive value wouldn't be honoured there anyway.

> 🚨 **`permissions.defaultMode` is confirmed after all.** [Lesson 2.4](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#sandbox-configuration-in-settingsjson) flagged this key as unverifiable and advised checking before shipping it in a client config pack. It is now confirmed as documented, in both the settings and permission-mode references, taking `default`, `acceptEdits`, `plan`, `auto`, `dontAsk` and `bypassPermissions`. **Treat that earlier caution as withdrawn** — the key is real and safe to use.

### Permission Evaluation Order: Deny, Ask, Allow, Default

The mechanism behind the merge behaviour from [Lesson 4.1](#the-permission-merge-exception), confirmed almost word for word:

> *"Rules are evaluated in order: deny, then ask, then allow. The first match in that order determines the outcome."*

| # | Stage | Behaviour | Example |
|---|---|---|---|
| 1 | **Deny** | If any deny rule matches, the tool use is **blocked regardless of what allow rules say**. Protects sensitive files and blocks risky commands. | `Read(./.env)` |
| 2 | **Ask** | No deny match, but an ask rule matches → Claude prompts for confirmation. For operations a human should approve. | `Bash(git push *)` |
| 3 | **Allow** | A matching allow rule → proceeds **without a prompt**. For safe, frequent commands that shouldn't interrupt the workflow. | `Bash(npm run test *)` |
| 4 | **Default** | Nothing matched → **ask**. Unknown tool uses require human approval. | — |

Two consequences worth holding onto. **The default is safe**, so an incomplete allow list costs friction, never safety. And **deny is absolute** — first in the order, and unbeatable by any allow rule at any scope. That is what makes a deny rule the right instrument for a security requirement and an allow rule merely a convenience.

💡 **`ask` is a genuine third array**, not a conceptual stage — `permissions.ask` sits alongside `allow` and `deny`, and is the documented way to keep a human checkpoint on specific actions while otherwise running in auto mode.

### Exam Focus: Shared vs Local Distinctions

- **Deny → ask → allow → default ask.** First match in that order wins. If a question sets a deny rule against an allow rule, **deny wins**, whichever scope each came from.
- **The default is ask**, so unknown tool uses are never silently permitted.
- **"Every developer who clones gets it" = `settings.json`. "Without affecting anyone else" = `settings.local.json`.** These two phrases decide nearly every question in the lesson.
- **User settings are the wrong answer for a team baseline** — they'd need manual distribution to every machine and wouldn't reach new joiners. This is the distractor in the fifteen-developer question.
- **Org-wide and cross-repo means managed scope**, not project scope. A project rule only ever covers its own repo.
- **`$schema` and `companyAnnouncements` are both real keys** — worth recognising by name.

### Check Your Understanding: The Fifteen-Developer Rollout

**The question:** fifteen developers are starting a deployment. The lead architect wants `npm run test` and `npm run lint` pre-approved for everyone and `curl` blocked, while letting individuals experiment with extra allow rules on their own machines without affecting colleagues.

| Option | Verdict | Why |
|---|---|---|
| A · Put all rules in each developer's `~/.claude/settings.json` | ✗ | **Requires manually syncing the file to fifteen machines, and wouldn't apply to new team members at all.** The maintenance burden is the tell. |
| **B · Team rules in `.claude/settings.json`, personal experiments in `.claude/settings.local.json`** | ✓ **Correct** | Everyone who clones gets the shared rules automatically, no distribution needed; the gitignored local file lets individuals add rules **with no risk of committing them or affecting colleagues**. |
| C · Everything in `.claude/settings.local.json` "to keep it flexible" | ✗ | Flexible and unshared — the shared baseline never reaches anyone, which was the whole requirement. |

The reasoning that makes B correct is the merge behaviour: because permission arrays combine across scopes, a developer's local allow rules *add to* the project's rules rather than replacing them. The two halves of the requirement aren't in tension.

### Scenario Simulation: Permission Architecture at Apex

**Setup:** Apex Logistics is three weeks from go-live and you're configuring Claude Code for the platform team. Three decisions, 6 points available.

**Decision 1 — A cross-machine guardrail.** Security requires `WebFetch(domain:internal-ledger.apex.com)` blocked on **every engineer's machine, not just the platform repo**.

| Option | Verdict | Why |
|---|---|---|
| A · A deny rule in `.claude/settings.json` | ✗ | Covers one repo. The requirement said every machine — and an engineer working in any other checkout is unprotected. |
| **B · A managed policy pushed by IT** | ✓ **Strong call** | **The only scope that covers all engineers, all repos, reliably** — it applies to every session on the machine and sits above project and local config. |
| C · Ask each engineer to add it to `settings.local.json` | ✗ | A security control that depends on fifteen people voluntarily configuring it, in a file only they control. |

**Decision 2 — Testing an MCP server** locally before recommending it to the team.

| Option | Verdict | Why |
|---|---|---|
| A · Add it to `.claude/settings.json` | ✗ | Commits an untested server to everyone's config — the thing you're trying to avoid. |
| **B · Configure it locally, scoped to this project** | ✓ **Strong call (course answer)** | Personal and gitignored, so you can test thoroughly before committing anything to the shared config. **The instinct is right** — but see the file-name correction below. |
| C · Add it to `~/.claude/settings.json` | ✗ | Loads the experimental server in **every project you open**, not just this one. |

🚨 **Fact-check — MCP server definitions do not live in `settings.json` at all.** The course lists "approved MCP server configurations" as shared-settings content and has you test one by adding it to `settings.local.json`. Neither file takes server definitions. The documented locations are:

| Scope | MCP configuration file |
|---|---|
| User | `~/.claude.json` |
| Project | `.mcp.json` |
| Managed | `managed-mcp.json` in the system directories |

What `settings.json` *does* carry is MCP **control** keys, not definitions — `deniedMcpServers` (which merges across scopes like other permission arrays), plus the managed-only `allowManagedMcpServersOnly` and `allowAllClaudeAiMcps`. So the shared file governs *which* servers are permitted; it never describes how to launch one.

**How to answer it:** the course's reasoning is sound and its answer is the right *scope* — personal, project-scoped, uncommitted — so pick option B on the exam. **For real client work, put the server definition in a `.mcp.json` you don't commit**, and use the settings file only to allow or deny servers by name.

**Decision 3 — A team-wide allow rule.** The team agrees to pre-approve `Bash(docker compose up *)` for all developers.

| Option | Verdict | Why |
|---|---|---|
| **A · `.claude/settings.json`** | ✓ **Strong call** | Committed to git, so **every collaborator picks it up on pull**. Team agreements belong in shared config, where they're also visible in review. |
| B · Have every developer add it to their own local file | ✗ | Fifteen identical edits, no single source of truth, and silently missing for anyone who joins later. |
| C · Leave it unconfigured and approve manually | ✗ | A daily prompt everyone answers by reflex — approval fatigue, which erodes the value of every *other* prompt. |

**The debrief — 6/6.** Managed for what must hold everywhere, project for what the team agreed, local for what isn't ready to share. **Not over-sharing config that isn't ready to share is the judgement being tested.**

---

## Lesson 4.4: If You Prompt It More Than Twice, Make It a Command

*Lesson 4 of 5 · Configuration and Customisation*

Custom slash commands turn repeated prompts into reusable, version-controlled team assets. There is no special syntax to learn: a command is a Markdown file with optional YAML frontmatter, and any `.md` file dropped into `.claude/commands/` becomes a command automatically.

### Commands Have Been Merged Into Skills

**Read this before the rest of the lesson**, because it reframes everything in it — and the course doesn't mention it at all.

> *"**Custom commands have been merged into skills.** A file at `.claude/commands/deploy.md` and a skill at `.claude/skills/deploy/SKILL.md` both create `/deploy` and work the same way. Your existing `.claude/commands/` files keep working. Skills add optional features: a directory for supporting files, frontmatter to control whether you or Claude invokes them, and the ability for Claude to load them automatically when relevant."*

So nothing in this lesson is broken or deprecated — `.claude/commands/*.md` files *"still work and support the same frontmatter"*. But the documentation has consolidated onto the **skills** page, and skills are the form to reach for on new work. Two practical consequences:

1. **For the exam, learn the lesson as taught.** The commands form is current and correct.
2. **On a client engagement, know that you're choosing the older of two equivalent surfaces.** If the client's command needs supporting files, a reference doc, or the ability for Claude to invoke it automatically when relevant, a skill directory is the better artefact.

⚠️ **This also explains the verification gaps flagged later in this lesson.** Several features — argument indexing, `!` bash execution, `@` file references — are documented thoroughly on the skills page but **not restated for command files**. They very likely work identically, since the docs say the two share a system. "Very likely" is not "documented", so they're marked accordingly below.

### What a Command Actually Is

| Element | Behaviour |
|---|---|
| **Location** | `.claude/commands/` — project-level, committed to git, available to every developer on the team |
| **Filename** | Becomes the command name. `review-pr.md` → `/review-pr` |
| **Frontmatter** | Optional YAML controlling behaviour — which tools it may invoke, what shows in the picker |
| **Arguments** | `$ARGUMENTS` placeholder, substituted with text passed at invocation: `/review-pr 1234` |

✅ **No registration and no restart.** Claude Code watches the directories for changes and *"picks up the change within the current session"*. Drop the file in and it's live — which makes commands unusually good to demo on a client call.

### Building One

A complete command for reviewing pull requests against an engagement's security checklist:

```markdown
---
description: Review a pull request against the security checklist
allowed-tools: Read, Bash(git *)
---

## PR Review: $ARGUMENTS

You are reviewing PR $ARGUMENTS against Acme Corp's security checklist.

Run `git diff main` to inspect the changed files, then evaluate:

- No credentials, tokens, or API keys in changed files
- No new eval() or dynamic code execution patterns
- No new external network calls without logging
- Dependency changes have corresponding security review notes

Summarise your findings as: approved / needs changes / blocked.
For each finding, cite the specific file and line number.
```

Invoked as `/review-pr 847`: Claude substitutes `$ARGUMENTS` with `847`, restricts tool use to `Read` and `Bash(git *)`, and runs the checklist.

✅ **The `allowed-tools` syntax is valid as written** — the field accepts a space- or comma-separated string, or a YAML list.

> **The design principle, and it's a good one:** write the command for the person who'll use it **on the worst day of a sprint** — under pressure, context-switching. The prompt body should be specific enough to run without thinking and short enough to read in under thirty seconds.

### Frontmatter: More Fields Than the Course Names

The course names two fields. The documented set is considerably larger, and three of the omissions are worth knowing.

| Field | What it does |
|---|---|
| `description` | What the command does. Shown in the picker — **and used by Claude to decide when to apply it** |
| `allowed-tools` | Tools usable without prompting during this command's turn |
| `argument-hint` | Hint shown during autocomplete, e.g. `[issue-number]` |
| `disable-model-invocation` | `true` prevents Claude invoking it — only you can |
| `model` / `effort` | Override the model or effort level for this command |
| `disallowed-tools` | Tools removed from the pool while the command is active |

🚨 **`description` is not just a label.** The docs are explicit that *"Claude uses this to decide when to apply the skill"* — the description sits in context so Claude knows the command exists and when it's relevant. **A vague description doesn't just look bad in the picker; it degrades Claude's ability to reach for the command at the right moment.** The lesson's "specific beats vague" principle applies to the frontmatter, not only the body.

💡 **`disable-model-invocation: true` is the control for commands with side effects.** It removes the command from Claude's context entirely, so only a human can trigger it. The docs name exactly the cases: *"workflows with side effects or that you want to control timing, like `/commit`, `/deploy`, or `/send-slack-message`."* On a client engagement, this is the answer to "what stops Claude deploying on its own?" — and the course never mentions it.

⚠️ **A caveat on the longer field list.** The docs say command files *"support the same frontmatter"* as skills, but they don't enumerate which fields apply to legacy command files specifically. `description`, `allowed-tools` and `argument-hint` are safe. The rest are documented for skills and *should* carry over — verify before shipping one in a client's config pack.

### Arguments: `$ARGUMENTS` and the Positional Form

✅ **`$ARGUMENTS` expands to the full argument string as typed** — the course's version, and correct.

⚠️ **Positional arguments also exist, and the course omits them.** Documented on the skills page as `$ARGUMENTS[N]` with `$N` as shorthand, **zero-based**: for `/migrate-component SearchBar React Vue`, `$ARGUMENTS[0]` is `SearchBar`, `$ARGUMENTS[1]` is `React`. Indexed arguments use shell-style quoting, so multi-word values need quotes. Note the zero-based indexing — the instinct from shell scripting is that `$1` is the first argument; here `$0` is.

Also documented for skills, and worth knowing exists: a `arguments` frontmatter field giving **named** placeholders (`$issue`, `$branch`), and substitutions like `${CLAUDE_PROJECT_DIR}` and `${CLAUDE_SESSION_ID}`.

### Namespacing: The One Claim I Couldn't Verify

The course says nesting files in folders creates namespaces — `security/audit.md` → **`/security:audit`**.

⚠️ **This could not be confirmed for command files, in either direction.** What the documentation actually establishes:

- For `.claude/commands/`, only the **flat** case is documented: `.claude/commands/deploy.md` → `/deploy`.
- Colon namespacing *is* documented, but for nested **`.claude/skills/`** directories, and in a different form — the namespace is the **subdirectory path relative to your working directory**, so `apps/web/.claude/skills/deploy/SKILL.md` is invoked as `/apps/web:deploy`.

So the course's mechanism (immediate parent folder becomes the namespace) doesn't match the documented skills form (working-directory-relative path becomes the namespace), and the commands page doesn't cover subdirectories at all.

**How to handle it:** answer the exam with `/security:audit`. **Don't promise the behaviour to a client — type `/` and check the picker**, which costs five seconds and settles it on their machine. Plugin-provided commands are separately namespaced as `plugin-name:command-name`.

### Team Commands vs Personal Commands

| | **Team** | **Personal** |
|---|---|---|
| **Location** | `.claude/commands/` | `~/.claude/commands/` |
| **Reach** | Everyone on the repo, committed | Every project on your machine, private |
| **On an engagement** | **Ship as a delivery artefact** | Coach developers to build their own library |

The engagement framing is the valuable part: team commands are something you *hand over*, while a personal library is something a developer carries between engagements. Both matter, and they're not substitutes.

💡 **Precedence, per the docs:** where names collide, **enterprise overrides personal, and personal overrides project**. Note that this is *not* the settings precedence from Lesson 4.1 — personal beats project here, where in settings project beats user. Don't assume one order carries across.

> **The `!` and `@` features.** The skills docs describe running a shell command inside the prompt body with `` !`command` `` — its output replaces the placeholder, so a command can inject live context such as `` !`gh pr diff` `` — and the `Bash(...)` pattern must appear in `allowed-tools`. `@` file references are mentioned but weren't confirmable in detail. Both are ⚠️ **unverified for `.claude/commands/` files specifically**, though they very likely work given the shared system. Powerful enough to be worth testing on your own repo before recommending.

### Exam Focus: Slash Command Distinctions

- **A command is just a Markdown file in a folder.** No registration, no restart, filename becomes the name.
- **`.claude/commands/` = team, committed. `~/.claude/commands/` = personal, every project.** The same shared-versus-personal split as settings files, so the same question wording gives it away.
- **Specific beats brief, always.** In every command question, the option with `$ARGUMENTS`, explicit `allowed-tools` and defined output format wins. **Brevity's "flexibility" is an illusion** — it just moves the work to invocation time, which is what the command existed to remove.
- **"If you prompt it more than twice, make it a command"** is the trigger for creating one; a repeated *team ritual* means the project directory, not someone's home directory.
- **`allowed-tools` is a scoping decision, not paperwork** — it's what stops an explain-this-function command from writing files.
- **Commands are now the older half of a merged feature.** If a question contrasts them with skills, skills add supporting files, automatic invocation and richer frontmatter.

### Check Your Understanding: Two Command Designs

**The question:** a developer on a fintech engagement drafts two versions of `/release-summary`. **A** is brief — *"Summarise what changed in this release."* **B** uses `$ARGUMENTS` for the version tag, specifies `allowed-tools: Read, Bash(git *)`, and includes structured output requirements plus audience context (release notes for a non-technical stakeholder). Which ships as the better team command?

| Option | Verdict | Why |
|---|---|---|
| A · Short and flexible | ✗ | **The flexibility is an illusion** — it pushes the cognitive work to invocation time, which defeats the purpose of building a reusable asset. Every caller reconstructs the missing context, differently. |
| **B · Specific, with arguments, tools and audience** | ✓ **Correct** | The point of a shared command is that **any developer can invoke it without rebuilding the prompt from scratch**. Tools, the `$ARGUMENTS` hook and the output format live in the command, so it runs consistently regardless of who calls it or how much context they hold at that moment. |

> **For team delivery artefacts, specificity is the goal.** Note how directly this contradicts the instinct from prompt-writing generally, where leaving room can help — a shared command is infrastructure, not a conversation.

### Scenario Simulation: Command Design at Vantage

**Setup:** Vantage Capital, a mid-size asset manager. You're setting up Claude Code for the quant engineering team two weeks before a major model release cycle. Three decisions, 6 points available.

**Decision 1 — Where it lives.** The team runs `git log --oneline -20` before every standup to review overnight changes.

| Option | Verdict | Why |
|---|---|---|
| A · `~/.claude/commands/` on the lead engineer's machine | ✗ | A team ritual living on one person's laptop — invisible to everyone else and gone when they're on leave. |
| **B · `.claude/commands/` in the repo, committed** | ✓ **Strong call** | **Any repeated team ritual belongs in the project repo.** Every developer gets it on pull, and it travels with the codebase. |
| C · Leave it as a manual prompt — commands are for complex tasks | ✗ | Frequency justifies a command, not complexity. A one-line prompt run daily by eight people is a better candidate than a complex one run twice a year. |

**Decision 2 — Sharpen the command.** A senior quant drafts *"Explain this function."* and wants to ship it.

| Option | Verdict | Why |
|---|---|---|
| A · Ship as-is; brevity keeps it flexible | ✗ | Same illusion as the previous question. |
| **B · Add `$ARGUMENTS`, set `allowed-tools: Read`, specify the audience** | ✓ **Strong call** | Three fixes doing three different jobs: **`$ARGUMENTS` makes it reusable, `allowed-tools` prevents unnecessary file writes, and the audience context** (a quant analyst unfamiliar with this module) **calibrates the output every time**. |
| C · Add `$ARGUMENTS` only | ✗ *(defensible)* | A genuine improvement and the single highest-value change — but it leaves the command able to write files, and the explanation pitched at nobody in particular. |

**Decision 3 — Personal or shared.** A developer wants a command to format her notes in a style she uses.

| Option | Verdict | Why |
|---|---|---|
| A · `.claude/commands/` in the team repo | ✗ | Everyone's picker gets an entry nobody else will use — the command-catalogue version of committing personal settings. |
| **B · `~/.claude/commands/` on her machine** | ✓ **Strong call** | Personal preferences belong at user level: **available to her in every project, invisible to everyone else.** |
| C · It shouldn't be a command at all | ✗ | It's a repeated prompt — precisely what commands are for. Only the location was in question. |

**The debrief — 6/6.** Knowing when to share, when to keep personal, and how to write a command that runs without thinking. **The same ownership question that governs settings governs commands.**

### Course Artefact: The Slash Command Catalogue Entry

Lesson 4.4's contribution to the CLAUDE.md + Slash Command Catalogue:

1. **Write the command** as a `.md` file in `.claude/commands/` of the sample repo, using the frontmatter template above.
2. **Confirm it appears** in the picker by typing `/` in a session on that repo. *(This is also where you settle the namespacing question if you nested it.)*
3. **Add a one-line catalogue entry**: command name, what it does, and which roles it's most useful for. **This is the artefact you hand the client at engagement close** — the catalogue, not just the commands.

> **Why this is worth the effort:** custom commands *"encode institutional knowledge into the toolchain itself, so the best way to use Claude doesn't depend on whoever first figured it out."* That's the strongest argument for the whole lesson, and it's the line to use with a client sponsor.

---

## Lesson 4.5: Output Styles Change How Claude Talks

*Lesson 5 of 5 · Configuration and Customisation*

**This lesson checked out completely** — every claim in it, including the ones that looked most suspect, matched the documentation. What follows is the course's material plus the details it leaves out.

### Two Different Levers: Knowledge vs Communication

> **CLAUDE.md is what Claude *knows*. Output styles are how Claude *communicates*.**

Both shape a session; they operate on different things. CLAUDE.md carries project memory — architecture, conventions, build commands, team standards. Output styles change tone and format, not knowledge: how much explanation is added, whether Claude executes proactively or waits, whether it leaves markers for the developer to fill in.

A team can and often should have both: a CLAUDE.md encoding project context, and an output style matching how that team wants to work.

⚠️ **Fact-check — a mechanical detail the course gets slightly wrong.** It says CLAUDE.md *"is injected into the system prompt once, at session start"*. The docs draw the distinction more sharply: **output styles modify the system prompt; CLAUDE.md is added as a user message *after* the system prompt.** The practical framing (both loaded once at session start) is fine, but if an exam question turns on *where* each one lands, they are not in the same place. This is also why an output style can override Claude's built-in engineering persona and CLAUDE.md cannot.

### The Session-Start Constraint

> *"Output style is part of the system prompt, which Claude Code reads once at session start. Changes take effect after `/clear` or a new session."*

✅ Confirmed as the course states it, and consistent with what [Lesson 4.1](#two-settings-the-course-places-loosely) established for `model` and `outputStyle`.

💡 **And there's no longer a mid-session escape hatch.** The standalone **`/output-style` command was deprecated in v2.1.73 and removed in v2.1.91** — use `/config` or edit the setting directly. If a client is on older documentation or a colleague remembers the command, that's why it's gone. Unlike `model`, which has `/model` as its live switch, output style has no equivalent.

### The Built-In Styles

**Four built-in styles, all four real** — set via `/config` in-session, or by setting `"outputStyle": "Explanatory"` in any settings file at the appropriate scope.

| Style | What it does | When it fits |
|---|---|---|
| **Default** | *"Designed to help you complete software engineering tasks efficiently."* No added commentary | Most teams, most of the time. **Leave it here unless there's a specific reason not to** |
| **Explanatory** | Adds educational **"Insights"** between tasks, explaining implementation choices and codebase patterns | **Adoption phase**, when engineers need to understand what Claude is doing rather than just accept it |
| **Proactive** | *"Executes immediately, makes reasonable assumptions instead of pausing for routine decisions, and prefers action over planning"* | When you want autonomy without changing permission posture |
| **Learning** | Collaborative: shares Insights **and asks you to contribute small strategic pieces**, adding **`TODO(human)`** markers in the code | Building genuine capability, not just throughput |

✅ **The exact strings check out** — "Insights" and `TODO(human)` are both documented verbatim, so they're safe to recognise as identifiers in an exam question.

🚨 **The most useful distinction in the lesson: Proactive is an output style, not a permission mode.** The docs are explicit that it is *"stronger autonomous-execution guidance than auto mode applies, and it works without changing your permission mode, so you still see permission prompts before tools run."* So Proactive changes how Claude *decides*; permission modes change what Claude may *do* without asking. A question that offers Proactive as a way to reduce permission prompts is offering the wrong lever — that's `defaultMode` from [Lesson 4.3](#what-deliberately-isnt-in-the-shared-file).

💡 **`/config` saves your selection to `.claude/settings.local.json`** — confirmed, and worth noticing: pick a style from the menu and you've written to your *personal* project file, not the shared one. To set a style for the whole team, edit `.claude/settings.json` directly.

### Custom Output Styles

A custom style is a Markdown file with YAML frontmatter, saved at one of three levels:

| Scope | Location |
|---|---|
| User | `~/.claude/output-styles` |
| Project | `.claude/output-styles` |
| Managed policy | `.claude/output-styles` inside the managed settings directory |

**Frontmatter fields:** `name` (defaults to the file name), `description` (shown in the `/config` picker), `keep-coding-instructions`, and the plugin-only `force-for-plugin`. Plugins can also ship styles in an `output-styles/` directory.

Three patterns that recur on engagements, **all using `keep-coding-instructions: true`**:

1. **Engagement docs style** — structures all output as client-ready artefacts with headers, recommendations and next steps.
2. **Security review style** — formats every finding with severity, file path, line number and recommended fix.
3. **Onboarding mode** — adds explanatory commentary for junior developers joining mid-engagement.

💡 **Precedence, from v2.1.178:** where nested directories define a style with the same name, **the one closest to the working directory wins**.

⚠️ **Output styles apply to the main conversation only.** A subagent runs its own system prompt, so a style doesn't change how subagents respond — **with one exception: a fork inherits the parent's full system prompt.** If a client's workflow leans on subagents, an output style shapes less of the output than they'll expect. The course omits this entirely and it's the kind of thing that surfaces as "why isn't the format applying?" two weeks in.

💡 **There is a token cost.** Added instructions increase input tokens, and Explanatory and Learning produce longer responses by design. Prompt caching absorbs most of the cost after the first request, but "commentary is free" isn't quite true.

### `keep-coding-instructions`: Layer or Replace

The one field that decides what kind of artefact you're building. ✅ **All three of the course's claims about it are confirmed, including the default.**

| Value | Effect | Use for |
|---|---|---|
| **`true`** | **Layers on top.** Retains Claude's built-in engineering instructions — how to scope changes, verify work, write comments — and adds your communication format | *"Always lead with a diagram"*, client-ready artefact formatting, security-finding structure |
| **`false`** *(default)* | **Replaces the persona.** Built-in engineering instructions are removed | Claude isn't doing software engineering at all: writing assistant, data analyst, requirements formatter |

🚨 **The default is `false`, so omitting the flag strips the engineering context entirely.** This is the trap in the whole lesson. A well-meaning custom style that only adds a formatting preference will, if you forget the flag, quietly remove everything Claude knows about how to scope and verify code changes. **If your style is about presentation, you almost certainly want `true`** — and you have to say so explicitly.

### Exam Focus: Output Style Distinctions

- **CLAUDE.md = knowledge. Output styles = communication.** The first line of any question here. Format and tone → output style; project facts → CLAUDE.md.
- **Style is read once at session start.** Changes need `/clear` or a new session, and `/output-style` no longer exists.
- **Proactive is a style, not a permission mode** — it still shows permission prompts. Reducing prompts is `defaultMode`'s job.
- **Explanatory → "Insights". Learning → `TODO(human)`.** Recognise both strings.
- **Match the style to the engagement phase:** Explanatory for adoption, Default for the productivity push. **Most production teams end up back on Default** once past adoption.
- **`keep-coding-instructions: true` for a formatting layer; the default `false` wipes the engineering persona.** Persistent, team-wide formatting = a custom output style in the project repo, *not* CLAUDE.md and *not* per-prompt instructions.

### Scenario Simulation: The Hartfield Activation

**Setup:** a three-day Claude Code activation at Hartfield Engineering. Three decisions, 6 points available. *(This is the one scenario in the package where the course's own worked example scores 4/6 — the optimal path is marked below.)*

**Decision 1 — Day 1.** The engineers are comfortable with code but keep interrupting to ask *why* Claude made specific architecture choices, and the questions are slowing the session.

| Option | Verdict | Why |
|---|---|---|
| **A · Explanatory** | ✓ **Strong call** | Claude adds Insights automatically, **answering the questions before they're asked** — which is exactly the friction being described. The cleaner fit. |
| B · Learning | ✗ *(defensible, +1)* | Directionally right — it does add explanations — but the `TODO(human)` markers **create delivery friction on a day-one activation focused on momentum**. Right instinct, wrong intensity. |
| C · Default | ✗ | Leaves the interruptions exactly where they are. |

**Decision 2 — Day 3.** Two days in, the team has real confidence and you're pushing toward the deliverable. The commentary that helped on Day 1 is now overhead.

| Option | Verdict | Why |
|---|---|---|
| **A · Switch to Default** | ✓ **Strong call** | Clean engineering mode, full speed, for a team that already trusts Claude. **The safest and cleanest move on handoff day.** |
| B · Switch to Proactive | ✗ *(defensible, +1)* | Reasonable but over-rotated: **on handoff day, more autonomy means more consequential actions taken on assumptions.** Speed isn't the constraint — confidence in the deliverable is. |
| C · Keep Explanatory | ✗ | Keeps paying for commentary the team has stopped needing. |

**Decision 3 — Engagement close.** The tech lead wants Claude to always produce output in their internal documentation format — structured headers, recommendations, next-step bullets — persisting for the whole team.

| Option | Verdict | Why |
|---|---|---|
| **A · Custom output style with `keep-coding-instructions: true`** | ✓ **Strong call** | **Persists across sessions, applies to the whole team via the project repo, and keeps every engineering instruction intact.** The right tool, and the flag is what makes it additive rather than destructive. |
| B · Put the format spec in CLAUDE.md | ✗ | Wrong lever — that's knowledge, not communication. It would also be *guidance* rather than a system-prompt change, so adherence would be weaker. |
| C · Train the team to include the format in every prompt | ✗ | Re-typing a spec every session is the exact problem this course exists to eliminate. |

**The optimal path is 1A, 2A, 3A — 6/6.** Read the phase, then pick the lever: **Explanatory while they're learning, Default once they're not, and a custom style when the requirement is durable and team-wide.**

### Course Artefact: The Complete Configuration Deliverable

Lesson 4.5 adds the final piece to the artefact built across the course:

1. **Choose the style for the engagement context.** Adoption-phase activation with engineers new to Claude Code → **Explanatory**. Productivity-focused team that already trusts Claude → leave it **Default**.
2. **If the client needs a custom format** — client-ready docs, security findings, onboarding mode — write a style file into `.claude/output-styles/`. **Include `keep-coding-instructions: true`** unless the use case is genuinely non-engineering.
3. **Review the complete set**: scope decision map (4.1), CLAUDE.md (4.2), `settings.json` with permission rules (4.3), slash command with frontmatter and `$ARGUMENTS` (4.4), output style (4.5). **That's the configuration deliverable you hand over at engagement close.**

> **Practice exercise:** author a CLAUDE.md and one custom slash command for a sample repo. The CLAUDE.md should carry project context, coding standards and at least one workflow instruction. The command should handle something you'd otherwise type more than twice — give it a description, scope its allowed tools, and drop it into `.claude/commands/`.

---

## Course Wrap-Up: Configuration and Customisation

Five lessons, one deliverable. The through-line is that **configuration is where engagement quality is decided, not deployment** — a well-scoped CLAUDE.md, a clear `settings.json`, a handful of reusable commands and the right output style are the difference between an activation that sticks and one that needs constant hand-holding.

**The five artefacts, and the question each one answers:**

| Lesson | Artefact | The question it settles |
|---|---|---|
| 4.1 | Scope decision map | *Who owns this setting, and can they override it?* |
| 4.2 | Repo-level CLAUDE.md | *What does Claude need to know in every session?* |
| 4.3 | `settings.json` with permission rules | *What may Claude do without asking, and what may it never do?* |
| 4.4 | Slash command + catalogue | *What do we type more than twice?* |
| 4.5 | Output style | *How should Claude communicate with this team, at this phase?* |

**The single idea worth carrying out of the course:** every one of these is an *ownership* question before it's a technical one. Managed for what must hold, project for what the team agreed, local and user for what belongs to the individual. Get the ownership right and the file follows.

**What was most worth fact-checking:** the course is accurate on the concepts and drifts on the specifics — file locations (Windows paths throughout), which file holds MCP servers, and the scope of a model preference. **Answer the exam with the course's framing; check the paths before you type them on a client's machine.** Every divergence is indexed in the [hub's register](./Anthropic%20Developer%20and%20Architecture%20Package.md#where-the-course-material-diverges-from-current-docs).

---
