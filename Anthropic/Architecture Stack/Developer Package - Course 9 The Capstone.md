# Developer Package — Course 9: The Capstone

*Course 9 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 11 August 2026

---

## Table of Contents

- [Lesson 9.1: Day 3 — Environment Setup and the First Refactor](#lesson-91-day-3--environment-setup-and-the-first-refactor)
  - [Where You Are](#where-you-are)
  - [The Four Setup Decisions](#the-four-setup-decisions)
  - [Two Setup Choices That Collide](#two-setup-choices-that-collide)
  - [The Four CLAUDE.md Fields](#the-four-claudemd-fields)
  - [Parallel Orchestration on Day 3](#parallel-orchestration-on-day-3)
  - [Scenario: Scoping the Three-Module Refactor](#scenario-scoping-the-three-module-refactor)
  - [What Lesson 9.1 Leaves Out](#what-lesson-91-leaves-out)
  - [Exam Focus: Capstone Setup Distinctions](#exam-focus-capstone-setup-distinctions)
- [Lesson 9.2: Day 8 — Test Generation and Reading the Signal](#lesson-92-day-8--test-generation-and-reading-the-signal)
  - [Where You Are](#where-you-are-1)
  - ["Bash Mode" Is Not the Feature Being Described](#bash-mode-is-not-the-feature-being-described)
  - [The Test Generation Exercise](#the-test-generation-exercise)
  - [Four Numbers Before Day 8 Ends](#four-numbers-before-day-8-ends)
  - [Iterating vs Looping](#iterating-vs-looping)
  - [Scenario: The Developer Who Has Been Stuck 45 Minutes](#scenario-the-developer-who-has-been-stuck-45-minutes)
  - [What Lesson 9.2 Leaves Out](#what-lesson-92-leaves-out)
  - [Exam Focus: Day 8 Distinctions](#exam-focus-day-8-distinctions)
- [Lesson 9.3: Day 14 — CI/CD via GitHub Actions](#lesson-93-day-14--cicd-via-github-actions)
  - [Where You Are](#where-you-are-2)
  - [The Four Pipeline Steps](#the-four-pipeline-steps)
  - [The Official Action the Lesson Never Mentions](#the-official-action-the-lesson-never-mentions)
  - [Auth in CI: Four Decisions](#auth-in-ci-four-decisions)
  - [The Secret You Can Avoid Storing](#the-secret-you-can-avoid-storing)
  - [The Proxy Failure](#the-proxy-failure)
  - [Where the Gateway URL Actually Lives](#where-the-gateway-url-actually-lives)
  - [Scenario: The First CI Run Fails](#scenario-the-first-ci-run-fails)
  - [What Lesson 9.3 Leaves Out](#what-lesson-93-leaves-out)
  - [Exam Focus: CI/CD Distinctions](#exam-focus-cicd-distinctions)
- [Lesson 9.4: Weeks 3–4 — Troubleshooting and Handoff](#lesson-94-weeks-34--troubleshooting-and-handoff)
  - [Where You Are](#where-you-are-3)
  - [The Four Late-Stage Failure Modes](#the-four-late-stage-failure-modes)
  - [Pipeline Variability: The Levers the Lesson Omits](#pipeline-variability-the-levers-the-lesson-omits)
  - [The Champion Readiness Bar](#the-champion-readiness-bar)
  - [Scenario: The Suggestions That Feel "Off"](#scenario-the-suggestions-that-feel-off)
  - [The Course Artefact: Technical Activation Plan](#the-course-artefact-technical-activation-plan)
  - [The Scorecard Changed, and Nobody Said So](#the-scorecard-changed-and-nobody-said-so)
  - [What Lesson 9.4 Leaves Out](#what-lesson-94-leaves-out)
  - [Exam Focus: Late-Stage and Handoff Distinctions](#exam-focus-late-stage-and-handoff-distinctions)
- [Course 9 Wrap-Up](#course-9-wrap-up)

---

## Lesson 9.1: Day 3 — Environment Setup and the First Refactor

**Objective:** set up a client project for a multi-file refactor, write a CLAUDE.md that holds across the engagement, and make the parallel orchestration call with a clear rationale.

> *The first real task starts with what you put in place before it.*

### Where You Are

Day 3 of a 30-day activation — [Lesson 8.7's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#five-phases-and-their-exit-conditions) phase 2, the onboarding sprint, on the day the first office hours session lands. The cohort is in place and installation went cleanly, *"which means the pre-kickoff checklist did its job."*

The lesson's framing is the part worth keeping:

> *"What the team learns from the first exercise depends less on the task itself and more on what you put in place before they run a single command… any of these will shape the first session in ways that are harder to undo once the team has formed habits around them."*

That is [Course 8's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md) *everything decisive happens before Day 1* rule applied at a smaller scale — and it connects directly to [Lesson 8.4's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-stage-progression) adoption curve. Week 1 is stage 1, supervised use, where developers are calibrating trust. Habits formed in the first session are the ones that either carry a team to stage 3 or plateau it at stage 2. **The scaffold is the intervention.**

### The Four Setup Decisions

| # | Decision | The rule |
|---|---|---|
| **1** | **Confirm which config scope is active** | *"Managed settings sit at the top and can't be overridden by anything below them."* For a pilot you want **project scope** doing the work — team settings apply, individuals can still adjust their own. **If `managed-settings.json` is already deployed, check it isn't quietly overriding what you're about to configure** |
| **2** | **Write the project CLAUDE.md** | *"Write what you'd otherwise re-explain every time."* **Specific beats general**: *"don't modify files in `/billing/legacy/`"* is useful; *"be careful with legacy code"* is not |
| **3** | **Set the permissions model** | **Deny evaluates first, then ask, then allow.** Put file writes in **ask** mode — *"not because you don't trust the tool, but because visible confirmation builds the team's confidence."* Lock down out-of-scope directories |
| **4** | **Choose the output style** | **Default** for efficient Day 3 iteration; **Explanatory** adds an insights section per output if the team will review changes together. *"Set it explicitly"* |

✅ **Decision 3's evaluation order is confirmed verbatim**: *"rules are evaluated in order: deny, then ask, then allow. The first match in that order determines the outcome."* Two enrichments the lesson omits and a client will eventually hit:

- **Specificity does not change the order.** *"A broad deny rule like `Bash(aws *)` blocks every matching call, including calls that also match a narrower allow rule."* **A deny rule cannot carry allowlist exceptions** — a genuinely common expectation, and the reason a "deny everything except X" config silently blocks X too.
- **The same precedence holds between ask and allow** — a matching ask rule prompts even when a more specific allow rule also matches. So the Day 3 *"file writes in ask mode"* choice cannot be selectively relaxed with narrower allow rules; you would have to narrow the ask rule itself.

⚠️ **"Four places Claude reads config" is the four-level simplification again.** There are **five** scopes — managed → CLI flags → **local** → project → user — as [Lesson 4.1](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md#precedence-managed-wins-user-is-the-last-resort) teaches correctly and [Lesson 2.2](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#configuration-config-and-the-settings-hierarchy) got wrong. The Capstone reverts to the four-level version. It matters here more than usual, because the missing scope is `settings.local.json` — and that is exactly where Decision 4 lands (see below).

💡 **Decision 1's warning is the most practically valuable line in the setup list.** Checking that managed settings aren't silently overriding your project configuration is precisely the failure that produces *"I configured it and it isn't working"* on Day 3, in front of the cohort. `/status` shows which managed settings source is active — [Lesson 7.1's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#step-4-verify-developer-authentication) verification command earning its place a second time. Run it before the session, not during it.

### Two Setup Choices That Collide

🚨 **Decision 4 and the parallel orchestration plan work against each other, and the lesson recommends both.**

> *"Output styles apply to the main conversation only: **a subagent runs its own system prompt**, so styles don't change how subagents respond."* — current docs

The lesson suggests **Explanatory** so the team can *"understand what Claude decided and why"*, then builds the exercise on **subagents**, each refactoring a module. **The insights will not appear for the refactoring work** — the subagents produce it, and they don't inherit the style. What the team sees explained is the orchestrator's coordination, which is the least interesting part of the session.

If the goal is a team that understands the implementation choices, the options are to run the first exercise **in the main conversation** and demonstrate parallel orchestration separately, or to keep **Default** and get the explanation from the code review rather than the tool. Choosing Explanatory *and* subagents gets you the token cost of the style with none of its benefit. *(A `fork` is the documented exception — it inherits the parent's full system prompt — but that is not the orchestrator-plus-subagents pattern the lesson describes.)*

🚨 **A second, quieter collision: `/config` writes the output style to the wrong scope for a team exercise.** The documented behaviour is *"your selection is saved to `.claude/settings.local.json` at the local project level"* — **local scope, gitignored, one developer**. Decision 1 says you want **project** scope doing the work for a pilot. So a consultant who follows Decision 1 and then sets the style via `/config` has configured it for exactly one machine: their own. To give the whole cohort the same style, set `outputStyle` by hand in `.claude/settings.json` and commit it.

⚠️ **And the style won't take effect in the session where it's set.** *"Output style is part of the system prompt, which Claude Code reads once at session start. Changes take effect after `/clear` or a new session."* On Day 3, in front of the team, changing the style mid-demo does nothing visible — which reads as the tool not working. Set it before the session opens.

**Two omissions from Decision 4's menu.** There are **four** built-in styles, not two:

| Style | Behaviour |
|---|---|
| **Default** | The standard software-engineering system prompt |
| **Proactive** | *"Claude executes immediately, makes reasonable assumptions instead of pausing for routine decisions, and prefers action over planning"* — stronger autonomous-execution guidance than `auto` mode, and it works **without changing the permission mode**, so permission prompts still fire |
| **Explanatory** | Educational *"Insights"* between tasks, on implementation choices and codebase patterns |
| **Learning** | Collaborative learn-by-doing — Claude adds `TODO(human)` markers for you to implement |

**Learning is arguably the better Day 3 choice than Explanatory** for a cohort at stage 1 of the adoption curve, and the lesson doesn't mention it. Explanatory produces a developer who reads explanations; Learning produces one who writes code alongside Claude, which is closer to the calibration [Lesson 8.4](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#two-dynamics-unique-to-ai-rollouts) says Week 1 is actually for. Both cost more output tokens than Default *"by design"*.

**Proactive is worth knowing for a different reason** — it is the style most likely to be mistaken for a permission setting. It changes how willing Claude is to act without pausing; it does **not** change what Claude is allowed to do. A client asking to "make it less cautious" may mean either, and the answers live in different files.

### The Four CLAUDE.md Fields

> *"A CLAUDE.md that's set up well becomes invisible: it just works. One that's too vague or too thin becomes a tax on every session."*

| # | Field | Contents |
|---|---|---|
| **01** | **Architecture constraints** | What Claude shouldn't change — import patterns, file structure, folder ownership. **If modules are team-owned, say so explicitly.** *"Vague guidance gets ignored"* |
| **02** | **Testing framework** | How tests are written and run, what a passing suite looks like. **Name known flaky tests here** — *"otherwise Claude will chase failures that were already there before it touched anything"* |
| **03** | **Code conventions** | Naming, formatting, linting. *"We use camelCase for variables, PascalCase for components"* beats *"follow standard conventions"* |
| **04** | **Off-limits paths** | Files and directories out of scope. **Give the reason where you can** — *"it helps the team understand the boundary, not just follow it"* |

**Field 02's flaky-test instruction is the one that decides the scenario below**, and it is the most operationally specific advice in the lesson. An agent that cannot distinguish a pre-existing failure from one it introduced will either chase the pre-existing failure or, worse, "fix" it by changing code that was correct. Naming the flaky tests converts an unbounded debugging loop into a known exclusion.

⚠️ **Field 04 is guidance, and a deny rule is enforcement — don't let a client conflate them.** This is [Course 4's](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md) enforcement-layer rule, and current docs state it plainly: *"permission rules are enforced by Claude Code, not by the model. Instructions in your prompt or `CLAUDE.md` shape what Claude tries to do, but they don't change what Claude Code allows."* So *"don't modify files in `/billing/legacy/`"* in CLAUDE.md is a strong hint; `"deny": ["Edit(./billing/legacy/**)"]` is a boundary. **On a Day 3 refactor you want both** — the CLAUDE.md line so Claude doesn't try, the deny rule so it cannot. Decision 3's *"lock down any directories that are out of scope"* is the enforcement half, and the lesson never connects the two explicitly.

💡 **Field 04's "give the reason" is better advice than it looks.** A rule with a reason survives the codebase changing; a bare prohibition becomes cargo cult the moment the original constraint lifts, and nobody remembers whether it still applies. It also makes the file reviewable — a teammate can tell whether a constraint is still true.

### Parallel Orchestration on Day 3

> *"When the refactor spans independent modules, running them sequentially is leaving time on the table, and the client team will notice."*

The pattern is the one from [Lesson 5.7's](./Developer%20Package%20-%20Course%205%20Extensibility.md#two-patterns-commonly-confused) three-agent security audit: an orchestrator spawns subagents, each works an isolated module, results feed back up.

> **The line to keep:** *the orchestrator doesn't refactor. It coordinates. Each subagent sees only its module.*

**The property doing the work is context isolation** — each subagent sees only what it needs, so a failure in one module doesn't cascade into the others and the orchestrator stays clean.

⚠️ **Be precise about what isolation buys, because the scenario turns on it.** Context isolation prevents **cascade**; it does not confer **correctness**. An isolated subagent working an unverifiable module produces an unverifiable result — cleanly, without contaminating its siblings. Reading isolation as a safety guarantee is exactly the mistake that makes "run all three in parallel" look responsible.

💡 **The lesson is right that this is worth naming aloud with the client team**, and the reason is adoption rather than throughput: *"it's one of the things that shifts how they think about scale."* A developer who has seen an orchestrator coordinate three subagents has seen stage 3 of the [adoption curve](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-stage-progression) demonstrated on Day 3. That is a plateau-prevention move disguised as a productivity one — and per [Lesson 8.4](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#when-to-intervene) the plateau is a **delegation-pattern** problem, so showing a delegation pattern early is the highest-leverage thing you can do in week 1.

### Scenario: Scoping the Three-Module Refactor

> **The client repo has three modules:** authentication, API layer, and a **legacy billing module with a known unstable test suite**. The team wants to run the refactor across all three in parallel to save time.
>
> **A** — all three in parallel · **B** — auth and API in parallel, hold billing · **C** — all three sequentially · **D** — start with billing, fix the tests, then run everything in parallel

⏳ **The notes carry no verdict or feedback for this scenario** — the options arrived without the course's answer. The reasoning below is **derived from the lesson's own material**, not from the course, and should be checked against the feedback when it arrives.

**The answer that follows from the lesson is B**, and the deciding evidence is in the lesson itself: CLAUDE.md field 02 says name known flaky tests *"otherwise Claude will chase failures that were already there before it touched anything."* The billing module's test suite is described as **known unstable**. That is not a parallelism problem — it is a **verification** problem. A refactor whose test suite cannot distinguish a pre-existing failure from a newly introduced one produces output nobody can sign off, no matter how it was executed.

| Option | Assessment |
|---|---|
| **A** · all three parallel | Maximum throughput and an unverifiable third of the result. Tempting because context isolation *sounds* like a safety property — it prevents the billing failures cascading into auth and API, which is real, but does nothing about whether the billing output is correct. **On Day 3 the deliverable is the team's confidence**, and one module nobody can validate undermines the two that worked |
| **B** · auth and API parallel, billing held | ✓ **The call.** Preserves the parallel demonstration on the two modules where it's safe, isolates the risky one for human review first. Consistent with Decision 3's *"lock down any directories that are out of scope"* — and note the lesson's own CLAUDE.md example is literally *"don't modify files in `/billing/legacy/`"*, so the setup section has already excluded this module |
| **C** · all three sequentially | Throws away the orchestration demonstration that is half the lesson's point, and **doesn't address the actual risk** — sequential execution does not make an unstable test suite readable. Slower, and still unverifiable on billing |
| **D** · start with billing | Superficially the most rigorous and the worst fit for Day 3. **Stabilising a legacy test suite is unbounded work**, and taking it on expands the exercise's scope on day three of a thirty-day pilot — precisely what [Lesson 8.2's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-scoping-decisions) *lock the scope before Day 1* rule forbids. Log it for Phase 2 |

**The distractor structure is worth seeing.** Each wrong option is right about something: A is right that parallelism is available, C is right that Day 3 should be low-risk, D is right that the test suite is the underlying problem. **B is the only one that separates the two questions** — *what can we parallelise* and *what can we verify* — and answers them independently. That separation is the actual skill being tested.

### What Lesson 9.1 Leaves Out

**How the off-limits path gets enforced.** Field 04 and Decision 3 are the guidance and enforcement halves of the same boundary, and the lesson never links them. A Day 3 setup should carry both a CLAUDE.md line and a `permissions.deny` rule for the same directory.

**Anything about hooks.** [Course 5](./Developer%20Package%20-%20Course%205%20Extensibility.md) established hooks as the enforcement layer, and a PreToolUse hook is the documented way to block edits to protected files with logic a glob can't express. For a first exercise a deny rule is the right level — but a client asking *"what stops this touching production config?"* deserves the full three-layer answer: CLAUDE.md guidance, permission rule, hook.

**Subagent configuration.** The orchestration pattern is named and never specified — no mention of where subagent definitions live, that a subagent has its own model, tools and system prompt, or that this is why output styles don't reach them. On an engagement the definitions are an artefact, and [Lesson 8.6's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-closing-artefacts) handover list would expect them catalogued alongside the commands.

**What "confirm which config scope is active" actually looks like.** `/status` shows the login method, organisation, API-key state and managed settings source; `/config` shows current settings. Neither is named.

**How the first exercise is evaluated.** This is Day 3 of a measured pilot, and nothing says whether the refactor's outcome feeds the baseline, the scorecard, or neither. It should be neither — a first exercise is calibration, and [Lesson 8.4](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#two-dynamics-unique-to-ai-rollouts) is explicit that Week 1 velocity is expected to be *worse*. Including Day 3 output in a productivity baseline would poison it in the flattering direction.

### Exam Focus: Capstone Setup Distinctions

- **Deny, then ask, then allow.** First match wins, and **specificity doesn't change the order** — a broad deny beats a narrow allow, so **a deny rule can't carry exceptions**. The same holds between ask and allow.
- **Project scope is the pilot default** — team settings apply, individuals keep their own. **Check managed settings aren't overriding you first**; nothing below managed can override it.
- **CLAUDE.md: specific beats general.** *"Don't modify `/billing/legacy/`"* over *"be careful with legacy code."* Four fields: architecture constraints, testing framework, code conventions, off-limits paths.
- **Name known flaky tests in CLAUDE.md**, or Claude chases failures that pre-date it. This is the detail the refactor scenario turns on.
- **CLAUDE.md is guidance; permission rules are enforcement.** *"Instructions in your prompt or CLAUDE.md… don't change what Claude Code allows."* An off-limits path wants both.
- **The orchestrator coordinates, it doesn't refactor. Each subagent sees only its module.** Context isolation prevents **cascade**, not incorrectness.
- **Parallelise what's independent; hold what can't be verified.** An unstable test suite is a verification problem, not a concurrency one — and fixing it first is unbounded scope on Day 3.
- 🚨 **Client-facing corrections:** there are **five** config scopes, not four (`settings.local.json` is the missing one); **four** built-in output styles, not two (**Proactive** and **Learning** are omitted); `/output-style` was **removed in v2.1.91** — use `/config` or the `outputStyle` key.
- 🚨 **Output styles don't reach subagents** — *"a subagent runs its own system prompt"* — so Explanatory plus an orchestrator pattern buys the token cost and none of the benefit. And **`/config` saves the style to `.claude/settings.local.json`**, i.e. one machine; commit `outputStyle` in `.claude/settings.json` to give the cohort the same style. **The style is read once at session start** — set it before the demo opens.

---

## Lesson 9.2: Day 8 — Test Generation and Reading the Signal

**Objective:** run a test generation exercise from the shell, read what the measurement stack is saying about the team's first week, and make the intervention call when a developer is stuck.

> *By Day 8 the data is talking. The question is whether you're listening.*

### Where You Are

Day 8 is the first [CoE touchpoint](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-weekly-rhythm) from Lesson 8.7's weekly rhythm, and the lesson's framing matches exactly: *"less configuring, more observing."*

Two things have changed since [Lesson 9.1](#lesson-91-day-3--environment-setup-and-the-first-refactor). The cohort has formed habits — *"some good, some still finding their shape"* — and the usage data now *"carries real signal rather than just noise from the install rush."* That second point is the one worth holding: **Day 1–5 data is contaminated by the install rush** and cannot be read as adoption. It is the measurement counterpart of [Lesson 8.4's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#two-dynamics-unique-to-ai-rollouts) *don't intervene on velocity in Week 1* — the same week is uninformative for both behaviour and numbers.

### "Bash Mode" Is Not the Feature Being Described

🚨 **The lesson's terminology collides with a real Claude Code feature that does something else entirely, and this one will bite in front of a client.**

In current Claude Code, **`!` at the start of the input is documented as "shell mode"** — *"run a command directly, add its output to the session, and have Claude respond to it."* That is an interactive feature: you stay in the session, a shell command runs, and its output becomes context.

What the lesson actually describes — *"working with Claude as a component in a shell pipeline"*, source in, tests out, *"the jump to a headless pipeline feels smaller"* — is **print / headless mode**, the `-p` flag from [Lesson 2.5](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#headless-mode-is-a-flag-not-a-product):

```bash
cat src/billing/invoice.py | claude -p "Generate unit tests for this module, following the testing conventions in CLAUDE.md"
```

**Say "headless mode" or "print mode" to a client team, not "bash mode."** A developer told to use bash mode will start prefixing input with `!` and get shell command execution inside an interactive session — superficially plausible, entirely the wrong exercise, and confusing to debug because both are real features. The lesson's *description* is accurate throughout; only the label is wrong.

💡 **The lesson is right that this is worth demonstrating rather than describing**, and [Lesson 2.5's](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#headless-mode-is-a-flag-not-a-product) framing is why: *headless mode is a flag, not a product*. Same binary, same authentication, same model, no human in the loop. A team that has seen `cat … | claude -p …` work interactively has already seen the CI pattern — which is exactly the bridge into [Lesson 9.3](#lesson-92-day-8--test-generation-and-reading-the-signal).

### The Test Generation Exercise

| # | Step | Detail |
|---|---|---|
| **1** | **Start in the shell** | Shifts the interaction model from conversational back-and-forth to Claude as a pipeline component. *"It tends to click when developers see it running rather than described"* |
| **2** | **Pipe the source file in** | Source in, tests out — *"the same pattern that connects to CI automation"* |
| **3** | **Review and iterate with Default output** | *"The first output is rarely the final one."* Default keeps the team *"reviewing signal rather than summaries"*; Explanatory adds insights per output if reviewing together |

**Why test generation is the right vehicle for this, and the lesson doesn't quite say it:** tests are the task where the output is **self-verifying**. You run them. That makes it the safest possible demonstration of reduced supervision — a developer can hand off more of the work precisely because the result checks itself, which is the [stage-2-to-3 transition](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-stage-progression) happening on a task where the risk is lowest. Contrast it with [Lesson 9.1's](#scenario-scoping-the-three-module-refactor) billing module, held back for exactly the opposite reason: an unstable suite means the output *cannot* self-verify.

⚠️ **Step 3 repeats [Lesson 9.1's](#two-setup-choices-that-collide) output style advice, and the same caveats apply** — four built-in styles not two, `/config` writes to `settings.local.json` rather than the shared project file, and the style is read once at session start so it must be set before the session opens. **New here:** an output style is part of the system prompt, and headless invocations get the same treatment. If the exercise is a one-off pipeline run, `--append-system-prompt` is the lighter instrument than switching the session's style.

### Four Numbers Before Day 8 Ends

The [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-scorecard-metrics) scorecard, read at Day 8:

| # | Metric | Target | The Day 8 read |
|---|---|---|---|
| **01** | **Adoption signal — DAU** | 60% of cohort by Week 3 | **Below 40% at Day 8 is an early warning.** Check whether the friction is the tool, the workflow, or just slow starts |
| **02** | **Engagement depth — sessions/user/day** | 2–3 | **Below 1.5** means developers are opening Claude Code but not building it into their workflow. *"Pair with `active_time.total` from the OTel stream"* |
| **03** | **Stickiness — Week 2 retention** | 80%+ | Drop-off after Week 1 *"often reflects novelty wearing off, not a product failure"*. **Below 80% at Week 2 predicts churn at expansion** |
| **04** | **Business case anchor — cost/developer** | Tracked weekly | Cost spikes without matching productivity gains are worth investigating early. *"This is what the sponsor asks about first — set up the tracking before they ask"* |

✅ **`active_time.total` is correct, and this lesson is the only place in the whole track that names it.** `claude_code.active_time.total` is a documented OTel metric in **seconds**: *"actual time spent actively using Claude Code, **excluding idle time**"*, incremented both during user interaction and during CLI processing. [Lesson 8.3](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-category-metrics-framework) listed *"hours in tool"* under the dashboard, where it does not exist; **9.2 gets the source right**.

💡 **The pairing in metric 02 is better than the lesson explains.** Sessions counts *how often*; active time measures *how long*, idle excluded. The two together separate three different situations that a session count alone conflates:

| Sessions | Active time | Reading |
|---|---|---|
| Low | Low | Genuine non-adoption |
| Low | **High** | Deep, sustained use in few sittings — **healthy**, and would look like failure on sessions alone |
| **High** | Low | Repeated brief openings — the tool is being *touched*, not used |

That third row is [Lesson 8.4's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#two-dynamics-unique-to-ai-rollouts) plateau in numeric form, and it is invisible to the four-metric scorecard on its own. The `type` attribute sharpens it further: `type="user"` is the developer typing and reading, `type="cli"` is Claude working. **A rising cli-to-user ratio is the delegation curve made measurable.**

⚠️ **Metric 01's threshold moves between lessons.** 9.2 makes *"below 40%"* an early warning **at Day 8**; [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-scorecard-metrics) frames *"DAU below 40% at Week 4 is a change-management problem, not a product problem."* Both can hold — one is a warning, the other a diagnosis — but note the target is *60% by Week 3*, so **40% at Day 8 is not yet a miss against any stated target**. Treat it as a prompt to investigate, and be careful not to present it to a sponsor as underperformance against plan.

**Metric 04's real advice is political, not technical:** *set up the tracking before the sponsor asks, not after.* Cost is the first question because it is the only number the sponsor already has independent access to. Arriving with it unprompted is the difference between a consultant who is managing the engagement and one who is responding to it — and [Lesson 7.6](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md) supplies the caveat to attach: the OTel figure is an **estimate**, never the invoice.

### Iterating vs Looping

> *"The distinction that matters isn't how long someone has been stuck. It's whether they're iterating or looping."*

| | **Still in the progression** | **Time to step in** |
|---|---|---|
| **Signature** | Each attempt moves somewhere different | The same attempt, repeated without change |
| **What's happening** | Working through a hard task; output isn't right yet but each iteration explores a different part of the problem | Same prompt structure, same failure mode, **no meaningful variation in approach** |
| **Diagnosis** | The curve working as expected. *"Stepping in now interrupts learning that's actually happening"* | The task may be outside what Claude Code does well at their stage, **or the CLAUDE.md is missing context** |
| **Action** | **Wait** | **Assess the scope, then intervene** |

**This is the sharpest formulation of an idea the track has been circling.** [Lesson 8.4's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#when-to-intervene) test — *Claude Code problem or workflow design problem* — tells you **what** the intervention is. This one tells you **whether** to intervene at all, and it is the prior question. The two compose: looping means act; then technical-versus-workflow decides how.

**Duration is explicitly rejected as the trigger, and that is the examinable part.** *"Not how long someone has been stuck"* — a developer forty minutes into genuinely varied attempts is learning; one who has run the same prompt shape three times in ten minutes is not. The observable is **variation across attempts**, not elapsed time, and it means the diagnosis requires watching *what* they tried, not *how long* they have been trying.

💡 **Note which of the two causes is fixable by you.** *"The task is outside what Claude Code does well at their current stage"* is a scoping answer — reframe the task or hand it back. *"The CLAUDE.md is missing context"* is a configuration answer, and it is the one that scales: a gap that made one developer loop will make the next one loop too. Fixing the file fixes it for the cohort, which is why [Lesson 9.1's](#the-four-claudemd-fields) *"write what you'd otherwise re-explain"* is the same instruction viewed from the other end.

### Scenario: The Developer Who Has Been Stuck 45 Minutes

> Day 8, mid-afternoon. A developer has spent **45 minutes** on the same test generation task. The tests are **syntactically valid but keep targeting the wrong behaviour**. They have asked Claude to fix the approach three times; **each response changes the structure but not the underlying problem**.

| Option | Verdict |
|---|---|
| **A** · Let them keep going — 45 minutes isn't long enough to call it stuck | ✗ Applies the **duration** test the lesson explicitly rejects |
| **B** · **Step in and assess the scope** | ✓ **Correct.** *"Three attempts with the same failure mode is looping, not iterating"* |
| **C** · Pull the OTel data first | ✗ *(defensible)* *"Isn't wrong in principle, but the OTel data won't tell you what's happening in this specific session. That takes a conversation"* |
| **D** · Ask the client champion to handle it | ✗ Not the champion's role on Day 8 |

**The key qualifier is in the feedback, not the option text:** *"'step in' means **assess, not fix**."* Two questions, in order — is the task itself outside what Claude Code handles well at this stage, and is the CLAUDE.md missing something that would help Claude understand the codebase? *"Find that out before you do anything else."* A consultant who steps in and solves the task has produced one working test file and taught nothing; the developer is in the same position tomorrow.

**The symptom is diagnostic and the lesson doesn't unpack it.** *Syntactically valid but targeting the wrong behaviour* is precisely the signature of **missing project context** rather than a prompting failure. Claude can see the code; it cannot see what the code is *for*. That is [Lesson 9.1's](#the-four-claudemd-fields) CLAUDE.md field 02 — how tests are written, what a passing suite looks like — and possibly field 01, architecture constraints. If the prompting were the problem, you would expect malformed or off-target *output*, not well-formed tests of the wrong thing.

**Option C is the most instructive wrong answer, because it is the mistake of an analytically-minded consultant.** Reaching for data before a conversation is defensible on Day 30 and wrong on Day 8: telemetry is population-level and this is a single session. It is the same error as [Lesson 8.4's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#simulation-the-helios-software-day-16) *"increase check-in frequency"* — **measurement substituted for intervention**. The track has now made this point three times, which is a fair indication of how often it happens.

**Option D is worth taking seriously rather than dismissing**, because the champion *does* eventually own this. [Lesson 8.7's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-weekly-rhythm) office hours progression has the consultant leading session 1 and the champion co-facilitating from session 2. On **Day 8** the handoff has barely begun — and per [8.7](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#five-phases-and-their-exit-conditions) the champion candidate isn't formally identified until week three. Handing a live coaching moment to someone who hasn't been briefed is not delegation, it's abdication. The same option would be *right* at Day 22.

### What Lesson 9.2 Leaves Out

**How to capture the fix.** If the loop is caused by a missing CLAUDE.md field, the fix is an edit to a shared file — and per [Lesson 8.6](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#lesson-86-the-six-failure-modes) an unmaintained CLAUDE.md is a named failure mode. The intervention should end with a commit, not a conversation, and ideally with the developer making it. [Lesson 8.4's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#when-to-intervene) week-1 *"first CLAUDE.md commit"* is the habit this moment is meant to exercise.

**Whether one developer looping is a cohort signal.** The scenario is framed as individual coaching. If the CLAUDE.md gap is real, everyone hits it — so the follow-up question is whether other developers have quietly worked around the same gap without flagging it. That turns one conversation into an agenda item for the Day 8 CoE touchpoint.

**What "outside what Claude Code does well at their current stage" actually covers.** The phrase is doing a lot of work with no examples. Reasonable candidates: tasks requiring context that isn't in the repository, tasks whose correctness criteria are tacit, and tasks where the developer cannot themselves specify what right looks like — which is the real issue in this scenario.

**Any guidance on the exercise's headless flags.** Test generation piped through `-p` is the setup for [Lesson 9.3's](#lesson-92-day-8--test-generation-and-reading-the-signal) CI conversation, but nothing here mentions `--output-format`, `--allowedTools` or `--bare` — the flags that make the interactive demonstration actually reproducible in a pipeline. [Lesson 2.5](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#the-five-flags-that-shape-every-headless-workflow) has them.

**Day 8 is a CoE touchpoint and the lesson never says so.** [Lesson 8.7](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-weekly-rhythm) puts a 30-minute, agenda-fixed, champion-and-lead-only meeting on exactly this date, whose required output is *"a specific intervention or a green light to proceed"*. The four metrics are its agenda. Reading them without holding the meeting loses the decision.

### Exam Focus: Day 8 Distinctions

- **Day 1–5 data is install-rush noise.** Day 8 is the first point the numbers carry signal — the measurement counterpart of *don't intervene on velocity in Week 1*.
- **Iterating vs looping is the intervention trigger, and duration is explicitly not.** *"Not how long someone has been stuck."* The observable is **variation across attempts**.
- **Looping has two causes: the task is beyond the current stage, or the CLAUDE.md is missing context.** The second is the one that scales — fix the file and you fix it for the cohort.
- **"Step in" means assess, not fix.** Solving the task teaches nothing and the developer is stuck again tomorrow.
- **Measurement is not intervention.** Pulling telemetry before a conversation is population-level data for a single-session problem — the third appearance of this error in the track.
- **Four Day 8 numbers: DAU (60% by Week 3, under 40% is an early warning), sessions/user (2–3, under 1.5 is a warning), Week 2 retention (80%+, predicts churn at expansion), cost/developer** — the last set up *before* the sponsor asks.
- **Pair sessions with `active_time.total`.** High sessions with low active time is plateau in numeric form; low sessions with high active time is healthy deep use that looks like failure on session count alone.
- 🚨 **Say "headless mode", not "bash mode".** `!` is documented as **shell mode** — running a command inside the session — while the exercise described is `cat file | claude -p "…"`. Two real features, and the wrong label sends a team to the wrong one.
- ✅ **`active_time.total` is an OTel metric in seconds, idle excluded** — real, and available **only** with a collector deployed. This lesson is the only place in the track that sources it correctly.

---

## Lesson 9.3: Day 14 — CI/CD via GitHub Actions

**Objective:** wire Claude Code into a GitHub Actions workflow, configure auth for a non-interactive environment, and troubleshoot the proxy failure that catches most enterprise teams.

> *Day 14: the team stops running Claude Code. The pipeline starts running it for them.*

### Where You Are

**The move to CI is a good sign, not a complication.** *"When they start asking whether they can automate it… that's the adoption curve working as it should."*

That framing is right and worth making explicit: a cohort asking for CI at Day 14 has reached [stage 3](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-stage-progression) — *agentic mode for defined task classes*. Automation is only requested for work you have decided is reliable, so **the request itself is the evidence**. A cohort that isn't asking by Day 14 is a plateau signal, and [Lesson 9.2's](#four-numbers-before-day-8-ends) Day 8 touchpoint is where you would have seen it coming.

*"The interaction model shifts here: instead of a developer prompting Claude Code, a workflow triggers it."* Small in configuration terms, large in how the team thinks about the tool — and it is also the moment the [Lesson 2.5](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#headless-mode-is-a-flag-not-a-product) material stops being theory.

### The Four Pipeline Steps

| # | Step | Detail |
|---|---|---|
| **1** | **Add the workflow file** | Standard `.github/workflows/` YAML triggering on PR or push. *"Claude Code runs as a step inside an existing job, not as its own special runner"* — keep it near the rest of the team's CI so it doesn't feel like a foreign object |
| **2** | **Store the API key as a repo secret** | Exposed as `ANTHROPIC_API_KEY`. **Decide personal key vs shared service key, and confirm with the client's security team before production.** Never echo the key in logs |
| **3** | **Set the proxy environment variable if needed** | `ANTHROPIC_BASE_URL` must be set **explicitly in the workflow**. *"It will not carry over from local configuration."* **The step missed most often** |
| **4** | **Invoke with `--print` and restrict tools** | `--print` runs non-interactively to stdout. *"In CI you almost always want `--allowedTools` as well"* — a pipeline that reads files and runs tests doesn't need write access to the whole filesystem |

✅ **Step 1's framing is exactly right and worth repeating to a client**: Claude Code is *"a step inside an existing job, not its own special runner."* It is the CI expression of [Lesson 2.5's](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#headless-mode-is-a-flag-not-a-product) *headless mode is a flag, not a product*.

⚠️ **Step 4's framing of `--allowedTools` is backwards for the automation case.** The lesson presents it as scoping **down** from broad default access. In the official action's automation mode the documented behaviour is the opposite: *"for a plain-text prompt, Claude has **no shell or GitHub API access** until you grant the tools the prompt needs, with `--allowedTools` in `claude_args` or a `permissions.allow` rule in the `settings` input."* So in a prompt-driven pipeline `--allowedTools` **grants**, it doesn't restrict — and a workflow that silently does nothing useful is more likely a missing grant than an over-broad one. The security conclusion is unchanged; the debugging instinct is inverted.

💡 **Two `claude_args` additions the lesson omits and CI genuinely needs:** `--max-turns` caps iterations so a confused run can't burn budget unattended, and a workflow-level timeout plus GitHub's concurrency controls bound the blast radius. [Lesson 7.6's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md) spend controls are per user and per organisation; **a runaway pipeline is the one cost shape they don't cleanly catch**, because the runner authenticates as a service identity rather than a person.

### The Official Action the Lesson Never Mentions

🚨 **Anthropic ships `anthropics/claude-code-action@v1`, and the lesson describes hand-rolling the workflow instead.**

Both approaches work — a raw `claude -p` step in a job is legitimate, and for a pure "generate tests, write to stdout" task it may be simpler. But a consultant who doesn't know the official action exists will build by hand what a single command installs:

**Quick setup:** run **`/install-github-app`** from Claude Code in the repository. It installs the Claude GitHub App, stores the authentication secret, pushes a branch with the workflow files, and opens a PR ready to create. Requires repo admin access and the GitHub CLI authenticated.

**What the action gives you over a hand-rolled step:**

| Capability | Detail |
|---|---|
| **Two modes, auto-detected** | **Interactive** — no `prompt` input, Claude waits for `@claude` in a comment and replies on the issue or PR. **Automation** — a `prompt` input, runs on any event including `schedule`, results go to the run log |
| **`claude_args`** | Any CLI argument — `--allowedTools`, `--model`, `--max-turns`, `--mcp-config`, `--debug` |
| **`settings`** | Claude Code settings as a JSON string **or a path to a settings file** — which is a second, cleaner route for the proxy problem below |
| **Actor gating** | Triggering user must have **write access**; **bot actors are rejected** unless listed in `allowed_bots`, which stops Claude triggering itself in a loop |
| **Cloud providers** | `use_bedrock`, `use_vertex`, `use_foundry` |

⚠️ **The actor checks matter for a security questionnaire.** *"The triggering user must have write access to the repository"* and bots are rejected by default — that answers *"what stops an outside contributor making Claude run arbitrary work in our CI?"* before it's asked. On public repositories, GitHub also withholds secrets from fork-PR runs, so review workflows only run on same-repo branches.

💡 **A CI gotcha worth carrying into the handover doc:** GitHub does not trigger workflows on commits made with the default `GITHUB_TOKEN`. If you pass `github_token: ${{ secrets.GITHUB_TOKEN }}`, **the team's own tests won't run on Claude's commits** — which presents as "Claude's PRs are green because nothing ran". Omit it so the action authenticates as the Claude GitHub App.

### Auth in CI: Four Decisions

| # | Decision | The lesson's rule |
|---|---|---|
| **01** | **API key type** | Personal developer key or dedicated service key? **Service keys are right for shared CI** — controlled rotation, and they don't break when a developer's access changes |
| **02** | **Secret storage** | GitHub Actions secrets, never hardcoded in YAML or committed. If the client uses Vault or AWS Secrets Manager, **confirm the runner has access before you build the workflow** |
| **03** | **Proxy routing** | `ANTHROPIC_BASE_URL` set explicitly. In a gateway deployment the gateway URL goes here. *"Without it, the runner makes a direct call to Anthropic's API, which may be blocked at the network layer"* |
| **04** | **Tool permissions** | `--allowedTools` scoped to what the pipeline needs — read, test runner, linter. *"Broad permissions in a non-interactive context are harder to audit and harder to explain to a client's security team"* |

⚠️ **Decision 01 has a third option the lesson doesn't offer, and for a subscription client it's the only one that works.** The action accepts **either** secret:

- **`ANTHROPIC_API_KEY`** — a Claude API key from the Console. Console billing.
- **`CLAUDE_CODE_OAUTH_TOKEN`** — an OAuth token authenticating against a **Claude subscription**, available on Pro, Max, Team and Enterprise, generated with **`claude setup-token`**. Runs bill against the subscription rather than the API.

A client whose developers log in with Claude for Enterprise seats and who has never created a Console key needs the second. [Lesson 2.4](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md) already flagged `claude setup-token` as the third authentication path; this is where it earns its place.

🚨 **But not for an organisation rollout.** *"For a secret shared across repositories, authenticate with an API key from the Claude Console rather than an OAuth token, since an OAuth token is tied to the subscription of the person who ran `claude setup-token`."* That is Decision 01's *"doesn't break when a developer's access changes"* concern, confirmed and made specific — an OAuth token in an org-level secret is one leaver away from every pipeline failing.

### The Secret You Can Avoid Storing

🚨 **The best answer to Decision 01 is neither a personal key nor a shared service key — it's no stored secret at all, and Anthropic documents the mechanism.**

**Workload identity federation** lets the action exchange the workflow's **GitHub OIDC token** for Claude API access through a **Claude Console service account**. The inputs:

| Input | Value |
|---|---|
| `anthropic_federation_rule_id` | The federation rule ID, `fdrl_…` |
| `anthropic_organization_id` | The Anthropic organisation ID |
| `anthropic_service_account_id` | Service account ID, `svac_…` — optional, since the federation rule already targets one |
| `anthropic_workspace_id` | Workspace ID, `wrkspc_…` — optional when the rule targets a single workspace |

The workflow needs the **`id-token: write`** permission for the exchange.

This is the answer to the conversation the lesson opens and doesn't finish — *"worth confirming with the client's security team before the workflow goes to production."* A security team asked to approve a long-lived API key in a CI secret will have questions about rotation, scope and blast radius. **Federation removes the artefact the questions are about**: there is no static credential to rotate, leak or inherit, and the Console-side rule scopes which repository's OIDC token is accepted. The same pattern covers the cloud-native paths — Bedrock, Agent Platform and Foundry all authenticate through OIDC federation, *"so you store no static cloud credentials in your repository."*

For a regulated client this is the strongest CI answer available, and it belongs in the [Course 3](./Developer%20Package%20-%20Course%203%20Deployment%20Architecture.md) security questionnaire response, not just the pipeline.

### The Proxy Failure

> *"Most enterprise Claude Code deployments route traffic through a gateway. That gateway URL lives in local configuration. And it stays there."*

**What you see:** the Action fails with a connection timeout or a 403. The developer's local setup works perfectly. The API key is confirmed correct.

**Most likely cause:** `ANTHROPIC_BASE_URL` was never set in the workflow, so the runner attempts a **direct call to Anthropic's API** and enterprise network policy blocks it.

**Fix:** add the base URL as an Actions secret and reference it in the workflow step; in a gateway deployment that is the gateway URL.

✅ **The diagnosis is correct and the lesson's insight is the valuable part:** *"it looks like a network issue, because at the router level, it is. But the root cause is a missing env variable, not a firewall exception."* That distinction decides who you escalate to — a config change you can make in ten minutes, or a firewall exception request that takes days. [Lesson 2.1's](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md) *"network/firewall access is the first thing to raise with IT, because firewall changes take days"* is exactly why getting this wrong is expensive.

⚠️ **Two refinements before you diagnose it this way on a real engagement.**

**A gateway may need `ANTHROPIC_AUTH_TOKEN` as well.** `ANTHROPIC_BASE_URL` *"overrides the API endpoint to route requests through a proxy or gateway"* — it changes **where** the request goes, not **how** it authenticates. [Course 3's](./Developer%20Package%20-%20Course%203%20Deployment%20Architecture.md) LLM gateway pattern uses bearer-token auth, which is `ANTHROPIC_AUTH_TOKEN` (*"custom value for the `Authorization` header… prefixed with `Bearer`"*), and it **outranks `ANTHROPIC_API_KEY`** in the auth precedence chain. A workflow with the right base URL and only an API key can still 403.

**On a cloud-native deployment the variable is the wrong one entirely.** A client on Amazon Bedrock, Google Cloud's Agent Platform or Microsoft Foundry does not set a base URL — the action takes **`use_bedrock: "true"`**, `use_vertex` or `use_foundry`. So *"most clients route through a proxy"* holds for the proxy/gateway deployment paths and not for the three cloud-native ones from [Lesson 1.3](./Developer%20Package%20-%20Course%201%20Product%20Foundations.md). **Check which of Course 3's deployment paths the client is on before reaching for the base URL** — the symptom is identical and the fix is a different input.

💡 **Two documented side effects of a non-default base URL, neither mentioned:** MCP **tool search is disabled by default** when the host isn't first-party (`ENABLE_TOOL_SEARCH=true` re-enables it), and as of **v2.1.196 Remote Control is disabled** when it points anywhere other than `api.anthropic.com` — matching the cloud-provider behaviour. Worth knowing before a client asks why a gateway deployment lost a feature.

### Where the Gateway URL Actually Lives

🚨 **The lesson says the gateway URL is *"usually in the CLAUDE.md"*, and also that local Claude Code *"picks it up from the developer's environment or CLAUDE.md"*. CLAUDE.md cannot do this.**

> **CLAUDE.md cannot set environment variables.** It is a memory and context file — instructions delivered to the model, not configuration read by the client. Current docs are explicit that memory files are *"context, not enforced configuration"*.

This is [Lesson 9.1's](#the-four-claudemd-fields) guidance-versus-enforcement distinction resurfacing as a factual claim about where a value is stored, and it is worth correcting carefully because **it sends you to the wrong file during an incident**. The two real locations:

| Where | How |
|---|---|
| **Shell profile** | `export ANTHROPIC_BASE_URL=…` in `~/.zshrc` / `~/.bashrc`, or `$env:` on Windows |
| **The `env` block in a settings file** | `{"env": {"ANTHROPIC_BASE_URL": "https://gateway.finco.internal"}}` — at user, project, local **or managed** scope |

**The managed-scope option is how an enterprise actually deploys this**, and it closes the loop with [Lesson 3.3](./Developer%20Package%20-%20Course%203%20Deployment%20Architecture.md#managed-settings-the-org-level-policy-layer): the gateway URL arrives on every developer machine through `managed-settings.json`, which is precisely why it works locally for everyone and is invisible in the repository. **That is the real reason it doesn't carry into CI** — the runner is not a managed device, so nothing pushed it there.

So the lesson's *"confirm it with whoever owns the deployment config"* is right, and the place to look is the **managed settings file or the project `settings.json` `env` block**, not CLAUDE.md.

💡 **Which suggests a cleaner fix than an Actions secret.** The official action's **`settings`** input accepts a JSON string or a path to a settings file, so the same `env` block the client already maintains can be passed to the runner directly — one artefact, one source of truth, rather than a base URL duplicated into a secret and drifting from the managed file.

### Scenario: The First CI Run Fails

> Day 14. The Action triggers on a pull request. The Claude Code step **fails with a connection error after 30 seconds**. The developer confirms `ANTHROPIC_API_KEY` is set. **Their local session works fine on the same codebase.**

| Option | Verdict |
|---|---|
| **A** · Rotate the API key | ✗ The key is confirmed working locally. Rotation changes a variable that isn't the difference |
| **B** · **Check for `ANTHROPIC_BASE_URL` in the workflow** | ✓ **Correct.** *"Local works, CI fails. The most likely difference is the proxy routing"* |
| **C** · Verbose mode and re-run | ✗ Gathers information you already have — the asymmetry is the diagnostic |
| **D** · Check the runner's outbound network policy | ✗ *(the instructive one)* Right symptom, wrong layer |

**The reasoning is the transferable part, and it generalises well beyond this failure:** *"local works and CI fails… that asymmetry almost always points to environment configuration: specifically something present in local setup that wasn't carried into the workflow."* **Diagnose from the difference, not from the symptom.** A connection error looks like a network problem, and the network genuinely is refusing the connection — but the question worth asking is what the two environments don't share.

**Why D is wrong is the sharper half**, and the feedback states the sequencing well: *"if the gateway URL is confirmed correct and it still fails, then the network policy question becomes relevant."* D is not a wrong diagnosis, it is a **premature escalation** — and an expensive one, because a firewall exception request takes days and involves a team that will reasonably ask why the other developers aren't blocked. Exhaust the cheap, reversible, self-owned explanation before escalating to a team whose changes are slow and hard to reverse.

⚠️ **One thing to check before B, which the scenario doesn't include:** *which deployment path is this client on?* If they are on Bedrock, Agent Platform or Foundry, `ANTHROPIC_BASE_URL` is not the missing piece — `use_bedrock` / `use_vertex` / `use_foundry` is. The symptom is identical. Establishing the deployment path is a ten-second question and it decides which of two different fixes you reach for.

### What Lesson 9.3 Leaves Out

**The official action, `/install-github-app`, and both auth secrets.** Covered above. The `CLAUDE_CODE_OAUTH_TOKEN` omission matters most — a Claude for Enterprise client with no Console keys cannot follow step 2 as written.

**Workload identity federation** — the answer to the security-team conversation the lesson raises in step 2 and never resolves.

**What the pipeline should actually do.** The whole lesson is wiring, with no view on which task belongs in CI. [Lesson 9.2's](#the-test-generation-exercise) logic points at it: **CI suits work whose output self-verifies**, which is why test generation was the Day 8 exercise and why it is the natural first pipeline. A pipeline whose output needs human judgement has reinvented code review with extra steps.

**Cost control in an unattended context.** `--max-turns`, workflow timeouts and concurrency limits are the CI-side equivalents of [Lesson 7.6's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md) spend controls, and a service-account-authenticated runner is exactly the actor per-user spend limits don't cover.

**`--bare` for reproducibility.** [Lesson 2.5](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md#the-five-flags-that-shape-every-headless-workflow) documents it as the flag that disables local hooks, skills, plugins, MCP servers, auto memory **and CLAUDE.md loading** so behaviour is identical across environments. Whether a CI run should read the repo's CLAUDE.md is a real design decision — for test generation you almost certainly want it, which is an argument *against* `--bare` here — and the lesson doesn't raise it either way.

**Who owns the workflow after handover.** A CI integration is configuration that decays exactly like the CLAUDE.md in [Lesson 8.6's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#lesson-86-the-six-failure-modes) failure mode 5, and it belongs in the champion's named responsibilities alongside the command catalogue.

### Exam Focus: CI/CD Distinctions

- **Claude Code in CI is a step inside an existing job, not a special runner.** Headless mode is a flag, not a product.
- **A team asking for CI at Day 14 is stage 3 of the adoption curve** — automation is only requested for work already judged reliable. The request is the evidence.
- **`--print` runs non-interactively to stdout; `--allowedTools` scopes what Claude can do.** In the official action's automation mode Claude starts with **no shell or GitHub API access**, so `--allowedTools` **grants** rather than restricts.
- **Secrets go in GitHub Actions secrets, never in the YAML or the repo.** Confirm runner access to Vault or Secrets Manager **before** building the workflow.
- **`ANTHROPIC_BASE_URL` must be set explicitly in CI — it never carries over from local configuration.**
- **The proxy failure looks like a network problem and is a configuration problem.** *"At the router level it is a network issue, but the root cause is a missing env variable, not a firewall exception."* **Diagnose from the asymmetry** — local works, CI fails, so look for what local has that CI doesn't. **Never escalate to the firewall team first.**
- **Service keys beat personal keys for shared CI** — controlled rotation, and they survive a developer's access changing.
- 🚨 **CLAUDE.md cannot set environment variables.** It is context, not configuration. The gateway URL lives in a **shell profile** or a settings file's **`env` block** — usually **managed settings**, which is exactly why it works on every developer machine and not on the runner.
- 🚨 **Two auth secrets, not one:** `ANTHROPIC_API_KEY` **or** `CLAUDE_CODE_OAUTH_TOKEN` (from `claude setup-token`, for subscription plans). For an **org-wide** secret use the API key — an OAuth token is tied to the person who generated it.
- 🚨 **Workload identity federation removes the stored secret entirely** — the GitHub OIDC token is exchanged for Claude API access via a Console **service account** (`fdrl_…`, `svac_…`, `wrkspc_…`, plus `id-token: write`). This is the answer for a security team, and the same OIDC pattern covers Bedrock, Agent Platform and Foundry.
- 🚨 **On a cloud-native deployment the fix isn't a base URL at all** — `use_bedrock` / `use_vertex` / `use_foundry`. Same symptom, different input. Establish the deployment path first.
- **A gateway may also need `ANTHROPIC_AUTH_TOKEN`** — the base URL changes *where* the request goes, not *how* it authenticates, and the token outranks the API key.

---

## Lesson 9.4: Weeks 3–4 — Troubleshooting and Handoff

**Objective:** diagnose the four failure modes that surface in the final stretch, hand off to a champion who can own the tool independently, and leave a plan the client can actually use.

> *Weeks 3 and 4 are not about fixing things. They're about reading them.*

### Where You Are

*"The install rush is well behind you. The excitement of the first working CI run has settled into something more like routine, which is exactly what you want."*

**What surfaces now is quieter**: the CLAUDE.md untouched since Day 3, the developer looping on the same task type for a fortnight without flagging it, the pipeline that works *most* of the time.

The framing matches [Lesson 8.7's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#five-phases-and-their-exit-conditions) phase 4 exactly — ramp and showcase prep — and the last sentence is the one to keep: *"Everything you do now feeds into it."* Weeks 3–4 are not a separate workstream from the readout; they are the readout being assembled while it can still be influenced.

💡 **"Routine is exactly what you want" is worth saying to a client whose sponsor has noticed the excitement fading.** Novelty declining is [stage 4](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-stage-progression) — *institutionalised, not experimental* — arriving on schedule. It is the target state, and it reads from the outside like enthusiasm draining away.

### The Four Late-Stage Failure Modes

> *None of these are dramatic. That's what makes them easy to miss until they've already blunted the Day 30 readout.*

| # | Mode | Signature | Fix |
|---|---|---|---|
| **01** | **Context drift** | CLAUDE.md written Day 3, codebase has moved. Suggestions feel *"not wrong, just not quite right for where the code is now"* | Review the CLAUDE.md **with the champion**; update architecture and conventions to the current state |
| **02** | **Permission creep** | Tool permissions widened over the pilot as developers needed more access. **Matters most in CI** — broad permissions in a non-interactive context are hard to audit | Confirm the `allowedTools` scope still matches the actual workflow |
| **03** | **Adoption plateau** | Early adopters at stage 3–4; a segment still at stage 1. **They haven't flagged it because they're not visibly stuck** | Surface it from the measurement stack **before** the Day 30 readout, not after |
| **04** | **Pipeline variability** | The workflow *mostly* works. Variable output from the same prompt across runs | Usually **context length or output format**, not a pipeline bug. *"Consistency matters more than performance at this stage"* |

**Mode 01 is [Lesson 8.6's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#lesson-86-the-six-failure-modes) failure 5 caught early.** There it was described as a post-engagement decay that regresses adoption to supervised mode; here it is the same mechanism at week 3, while you are still in the room to fix it. **Fixing it *with* the champion rather than *for* them is the whole point** — this is the ownership rehearsal from [8.7's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-weekly-rhythm) office hours progression applied to the artefact the champion will inherit.

**Mode 02 is the one a security team will ask about and nobody monitors.** Permissions widen by accretion: each individual grant was justified at the time, and nobody re-reads the accumulated set. Note *where* it matters — the interactive case has a human approving each call, so a wide allowlist is merely convenient; **the CI case has nobody watching**, which is why [Lesson 9.3's](#auth-in-ci-four-decisions) *"harder to audit and harder to explain to a client's security team"* is the same sentence appearing twice in the track.

🚨 **Mode 03's real content is the phrase *"they're not visibly stuck."*** [Lesson 9.2's](#iterating-vs-looping) iterating-versus-looping test requires someone to *observe* the developer — it works when a developer flags you or you are watching. The stage-1 segment does neither: they are quietly productive at supervised mode, nobody complains, and **the only way to find them is the measurement stack**. This is the case where telemetry genuinely beats conversation, and it is the mirror image of [9.2's](#scenario-the-developer-who-has-been-stuck-45-minutes) Option C, where pulling data was the wrong instinct. **Conversation finds the loud problem; telemetry finds the quiet one.** Knowing which you are looking for decides the tool.

The instrumentation to use, per [Lesson 8.4](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-curve-is-instrumented): the **permission-mode distribution** across the cohort — developers still in `default` mode in week 3 are the stage-1 segment, and `claude_code.permission_mode_changed` names them individually.

### Pipeline Variability: The Levers the Lesson Omits

**The diagnosis is right — *"a context length or model output issue, not a pipeline bug"*** — but the fix is left as two questions with no instruments. Four levers, none mentioned:

| Lever | What it does |
|---|---|
| **`--bare`** | *"Skip auto-discovery of hooks, skills, plugins, MCP servers, auto memory, and CLAUDE.md so scripted calls start faster."* Claude retains Bash, file read and file edit. Sets `CLAUDE_CODE_SIMPLE` |
| **Pin `--model`** | Without it the action uses the Claude Code default model, which is not fixed forever. An unpinned pipeline can change behaviour without anyone editing it |
| **`--output-format json`** | Constrains the shape of the output, with the schema specified in the prompt. Directly addresses *"whether the output format is being constrained"* |
| **`--max-turns`** | Bounds how much a run can wander before returning |

⚠️ **`--bare` is the sharpest instrument and cuts both ways, which is why it deserves a deliberate decision rather than a default.** It makes runs reproducible by removing everything machine-specific — *including CLAUDE.md loading*. For a **linting or formatting** pipeline that is exactly right. For the **test generation** pipeline from [Lesson 9.2](#the-test-generation-exercise) it is exactly wrong, because the project's testing conventions live in the CLAUDE.md and stripping them is what makes output generic. **Reproducibility and context-awareness are in direct tension here**, and the lesson's *"check whether the pipeline is passing enough context"* is one half of a trade-off it never names.

💡 **One honest caveat to give a client asking for identical output across runs:** model output is not deterministic, and Claude Code exposes no temperature control. You can bound variability — pinned model, constrained format, bare context, capped turns — but you cannot eliminate it. A pipeline whose correctness depends on byte-identical output is mis-designed; **one whose output is validated (tests that run, JSON that parses, a linter that passes) is not**. That is the same self-verifying property that made test generation the right first pipeline.

### The Champion Readiness Bar

> *"The handoff isn't an event. It's a state you work toward… The distinction between ready and not ready isn't confidence. It's capability."*

| | **Not ready** | **Ready** |
|---|---|---|
| **In one line** | *"They know how to use it. They don't know how to own it"* | *"They can diagnose, maintain, and advocate"* |
| **Signals** | Runs Claude Code on their own tasks, but **defers to you for troubleshooting**, **hasn't touched the CLAUDE.md**, and **couldn't explain the measurement stack to their manager** | **Has updated the CLAUDE.md at least once without prompting**; answers basic troubleshooting from the team; **knows what the measurement stack tracks and can read the numbers**; a **named escalation path** exists |
| **Verdict** | *"A capable user, not an owner."* More time or structured ownership tasks needed | *"That's the bar"* |

**"Not confidence, capability" is the best sentence in Course 9**, and it is the practical answer to [Lesson 8.6's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#lesson-86-the-six-failure-modes) failure mode 2. A confident champion who has never edited the CLAUDE.md will discover at week six that they cannot, at which point you have left.

💡 **Every signal on the ready side is an observed behaviour, not a self-assessment**, which is what makes the bar usable. *"Has updated the CLAUDE.md at least once **without prompting**"* is the strongest of the four, because the qualifier is doing all the work: an update you asked for demonstrates compliance; an unprompted one demonstrates **ownership**. It is [Lesson 8.7's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-weekly-rhythm) *handoff is a rehearsal, not a document* expressed as a testable condition — and it means the handoff cannot be assessed in the final week, because you need to have given them room to act unprompted well before then.

⚠️ **The bar is silent on the thing that breaks it: the champion who cannot get time.** [Lesson 8.6](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#lesson-86-the-six-failure-modes) makes weekly CLAUDE.md review a named champion responsibility, and a champion whose manager has not allocated hours for it will meet every capability criterion and still let the file rot. **Capability is necessary and not sufficient** — the missing item is the sponsor conversation that puts the responsibility in the champion's objectives.

### Scenario: The Suggestions That Feel "Off"

> Week 4. Developers tell the champion that suggestions have started feeling *"off"* — **not technically wrong, but not quite right for the codebase**. The CI pipeline is clean. Individual sessions are productive. **Nothing in the OTel data flags a problem.**

| Option | Verdict |
|---|---|
| **A** · The model changed — open a support ticket | ✗ Blames the vendor for a symptom with a local explanation |
| **B** · **The CLAUDE.md hasn't kept up with the codebase** | ✓ **Correct.** *"Claude is working accurately against a description of the codebase that no longer reflects the actual codebase"* |
| **C** · The team is asking for out-of-scope tasks | ✗ *(not irrelevant)* *"Out-of-scope tasks produce errors or incomplete output, not suggestions that are subtly off"* |
| **D** · Switch the team to verbose mode | ✗ Adds explanation to a correctness problem |

**The diagnostic principle is the transferable part, and it is stated well:** *"the symptom here is qualitative, not quantitative: nothing in the metrics is broken, but the suggestions feel misaligned."*

**A gap between a real qualitative complaint and silent quantitative instruments is itself the signal** — and it narrows the cause considerably. Metrics measure whether Claude is *working*; they cannot measure whether it is working *on the right understanding of the codebase*. Anything the telemetry could see (failures, rejections, retries, cost) is excluded by the metrics being clean, which leaves the model doing exactly what it was told against instructions that have gone stale. **Silent metrics plus unhappy developers points at context, near enough every time.**

**Option C's rebuttal is the most useful line in the feedback**, because it teaches symptom-matching rather than plausibility-ranking: out-of-scope work produces *errors or incomplete output*; stale context produces *well-formed answers to a slightly wrong question*. That is the same distinction as [Lesson 9.2's](#scenario-the-developer-who-has-been-stuck-45-minutes) *syntactically valid tests targeting the wrong behaviour* — **both scenarios in Course 9 diagnose a CLAUDE.md gap from output that is competent and misaimed.** Twice is a deliberate pattern, and it is the single most repeated diagnostic in the Capstone.

**Option D is worth naming precisely**, since [Lesson 9.1](#two-setup-choices-that-collide) already covered the underlying confusion: *"verbose mode"* is not an output style, and no amount of additional explanation corrects output that is confidently wrong. It would make the misalignment **easier to spot**, which is not nothing — but it is instrumentation, not a fix. **The third appearance of *visibility substituted for intervention*** in the track, after 8.4's daily standups and 9.2's option C.

### The Course Artefact: Technical Activation Plan

*"Your reference for the 30-day arc, from the FDE and Architect perspective."* The instruction that matters: **update it as you go rather than writing it at the end.**

| Phase | Contents |
|---|---|
| **Days 1–3 · Environment setup** | CLAUDE.md with architecture, conventions, allowed tools, project structure — **confirmed by a developer running a real task before Day 3 closes**. MCP servers if needed; permissions scoped no broader than required; **subagent and parallel orchestration demonstrated**. Measurement stack active, four metrics instrumented, **baseline captured** |
| **Day 8 · First read** | Test generation exercise run with the cohort; output mode discussed and set. Four metrics reviewed; **any developer looping rather than iterating identified and resolved before Day 14** |
| **Day 14 · CI/CD** | Workflow live, key in repo secrets, `ANTHROPIC_BASE_URL` set explicitly, `allowedTools` scoped. First successful headless run confirmed; **proxy routing verified — runner reaching the gateway, not Anthropic's API directly** |
| **Weeks 3–4 · Handoff prep** | CLAUDE.md reviewed **with the champion**. Plateau developers identified from the measurement stack and **given a structured task** before the readout. Day 30 readout drafted — headline metric, supporting data against agreed criteria, renewal framed around **a specific next step, not a follow-up to schedule** |

**Champion handoff checklist** — the four readiness signals plus two:

- ✅ **CI pipeline documentation written and handed to the team, not just the champion**
- ✅ **Day 30 readout reviewed with the champion before the sponsor session**

💡 **Those last two are the best additions, and both defend against single points of failure.** Documentation given only to the champion makes the champion the documentation — the exact dependency the handoff exists to remove, and the reason [Lesson 8.6's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#lesson-86-the-six-failure-modes) failure 2 decays a deployment when one person moves team. And reviewing the readout with the champion *before* the sponsor session is what makes [Lesson 8.7's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#how-to-run-the-readout) champion-presented result survive a question — they cannot present numbers they are seeing for the first time.

⚠️ **Three plan artefacts now exist across the track, and they are easy to conflate.** Worth being able to name the difference on a client call:

| Artefact | Course | What it is |
|---|---|---|
| **Delivery Plan Pack** | 8 (Lessons 1, 2, 3, 5) | The **engagement design** — qualification, pilot design, ROI scorecard, champion plan. Anchors the renewal conversation |
| **Sample Activation Plan** | 8 (Lesson 7, bonus) | The **calendar** — five phases mapped to real dates, touchpoints scheduled, exit-condition owners assigned |
| **Technical Activation Plan** | 9 (this lesson) | The **configuration record** — what was set up, what was monitored, what the champion owns after you leave |

The first is commercial, the second is scheduling, the third is technical. A client asking for "the plan" usually means the first; a champion asking for it means the third.

⚠️ **Two carry-over errors in the artefact itself.** The Day 8 entry says the exercise runs *"in bash mode"* — [as Lesson 9.2 establishes](#bash-mode-is-not-the-feature-being-described), the feature is **print/headless mode**, and `!` shell mode is a different thing. And the Day 14 entry's `ANTHROPIC_BASE_URL` line assumes a proxy or gateway deployment; a client on **Bedrock, Agent Platform or Foundry** sets `use_bedrock` / `use_vertex` / `use_foundry` instead, per [Lesson 9.3](#the-proxy-failure). Both are worth correcting before this template goes to a client.

### The Scorecard Changed, and Nobody Said So

🚨 **The artefact instruments a different set of four metrics from the one the track has taught since Course 7, and the substitution is never acknowledged.**

| | **7.2 and 9.2** | **9.4's artefact** |
|---|---|---|
| 1 | Adoption — **DAU**, 60% by Week 3 | **Adoption rate** |
| 2 | **Sessions per user**, 2–3/day | **Tasks per session** |
| 3 | **Week 2 retention**, 80%+ | **Code acceptance rate** |
| 4 | **Cost per developer**, weekly | **Time per task** |

Only the first survives intact. **Retention and cost are dropped; acceptance rate and time-per-task are added.**

**Dropping cost is the substantive change**, and it contradicts [Lesson 9.2](#four-numbers-before-day-8-ends) directly — *"this is what the sponsor will ask about first: set up the tracking before they ask, not after."* An activation plan that never instruments cost leaves the FDE answering the sponsor's opening question from memory. **Keep cost.**

**Adding code acceptance rate is a genuine improvement**, and it closes a thread these notes have carried since [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-scorecard-metrics), where it was flagged as *"the metric none of the three course tools surfaces, and the most diagnostic number available"*. It is real, it is available from the dashboard and from `tool_actions`, and it belongs on the scorecard. Course 9 quietly agrees.

⚠️ **But "tasks per session" and "time per task" both depend on a unit Claude Code does not count.** There is no *task* object in any Anthropic surface — the countable units are sessions, tool decisions, commits, PRs, tokens and seconds of active time. So both metrics need a **client-side definition of a task** (a JIRA ticket? a PR? a prompt?) and a way to attribute Claude Code activity to it. That is [Course 8's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-measurability-problem-the-lesson-creates) pattern returning one last time: **a metric named as though it were instrumented, when it requires an integration nobody has scoped.**

The workable substitutes, and what to say if a client asks: **sessions per developer per day** for engagement depth (2–3, from [7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-scorecard-metrics)), and **`claude_code.active_time.total`** for time — real, in seconds, idle excluded, and split by `type` into developer time and Claude time, as [Lesson 9.2](#four-numbers-before-day-8-ends) correctly sources. **Six metrics, not four**, is the honest recommendation: adoption, sessions, retention, cost, acceptance rate, active time.

### What Lesson 9.4 Leaves Out

**Any remediation for permission creep beyond noticing it.** *"Confirm the `allowedTools` scope still matches"* — but the mechanism for a periodic review is unspecified. `/permissions` shows the current rule set; the durable answer is that the CI allowlist belongs in the reviewed workflow file rather than accumulating in a developer's local settings, where nobody sees it.

**What "a structured task to move them forward" actually is.** The plateau remediation is the artefact's least specific item. [Lesson 8.4](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#when-to-intervene) supplies the content — week-3 interventions are auto-accept for defined task classes, hook configuration, agentic task structuring — and the [Priya pattern](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#simulation-the-helios-software-day-16) supplies the delivery: a peer demo of a replicable method, not a one-to-one.

**The 90-day health check, again.** It is absent from the handoff checklist entirely, despite [Lesson 8.6's](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#the-four-closing-artefacts) closing artefacts requiring *"the 30-day post-engagement check-in date documented before you leave."* Fourth appearance in the track, still unspecified.

**Whether the champion should attend the sponsor session.** [Lesson 8.7](./Developer%20Package%20-%20Course%208%20Delivery%20Methodology.md#how-to-run-the-readout) has the champion presenting the results; 9.4 has them reviewing the readout beforehand. Consistent, but the artefact never states that the champion is the presenter — which is the single most important handoff signal a sponsor sees.

**What happens if the champion isn't ready at Day 30.** The bar is binary and the calendar isn't. The honest options — extend informal support, name a second candidate, or make readiness an explicit Phase 2 objective — are all better than handing over to someone who has met none of the four signals, and none of them are discussed.

### Exam Focus: Late-Stage and Handoff Distinctions

- **Four late-stage failure modes: context drift, permission creep, adoption plateau, pipeline variability.** None dramatic — that is what makes them easy to miss until they have blunted the readout.
- **Context drift's signature is qualitative:** suggestions *"not wrong, just not quite right"*, with **clean metrics**. **Silent instruments plus unhappy developers points at stale context.**
- **Out-of-scope tasks produce errors or incomplete output; stale context produces well-formed answers to a slightly wrong question.** This is how you tell them apart, and it is the same distinction as 9.2's syntactically-valid-but-misaimed tests.
- **Permission creep matters most in CI**, because nobody is watching each call.
- **The plateau segment isn't visibly stuck**, so only the measurement stack finds them. **Conversation finds the loud problem; telemetry finds the quiet one** — the mirror of 9.2, where reaching for data first was wrong.
- **Pipeline variability is context length or output format, not a pipeline bug.** *"Consistency matters more than performance at this stage."*
- **Champion readiness is capability, not confidence.** The bar: **updated the CLAUDE.md at least once without prompting**, answers basic troubleshooting, can read the measurement stack, named escalation path. All four are **observed behaviours**, and *"without prompting"* is what distinguishes ownership from compliance.
- **Documentation goes to the team, not just the champion**, and **the readout is reviewed with the champion before the sponsor session** — they cannot defend numbers they are seeing for the first time.
- 🚨 **The artefact's four metrics are not the four from Course 7** — cost and retention are dropped, acceptance rate and time-per-task added. **Keep cost** (9.2: the sponsor's first question) and **keep acceptance rate** (7.2's best diagnostic). **"Tasks per session" and "time per task" have no unit** — Claude Code counts sessions, tool decisions, commits, PRs, tokens and active seconds, never *tasks*.
- 🚨 **Carry-over errors in the template:** *"bash mode"* should read **headless/print mode**, and the `ANTHROPIC_BASE_URL` line assumes a gateway deployment — on **Bedrock/Agent Platform/Foundry** it is `use_bedrock` and friends instead.
- **`--bare` cuts both ways:** it is the reproducibility lever for a linting pipeline and the wrong choice for test generation, because **it strips CLAUDE.md loading** along with everything else machine-specific.

---

## Course 9 Wrap-Up

**Course 9 is the track's only lesson set written from inside an engagement rather than above it, and its distinctive contribution is a set of diagnostic heuristics rather than facts.** Four are worth carrying verbatim:

1. **Iterating vs looping** (9.2) — the intervention trigger is **variation across attempts**, never elapsed time.
2. **Diagnose from the asymmetry** (9.3) — local works and CI fails, so look for what local has that CI doesn't. The symptom is at the network layer; the cause is a missing variable.
3. **Silent metrics plus unhappy developers means stale context** (9.4) — anything telemetry could see is excluded by the telemetry being clean.
4. **Well-formed but misaimed output means a CLAUDE.md gap** (9.2 and 9.4) — the Capstone's single most repeated diagnostic, and the distinction from out-of-scope work, which fails loudly instead.

**Two errors recur across all four lessons, and both are worth correcting before this material reaches a client.**

**CLAUDE.md is treated as configuration.** 9.1 lists off-limits paths as though they were enforcement; 9.3 claims the gateway URL lives there and that Claude Code *"picks it up"* from it. It cannot: CLAUDE.md is **context delivered to the model**, never configuration read by the client. Boundaries are `permissions.deny`; environment variables are a shell profile or a settings `env` block. The rule to carry: **CLAUDE.md shapes what Claude tries to do; settings decide what Claude Code allows.**

**Feature names drift from the documentation.** *"Bash mode"* for headless mode, *"verbose mode"* and *"concise vs verbose"* for output styles, two of four styles listed, four scorecard metrics silently swapped for a different four. Each is small; together they mean a consultant working from these notes will name features a client cannot find and promise metrics nobody has instrumented.

**The strongest single idea in the course is the champion bar**, because it is the only place in the track where handoff readiness is stated as observable behaviour rather than a judgement — and *"has updated the CLAUDE.md at least once without prompting"* is a condition you can check, cannot fake, and must have created room for weeks earlier.

---

**Course 9 progress**

| Lesson | Status |
|---|---|
| 9.1 Day 3 — environment setup and the first refactor | ✅ Filed *(scenario verdict not supplied — reasoning derived from the lesson)* |
| 9.2 Day 8 — test generation and reading the signal | ✅ Filed |
| 9.3 Day 14 — CI/CD via GitHub Actions | ✅ Filed |
| 9.4 Weeks 3–4 — troubleshooting and handoff | ✅ Filed |

**Next:** the **Delivery Readiness Assessment** — scenario-based, cross-functional and timed, drawing on all nine courses.
