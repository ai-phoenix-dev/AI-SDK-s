# Developer Package — Course 8: Delivery Methodology

*Course 8 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 11 August 2026

---

## Table of Contents

- [Lesson 8.1: Qualifying a Use Case](#lesson-81-qualifying-a-use-case)
  - [Marginal Gain vs Structural Gain](#marginal-gain-vs-structural-gain)
  - [The Two Engagement Modes](#the-two-engagement-modes)
  - [Where Claude Code Wins: Three Patterns](#where-claude-code-wins-three-patterns)
  - [The Four Qualification Criteria](#the-four-qualification-criteria)
  - [The Measurability Problem the Lesson Creates](#the-measurability-problem-the-lesson-creates)
  - [Simulation: The Arvana Technologies Qualification](#simulation-the-arvana-technologies-qualification)
  - [What Lesson 8.1 Leaves Out](#what-lesson-81-leaves-out)
  - [Exam Focus: Qualification Distinctions](#exam-focus-qualification-distinctions)
  - [Check Your Understanding](#check-your-understanding)
- [Lesson 8.2: Designing the Pilot](#lesson-82-designing-the-pilot)
  - [Cohort: Owners, Not Volunteers](#cohort-owners-not-volunteers)
  - [The Cohort Tension Worth Resolving](#the-cohort-tension-worth-resolving)
  - [The Four Scoping Decisions](#the-four-scoping-decisions)
  - [The Four Success Criteria](#the-four-success-criteria)
  - [Simulation: The Kellner Industries Pilot Design](#simulation-the-kellner-industries-pilot-design)
  - [The Course Artefact: Delivery Plan Pack](#the-course-artefact-delivery-plan-pack)
  - [What Lesson 8.2 Leaves Out](#what-lesson-82-leaves-out)
  - [Exam Focus: Pilot Design Distinctions](#exam-focus-pilot-design-distinctions)
- [Lesson 8.3: Baseline Capture and ROI Measurement](#lesson-83-baseline-capture-and-roi-measurement)
  - [The Measurement Window](#the-measurement-window)
  - [The Four-Category Metrics Framework](#the-four-category-metrics-framework)
  - [Contribution Metrics: The Surface the Course Never Mentions](#contribution-metrics-the-surface-the-framework-omits)
  - [Closing the Loop: One Number, One Implication](#closing-the-loop-one-number-one-implication)
  - [The Translation Arithmetic Is Wrong](#the-translation-arithmetic-is-wrong)
  - [Simulation: The Voxfield ROI Review](#simulation-the-voxfield-roi-review)
  - [The Course Artefact: ROI Scorecard Section](#the-course-artefact-roi-scorecard-section)
  - [What Lesson 8.3 Leaves Out](#what-lesson-83-leaves-out)
  - [Exam Focus: ROI Measurement Distinctions](#exam-focus-roi-measurement-distinctions)
- [Lesson 8.4: The Adoption Curve](#lesson-84-the-adoption-curve)
  - [The Four-Stage Progression](#the-four-stage-progression)
  - [The Curve Is Instrumented](#the-curve-is-instrumented)
  - [Two Dynamics Unique to AI Rollouts](#two-dynamics-unique-to-ai-rollouts)
  - [When to Intervene](#when-to-intervene)
  - [Simulation: The Helios Software Day 16](#simulation-the-helios-software-day-16)
  - [What Lesson 8.4 Leaves Out](#what-lesson-84-leaves-out)
  - [Exam Focus: Adoption Curve Distinctions](#exam-focus-adoption-curve-distinctions)
- [Lesson 8.6: The Six Failure Modes](#lesson-86-the-six-failure-modes)
  - [The Six Modes and Their Preemptions](#the-six-modes-and-their-preemptions)
  - [The Four Closing Artefacts](#the-four-closing-artefacts)
  - [Scenario: Which Items Put This Deployment at Risk?](#scenario-which-items-put-this-deployment-at-risk)
  - [What Lesson 8.6 Leaves Out](#what-lesson-86-leaves-out)
  - [Exam Focus: Failure Mode Distinctions](#exam-focus-failure-mode-distinctions)
- [Lesson 8.7: The 30-Day Activation Arc](#lesson-87-the-30-day-activation-arc)
  - [Five Phases and Their Exit Conditions](#five-phases-and-their-exit-conditions)
  - [The Weekly Rhythm](#the-weekly-rhythm)
  - [How to Run the Readout](#how-to-run-the-readout)
  - [The Bonus Artefact: Sample Activation Plan](#the-bonus-artefact-sample-activation-plan)
  - [What Lesson 8.7 Leaves Out](#what-lesson-87-leaves-out)
  - [Exam Focus: Activation Arc Distinctions](#exam-focus-activation-arc-distinctions)
- [Course 8 Wrap-Up](#course-8-wrap-up)

---

## Lesson 8.1: Qualifying a Use Case

**Objective:** decide whether a candidate use case is worth scoping at all, and recognise the three engagement patterns that reliably produce a defensible ROI story by Day 30.

> *Not every use case earns a pilot.*

This is the first lesson in the track that is about **the engagement rather than the product**. Courses 1–7 answered *how do you deploy and govern Claude Code*. Course 8 asks the prior question: *should you, here, for this*. The qualification filter exists because the expensive failure in this business is not a badly configured deployment — it is a well-configured deployment of the wrong use case, discovered at the Day 30 readout when there is nothing left to do about it.

### Marginal Gain vs Structural Gain

The distinction that decides whether the ROI case survives contact with a CIO.

| | **Marginal gain** | **Structural gain** |
|---|---|---|
| **What changes** | The same work, done faster | What work is *possible* |
| **The unit of work** | Unchanged | Shifts — four people and six weeks becomes two people and two weeks |
| **Examples** | Autocomplete, boilerplate generation, inline documentation | Legacy migration at scale, full feature loops with Claude participating, framework-level modernisation |
| **Measurable by Day 30?** | Real, but diffuse — hard to isolate from every other variable in a 30-day window | Yes, and defensible in the room |
| **What it's good for** | Adoption momentum | Anchoring a renewal conversation |

The trap in the marginal column is not that the gains are fake. They are real, and they are usually what developers *feel* first. The problem is attribution: in any 30-day window a team also changed its sprint composition, onboarded someone, shipped a big release, or had a quiet fortnight. A diffuse productivity improvement cannot be separated from that noise, so it cannot carry a business case — no matter how genuine it is.

Structural gain survives because it changes something a finance-literate person can see without a dashboard. *"That migration was scoped at six weeks and four engineers; it took two weeks and two"* needs no attribution argument.

> 💡 **Anthropic's own published playbook uses the same instinct**, framing the goal as *"measuring agentic coding ROI beyond vanity metrics"*. Sessions and seats are vanity metrics precisely because they measure marginal activity. Independent corroboration that this distinction is house thinking, not just course framing.

### The Two Engagement Modes

The scope decision happens at engagement entry, and it is effectively irreversible.

| | **Mode 1** | **Mode 2** |
|---|---|---|
| **Shape** | 2-day training activation | 30–45 day programme |
| **Contents** | Code 101 and admin setup, delivered as a standalone training event | Training **plus** structured activation: pre-kickoff setup, use case definition, a midpoint check at Day 20–25, closeout readout presented by the champion |
| **Setup cost** | Minimal, fast to deploy | Front-loaded — the measurement infrastructure is built before Day 1 |
| **What you get** | Adoption signals | ROI data |
| **Why** | No measurement period, no use case owner, no baselined metrics to close a loop against | All three exist by construction |

🚨 **Mode 1 cannot produce an ROI story, and this is a property of the format rather than of how well it is executed.** There is no window in which to observe change, no named owner accountable for a number, and — decisively — no baseline. A flawless Mode 1 delivery followed by *"so what did we get for it?"* has no good answer available.

This lands directly on [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-day-30-readout), which established that baseline capture is the one readout step that **cannot be recovered later**. Every other step in a readout happens at Day 28 when someone is finally paying attention. The baseline has to be taken before anyone is thinking about readouts at all. Mode 1 has no such moment, which is the whole reason its data ceiling is where it is.

⚠️ **The commercial consequence, which the lesson states neutrally and you should not.** If a client asks for Mode 1 and also expects an ROI number, that conflict must be surfaced at entry — not at Day 30. The honest framing: Mode 1 buys capability and momentum; a defensible business case requires the measurement wrapper, and the wrapper has to be bought before the pilot starts because half of it happens before Day 1.

### Where Claude Code Wins: Three Patterns

| # | Pattern | What it covers | The named metric |
|---|---|---|---|
| **01** | **Code modernisation** | Migrate legacy stacks, translate languages, upgrade dependencies across a large codebase. Claude handles volume; developers handle architectural judgement | Ratio of Claude-assisted commits to total commits |
| **02** | **New feature build** | The full feature loop — scaffolding, implementation, tests, review prep. Best where feature scope is clear and CLAUDE.md is well-invested | PR cycle time, before and after |
| **03** | **Code migration** | Move between frameworks, cloud providers or architectural patterns. Well-scoped, high-volume, low-ambiguity work, ideal for agentic delegation | Velocity gain, visible inside two weeks |

⚠️ **Patterns 01 and 03 are substantially the same pattern described twice.** "Migrate legacy stacks, translate languages, upgrade dependencies" and "move between frameworks, cloud providers or architectural patterns" describe one shape: **high-volume transformation of code that already exists, against a known target**. Learn all three for the exam — but on an engagement you are choosing between **two** shapes, and the distinction that matters is transformation versus net-new build.

That binary is not cosmetic, because the two named metrics map onto it exactly. Transformation work is measured by **share of throughput** (what proportion of the change volume did Claude carry). Net-new work is measured by **elapsed time** (how long did a unit of delivery take). Those are different measurement systems requiring different baselines, so getting the classification right at qualification determines what you instrument in pre-kickoff.

> 💡 **The third pattern's real distinguishing feature is "low-ambiguity", not "migration".** That is the property doing the work — it is why velocity shows up inside two weeks rather than at Day 30. Anthropic's published deployment guidance makes the same point from the other side: *avoid piloting on novel or high-stakes work.* A pilot needs work whose correct answer is knowable, so that speed is the only variable under test.

**The CLAUDE.md dependency in pattern 02 is a scoping obligation, not a footnote.** "Works best when CLAUDE.md is well-invested" means the pattern has a prerequisite that takes real time, and it is time that must land before the measurement window opens. [Course 4](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md) is the input to this pattern; if a new-feature pilot starts on Day 1 with an empty CLAUDE.md, the first fortnight measures the absence of configuration rather than the presence of Claude.

### The Four Qualification Criteria

Run every candidate through all four. **A weak score on any one is a signal to reframe or deprioritise** — the criteria are conjunctive, not a total to be averaged.

| Criterion | The test | Why it fails a pilot |
|---|---|---|
| **Volume** | Does the task recur often enough to generate meaningful data in 30 days? | A one-off project produces a single data point. No amount of complexity rescues it — you cannot show a trend with n=1 |
| **Complexity** | Does Claude add leverage, or only speed? | If a junior could do it in an afternoon, the contribution is marginal by definition. If it takes a senior three weeks, structural gain is available |
| **Measurability** | Can you capture a baseline **before Day 1**? | No baseline, no before/after, no closed loop at Day 30. **Non-negotiable** |
| **Developer readiness** | Is the team willing to change its workflow, not merely try a tool? | Occasional use around existing habits produces flat metrics. Adoption has to be designed in, not hoped for |

> **The qualification rule, stated by the lesson and worth memorising verbatim:**
> *A use case that scores well on complexity but fails on measurability is not a pilot candidate. It is a risk.*

That sentence is the lesson's thesis. The seductive use case is always the complex one — it is the one the client is most excited about and the one where Claude will visibly perform. The rule says that excitement is not qualification, and that an impressive unmeasurable pilot is worse than a modest measurable one, because it consumes the window and produces nothing to renew against.

**Complexity and volume pull against each other, and the lesson doesn't say so.** The most complex work is usually the least repetitive; the highest-volume work is usually the most routine. A candidate that scores maximally on both is rare. In practice you are looking for **repetitive instances of a genuinely hard task** — which is exactly why migration and modernisation dominate the pattern list. A framework migration is one hard problem instantiated three hundred times. That structure is what satisfies volume and complexity simultaneously, and it is the reason those patterns "consistently" produce structural gains rather than occasionally.

### The Measurability Problem the Lesson Creates

The lesson names measurability as non-negotiable and then names two metrics. One of them is well supported by a surface the course never mentions; the other does not exist anywhere.

> 🔄 **Correction — the commit-ratio finding below was wrong, and the reason is worth knowing.** These notes originally concluded that the modernisation metric was not directly measurable because Anthropic has no total-commits denominator. **Contribution metrics** — a public-beta feature on Claude for Teams and Enterprise, requiring the Claude GitHub app — supply exactly that denominator, and Anthropic performs the session-to-commit matching itself. The full picture is in [Lesson 8.3](#contribution-metrics-the-surface-the-framework-omits). The analysis below still holds **for the Claude Code Analytics API**, and therefore for the two populations contribution metrics exclude: **Console/API customers** and **organisations with ZDR enabled**. The PR cycle time finding is unaffected — no duration metric exists on any surface.

🚨 **In the Claude Code Analytics API specifically, neither term of the commit ratio is what it sounds like.**

The API returns, under `core_metrics`:

| Field | Documented definition |
|---|---|
| `commits_by_claude_code` | *"Number of git commits created through Claude Code's commit functionality"* |
| `pull_requests_by_claude_code` | *"Number of pull requests created through Claude Code's PR functionality"* |
| `lines_of_code` | `added` / `removed`, *"across all files by Claude Code"* |
| `num_sessions` | *"Number of distinct Claude Code sessions initiated by this actor"* |

Two problems:

1. **The numerator is narrower than "Claude-assisted".** `commits_by_claude_code` counts commits made *through Claude Code's commit functionality*. A developer who has Claude write the entire change and then runs `git commit` themselves contributes **zero** to this metric. On a team with a strong review culture — where developers deliberately stage and commit their own work — the metric can sit near zero while Claude is doing most of the authoring.
2. **The denominator does not exist.** There is no total-commits field anywhere in the payload. Anthropic knows only what Claude Code did; it has no visibility into commits made without it.

So the "directly measurable" ratio is a **join across two systems**: numerator from the Analytics API, denominator from GitHub, GitLab or Bitbucket. And joins need a key. The API's actor is an `email_address`; the SCM's key is the git author email. Those diverge routinely — `noreply` commit addresses, bot accounts, corporate directory address versus the one configured in `~/.gitconfig`. Budget for reconciling identities, because a join that silently drops half the developers reads as a disappointing result rather than as a broken query.

🚨 **"PR cycle time before and after is the core metric" — no duration metric of any kind exists in the API.** `pull_requests_by_claude_code` is a **count of PRs opened**, not a measure of how long anything took. Cycle time (open → merge) is wholly an SCM metric. Anthropic's surfaces give you adoption counts and cost; they never give you elapsed time.

**The conclusion, and it belongs in pre-kickoff rather than here:** for **cycle time** — the metric both simulations pick as the headline — the measurability criterion cannot be satisfied by any Anthropic surface, so your instrumentation is the client's source control. For the **commit ratio**, contribution metrics will do it for you *if* the client is on Team or Enterprise, will connect the GitHub app, and does not run ZDR. Either way the dependency is the same shape: **someone must have the access before Day 1** — SCM query rights, or Owner rights plus a GitHub admin willing to install an app. On [Lesson 7.1's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-steps-in-order) logic that is a pre-kickoff task with a lead time. Discovering at Day 28 that nobody can query GitHub is the same failure as discovering there was no baseline, and it arrives at the same unrecoverable moment.

> 💡 **One metric is genuinely available from Day 1 with no baseline at all: tool acceptance rate.** The `tool_actions` map gives `accepted` and `rejected` per tool, so `accepted / (accepted + rejected)` tells you whether developers *trust* the output — a different question from whether they are using it. It needs no before/after because it is self-normalising. As [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-scorecard-metrics) noted, it is also the best available proxy for the **developer readiness** criterion, which the lesson otherwise leaves untestable. A low edit-acceptance rate in week 1 is readiness failing in real time, while there is still a midpoint check at which to do something about it.

### Simulation: The Arvana Technologies Qualification

> **Arvana Technologies** — a mid-market software firm, 60 developers, CTO wants a Claude Code pilot. Three decisions, 6 points.

| # | The decision | Chosen | Verdict |
|---|---|---|---|
| **1** | Two candidates: (A) unit tests on a codebase already at **82% coverage**, (B) a **Java-to-Spring Boot migration** scoped for eight months, (C) both in parallel | **B** · the migration | ✓ **Correct, +2.** Volume (eight months of scoped backlog), complexity (senior judgement), measurability (PR cycle time trackable from Day 1), readiness |
| **2** | Which metric to baseline before Day 1: (A) **PR cycle time**, ticket-to-merge, (B) developer hours logged per task, (C) lines of code migrated per week | **A** · PR cycle time | ✓ **Correct, +2.** *"Auditable, already tracked in your tooling, and captures the complete development loop from start to merge"* |
| **3** | Cohort design across 60 developers. (A) **8–10 developers who own the migration backlog** — *"deep signal from the people doing the real work"* | *(scored **+0** — a different option was chosen)* | **A is the correct answer**, confirmed by [Lesson 8.2](#lesson-82-designing-the-pilot), which puts the identical question as its Decision 1 and scores the owning cohort **+2** |

**Decision 1 is the marginal/structural filter applied cleanly, and option A is the more instructive wrong answer.** A codebase at 82% coverage has *"no meaningful baseline gap to close"* — the ceiling is 100%, so the largest possible improvement is 18 points, and most of that residual is the hard-to-test code that coverage tools flatter you about. Claude would add speed to a task already near its limit. That is marginal by construction, however well it runs.

**Option C is the attribution trap, and it is worth carrying.** Running a structural and a marginal use case in the same pilot *"dilutes the ROI signal"*. A blended result cannot be decomposed at the readout: if the numbers are good, you cannot say which use case earned them, and the CIO's follow-up — *"so should we do more of this?"* — has no answer. Two use cases is not twice the evidence; it is half the evidence, twice.

**Decision 2 quietly corrects the lesson body.** The winning option is justified as *"already tracked in your tooling"*, and the feedback repeats that it is *"auditable"*. That is the course acknowledging — in its own simulation — that the baseline lives in **the client's source control, not in Anthropic's telemetry**. It is the right answer for exactly the reason the lesson's *"directly measurable"* framing obscures. Treat Decision 2, not the pattern table, as the course's real position on measurement.

> ⚠️ **A mild tension with Course 7 worth knowing.** [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-day-30-readout) lists *"self-reported time on repetitive tasks"* among the baselines to capture at pre-kickoff; Decision 2 marks self-reported hours inferior for being *"susceptible to estimation bias"*. Both hold — the resolution is a **hierarchy**, not a contradiction: auditable tooling data anchors the case, self-report supplements it where no tooling exists. Never let self-report be the *only* baseline.

**Option C is a vanity metric, and the trap is sharper than it looks.** `lines_of_code.added` / `.removed` is a **real field in the Claude Code Analytics API** — it is one of the four core metrics, it needs no SCM join, and it is the easiest number in the entire stack to obtain. That is precisely what makes it dangerous: it is the metric of least resistance, and on migration work it is actively perverse, since a good migration often *removes* more than it adds. Availability is not relevance.

**Decision 3's options B and C are missing from the notes, but the answer is settled.** [Lesson 8.2](#lesson-82-designing-the-pilot) asks the same question of a different client — *"the migration team has 8 developers, the broader org has expressed interest"* — and scores **the owning cohort +2**, with a broader mixed-team cohort explicitly marked down. So Arvana's option A was correct and the **+0** came from choosing one of the other two.

> ⚠️ **These notes previously inferred the opposite**, reasoning from Anthropic's published guidance to *"choose two or three champion teams rather than one"* that a single owning cohort would be marked down. That inference was wrong about the course's position, and the correction is left visible here rather than quietly removed — the reconciliation between the two views turned out to be the genuinely useful part, and it is set out in [Lesson 8.2](#the-cohort-tension-worth-resolving).

### What Lesson 8.1 Leaves Out

**How many teams.** The criteria are all per-use-case and nothing here addresses pilot breadth — but [Lesson 8.2](#lesson-82-designing-the-pilot) takes the question up directly and answers it in favour of a **single owning cohort**. That sits against Anthropic's published deployment guidance to choose **two or three champion teams rather than one**; the two are less opposed than they look, and the reconciliation is in [The Cohort Tension Worth Resolving](#the-cohort-tension-worth-resolving).

**What "reframe" actually means.** The lesson says a weak score is a signal to reframe or deprioritise, without saying how. In practice, failures are not equally fixable:

| Failing criterion | Typically fixable? |
|---|---|
| **Measurability** | Often — by changing the *unit* measured rather than the use case. "Developer satisfaction" is not baselineable; PR cycle time on the same team, for the same work, is |
| **Volume** | Sometimes — by widening scope from one project to a class of work across several teams |
| **Complexity** | Rarely — the work is what it is |
| **Developer readiness** | Not by you. This is a client-side change-management problem, and pretending otherwise is how a pilot produces flat metrics that get blamed on the product |

**The midpoint check is the salvage point.** Mode 2 includes a Day 20–25 check, and the lesson lists it without saying what it is for. It is the last moment at which a qualification error can still be corrected inside the engagement — the only remaining opportunity to change the measured unit, widen the population, or reset expectations before the readout is written. Treat it as a qualification re-test, not a status update.

**No guidance on the two-day training inside Mode 2.** Mode 2 is described as "training plus" — the relationship between the training event and the measurement window is unstated. The Course 7 sequencing implies training lands after pre-kickoff configuration and before Day 1, since developers cannot generate baseline-comparable activity until they can authenticate.

### Exam Focus: Qualification Distinctions

- **Marginal = same work faster. Structural = the unit of work changes.** The discriminator is not size of gain but whether the *shape* of the task changed. Autocomplete is marginal even if it saves an hour a day; a six-week migration becoming two weeks is structural.
- **Marginal gains fail on attribution, not on magnitude.** The reason they can't anchor a CIO case is that 30 days contains too many other variables to isolate them. Expect a distractor claiming marginal gains are "too small to matter" — that is the wrong reason.
- **Mode 1 produces adoption signals, never ROI data.** Three reasons, and the exam may test any of them: no measurement period, no use case owner, no baselined metrics.
- **The three patterns: code modernisation, new feature build, code migration.** Their common property is high volume of low-ambiguity work against a known target.
- **The four criteria are volume, complexity, measurability, developer readiness** — and they are conjunctive. A strong score elsewhere does not compensate for a weak one.
- **Measurability is the non-negotiable criterion**, and the qualification rule is stated in terms of it: *complexity without measurability is a risk, not a candidate.* If one criterion is singled out in a question, it is this one.
- **"Can you capture a baseline before Day 1" is the measurability test** — not "can you measure it at all". Anything can be measured at Day 30; only a pre-Day-1 baseline closes the loop.
- **Volume is about recurrence, not size.** A single enormous project fails volume. The exam's likely distractor is an impressive one-off.
- **Complexity's test is the seniority of the person Claude replaces the effort of** — junior-afternoon work is marginal, senior-three-weeks work has structural gain available.
- **Developer readiness is about willingness to change workflow**, not enthusiasm for the tool. "Developers are excited to try it" is not readiness; "developers will restructure how they work" is.

### Check Your Understanding

> The lesson carries no simulation of its own. These are constructed from its stated rule and the criteria table.

| Scenario | The call | Reasoning |
|---|---|---|
| A client proposes replatforming a single monolithic pricing engine — genuinely hard, a senior team's full quarter, and the architect is enthusiastic | **Not a pilot candidate** | Fails **volume**. One instance produces one data point and no trend, and complexity does not compensate. Reframe toward a class of work that recurs — or accept it as delivery work outside a measured pilot |
| A team wants to measure "how much less frustrating our legacy Java work feels" | **Reframe, don't reject** | Fails **measurability**, which is usually the most fixable failure. Keep the use case and change the unit: PR cycle time on the same codebase, same team, baselined for the sprint before Day 1 |
| A Cape Town fintech wants to migrate 200-odd Spring Boot services off a deprecated internal framework, and has GitHub Enterprise with full API access | **Qualifies on all four** | Volume (200 instances), complexity (senior-level per service), measurability (SCM baseline available before Day 1), and readiness is testable in week 1 via acceptance rate. This is pattern 01/03 in its ideal form |
| The client has bought Mode 1 and asks at closeout what the ROI was | **Surface it at entry, not at closeout** | Mode 1 has no baseline by construction, and [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-day-30-readout) is explicit that inventing one is worse than having none. The only correct move happens before the engagement starts |
| A pilot is at Day 22 with strong session counts and a 41% edit-acceptance rate | **Act now — this is the salvage window** | High usage with low acceptance is readiness failing, not adoption succeeding. The Day 20–25 check exists precisely for this, and at Day 30 the same number is just a bad result |

---

## Lesson 8.2: Designing the Pilot

**Objective:** design a pilot that produces a defensible answer at Day 30 — the right cohort, a scoped use case, and success criteria locked before the work starts.

> *A pilot that can't be evaluated is not a pilot.*

Lesson 8.1 decided *whether* to run a pilot. This lesson decides *how*, and every decision in it is made **before Day 1**. That timing is the lesson's real content: none of these choices can be made later, and all of them look like administration until the readout, at which point they turn out to have been the whole engagement.

### Cohort: Owners, Not Volunteers

**Cohort selection is a design decision, not an availability decision.**

| | **Wrong cohort — willing participants** | **Right cohort — use case owners** |
|---|---|---|
| **Who** | Early adopters and enthusiasts | Developers who already own the work the use case targets |
| **What you get** | High usage data, warm qualitative feedback | Active tickets, familiar patterns, a realistic starting baseline |
| **Why it fails / holds** | Doesn't represent the typical developer, so engagement metrics **won't extrapolate** and won't survive a CIO readout | Before-and-after data is **attributable and defensible** — the metric story writes itself |

The failure mode here is subtle and worth stating plainly: **the wrong cohort produces better-looking numbers.** Enthusiasts generate more sessions, higher acceptance rates and happier quotes than owners will. The pilot appears to succeed and then fails to reproduce at scale, which is worse than a modest result, because the organisation has already committed on the strength of it. Selecting for enthusiasm is selecting for a sampling bias that only surfaces after the rollout decision.

The owner cohort is defensible for a mechanical reason: **they had a baseline before you arrived.** An enthusiast pulled from another team has no prior PR history on this work, so there is nothing to compare against — which quietly fails 8.1's measurability criterion at the moment of cohort selection rather than at Day 30.

### The Cohort Tension Worth Resolving

⚠️ **The course's answer and Anthropic's published deployment guidance point different ways, and the difference is worth carrying into a client conversation.**

| | The course | Anthropic's published guidance |
|---|---|---|
| **Recommendation** | One cohort of ~8, owning one backlog | *"Choose two or three champion teams rather than one"* |
| **Reasoning** | Attribution. Mixed cohorts *"dilute"* the signal and force hedging at the readout | Repeatability. *"A single team gives only one data point"*; multiple teams show whether the gain generalises |
| **Optimises for** | A **clean** answer | A **generalisable** answer |

**They are less opposed than they appear, and the distinction is use case, not team count.** The course's rejected option B is *"15 developers across migration **and two other teams**"* — that is a mixed **use case** cohort, and the objection is that migration data gets diluted by unrelated work. Anthropic's guidance is for two or three teams doing **comparable** work. Three teams all running migrations is not what the course rejects; it fails neither test.

So the synthesis, and the answer to give a client asking for both: **one use case, several teams that own it.** Where only one team owns the work — Kellner's eight C++-to-Rust developers, Arvana's migration backlog — the course is right and there is no choice to make. Where the use case spans teams, take two or three of them and keep the use case singular. The exam wants the owning cohort; the client wants to know it repeats.

> 💡 **On the "motivated lead" wrinkle.** Anthropic's guidance also says teams should have *"a motivated lead who's already experimenting with AI"*, which reads at first like the enthusiast cohort the course rejects. It isn't: one is about the **lead**, the other about the **cohort**. You want an enthusiastic champion and representative owners. An enthusiastic champion with an enthusiast cohort is how you get an unrepeatable result; a reluctant lead with owner developers is how a pilot quietly stalls at week 2.

### The Four Scoping Decisions

| # | Decision | The rule |
|---|---|---|
| **1** | **Define the target use case precisely** | Not *"code modernisation"* but *"Java-to-Spring Boot migration of the auth service module."* The more specific the scope, the cleaner the ROI attribution |
| **2** | **Choose the cohort on ownership, not availability** | The developers actively working the scoped use case — not those with the most calendar space |
| **3** | **Set duration from task cycle time** | Long enough for **at least two complete ticket-to-merge cycles per developer**. For most migration work, 25–30 days |
| **4** | **Lock the scope before Day 1** | Scope creep dilutes the ROI story. New use case emerges → log it for Phase 2, protect the original |

**Decision 3 is the strongest methodological idea in the lesson, because it *derives* the pilot length instead of asserting it.** Two complete cycles is the minimum that distinguishes a trend from a coincidence: one cycle gives you a number, two give you a number and a check on it. Everything else follows from the client's actual cycle time.

Which means **the 30-day window is not universal, and the lesson doesn't say so.** A team whose ticket-to-merge cycle runs three weeks needs a 45-day pilot, not a 30-day one — two cycles is two cycles regardless of the calendar. Measure the client's existing cycle time during qualification and let it set the duration. A 30-day pilot on a three-week cycle produces one-and-a-bit cycles and an inconclusive readout, which is precisely the *"run it for a month and see what happens"* failure the lesson opens by rejecting.

> 💡 **Duration and volume are the same constraint seen twice.** [Lesson 8.1's](#the-four-qualification-criteria) volume criterion asks whether the task recurs often enough to generate data in 30 days; Decision 3 asks how long it takes to accumulate two cycles. A use case that fails volume is one whose cycle time is too long for the window — so a volume failure can sometimes be cured by **extending the pilot** rather than rejecting the use case. That is a reframing option 8.1 doesn't list.

**Decision 4 is a political instrument, not just a methodological one.** *"Log it for Phase 2"* gives you something to say other than no — it converts a refusal into a deferral, and a Phase 2 backlog is a useful artefact to arrive at the renewal conversation holding. Refusing scope expansion outright costs goodwill; parking it costs nothing and builds the next engagement.

### The Four Success Criteria

**Success criteria must exist before the pilot starts.** If you don't know what success looks like at Day 30, you cannot design the pilot to prove it.

| # | Criterion | What it means |
|---|---|---|
| **01** | **Baseline metric** | The metric you're trying to move, measured **before Day 1** — PR cycle time, task hours, migration velocity |
| **02** | **Target threshold** | The number that constitutes a win. *"25% reduction in PR cycle time"* is a claim; *"PR cycle time improved"* is not |
| **03** | **Measurement method** | How you'll capture it. **Existing tooling (git, JIRA, PR analytics) beats self-reporting** — objective data survives scrutiny |
| **04** | **Target date** | The specific date you'll assess. Name it before the pilot starts so everyone knows what is measured when |

> **The design rule, worth memorising verbatim:**
> *A success criterion you can't measure before Day 1 is a hypothesis, not a commitment. Set the baseline before the kickoff meeting.*

**Criterion 02 is the one that separates a consultant from a vendor.** A threshold is a falsifiable commitment — it can be missed, in public, and naming it before the work starts is what makes hitting it mean anything. *"PR cycle time improved"* cannot be missed, which is exactly why it cannot be quoted in a renewal conversation. Expect the threshold to be the thing a nervous account team wants to soften; softening it is what makes the readout unquotable.

✅ **Criterion 03 is the third independent confirmation that the measurement infrastructure is the client's, not Anthropic's.** *"Existing tooling (git, JIRA, PR analytics)"* names three client systems and no Anthropic surface. Taken with [Lesson 8.1's](#the-measurability-problem-the-lesson-creates) finding that no duration metric exists in the Analytics API, and the Arvana Decision 2 phrasing *"already tracked in your tooling"*, the course's consistent position is clear even though its pattern table obscures it: **Claude Code's telemetry measures adoption; the client's SCM measures outcomes.** Both are needed at the readout and they answer different questions.

⚠️ **"Day 30 is a milestone, not a deadline" is the one loose sentence here**, and it invites the wrong inference — that the date is soft. The point being made is the opposite: name the assessment date explicitly and in advance so nobody re-negotiates it once the numbers are in. A floating assessment date is how a disappointing Day 30 becomes *"let's give it another few weeks"*, which is the readout equivalent of moving the goalposts and reads that way to a CIO.

### Simulation: The Kellner Industries Pilot Design

> **Kellner Industries** — 45 developers building enterprise infrastructure software, C++-to-Rust migration approved for the pilot. Three decisions, 6 points. **Scored 5/6.**

| # | The decision | Chosen | Verdict |
|---|---|---|---|
| **1** | Cohort: (A) **the 8 developers who own the C++-to-Rust backlog**, (B) 15 across migration and two other teams, (C) all 45 as an awareness cohort | **A** | ✓ **Correct, +2.** *"Direct use case ownership means PR data is attributable to the pilot, baselines are clean, and the Day 30 story doesn't require hedging"* |
| **2** | Primary success criterion: (A) developer satisfaction score, (B) **PR cycle time ticket-to-merge with a Day 1 baseline**, (C) lines of Rust per developer per week | **B** | ✓ **Correct, +2.** *"Already tracked, captures the complete development loop, and a Day 1 baseline makes the Day 30 comparison simple and auditable"* |
| **3** | Week 2: two developers want to expand into a documentation project. (A) **log it for Phase 2 and protect scope**, (B) split their time but track separately, (C) expand the pilot | **B** | ✗ *(defensible)* **+1.** *"Manageable but adds reporting overhead and thins the migration data"* — A is the +2 answer |

**Decision 1's option C is the Mode 1 failure wearing a different hat.** *"All 45 developers in an initial awareness cohort"* generates adoption data and no ROI data — no use case ownership, no scoped baselines, nothing to present. That is precisely [Lesson 8.1's](#the-two-engagement-modes) Mode 1 diagnosis, arriving now as a cohort design error rather than an engagement-format one. The same mistake is available at every stage of the sale, and it always produces the same result: activity you can describe and outcomes you cannot.

**Decision 3 is the one worth studying, because B is genuinely reasonable and still costs a point.** Splitting time and tracking separately is what most consultants would do, and the feedback doesn't call it wrong — it calls it *manageable*. What it costs is thinner migration data in a window already sized to the minimum two cycles. Halving two developers' migration throughput in an eight-person cohort removes roughly an eighth of the sample from the metric the whole pilot exists to move.

> 💡 **The operational detail buried in Decision 3's feedback is worth more than the point:** *"if you go this route, make sure the baselines are separated from Day 1, not retroactively applied."* This is the unrecoverable-baseline rule appearing a third time in the track — [7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-day-30-readout) for the readout, 8.1's measurability criterion for qualification, and now for mid-pilot scope changes. **If you accept a scope expansion, you have accepted a second baseline capture, and it has to happen that day.** A retroactively constructed baseline is an invented one, and 7.2 is explicit that inventing baselines is worse than having none.

**The scoring shape is itself instructive.** A=+2, B=+1 *defensible*, C=+0. The course is distinguishing a wrong answer from a costly one, which is how these decisions actually present on an engagement — the pressure is rarely to do something obviously foolish, it is to do something reasonable that quietly degrades the evidence.

### The Course Artefact: Delivery Plan Pack

Course 8's cumulative deliverable. **Lesson 8.2 contributes the pilot design section**, in four parts:

1. **Name the cohort** — how many developers, which team, and *why they are the right owners* for the use case.
2. **Write the primary success criterion** in the format: *"[Metric] will [improve/decrease] by [threshold] compared to the Day 1 baseline by [date]."*
3. **State how the baseline will be captured** and from which system.
4. **Define scope protection** — what is explicitly out of scope for this pilot period.

💡 **The template in part 2 is the whole lesson compressed into one sentence**, and it is worth writing out for a real client rather than paraphrasing. It forces all four success criteria into a single line: metric (01), threshold (02), baseline (03 by implication) and date (04). If any slot cannot be filled, that is the design rule firing — a criterion that resists the template is a hypothesis, and you have found it before Day 1 rather than at the readout.

Part 3 — *"and from which system"* — is the clause that most often exposes a problem, because it is where *"we'll use PR cycle time"* meets *"who has admin access to the GitHub analytics, and do we have it before kickoff?"*. Keep it as a named system and a named owner, not a metric name.

### What Lesson 8.2 Leaves Out

**Who captures the baseline, and with what access.** The lesson says objective data beats self-reporting and names git, JIRA and PR analytics — but not who runs the query, under whose credentials, or when that access is requested. On [Lesson 7.1's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-steps-in-order) pre-kickoff logic this is a dependency with a lead time, and it belongs on the checklist beside identity and seats.

**What to do when the baseline period is unrepresentative.** Capturing PR cycle time for the fortnight before Day 1 is only meaningful if that fortnight was ordinary. A release freeze, a holiday period or an incident makes the baseline flattering or punishing, and neither is defensible. Take a longer historical window — a quarter of PR data, not the two weeks before kickoff — since the data already exists and costs nothing extra to query.

**The cohort size question.** Eight developers is treated as self-evidently right in both simulations without a rule for deriving it. What the lesson does supply indirectly: the cohort must be large enough that two cycles per developer produces a sample worth trusting, and small enough that every member genuinely owns the work. Below roughly five, one developer's holiday distorts the result.

**Nothing on what happens if the pilot is failing at Day 20.** Lesson 8.1 established the Day 20–25 midpoint check; this lesson designs the pilot and never returns to it. The scope protection rule implies the answer — you do not change the scope to rescue the number — but the honest options at Day 20 are to fix adoption, extend the window, or prepare an Amber readout. All three are better than a silent hope that week 4 recovers it.

### Exam Focus: Pilot Design Distinctions

- **Cohort selection is a design decision, not an availability decision.** The whole lesson turns on this sentence. "Who has capacity" is always the wrong basis.
- **Use case owners beat willing participants.** Enthusiasts produce non-extrapolating data — and note *why*: they aren't representative, **and** they have no prior baseline on the work.
- **The awareness cohort produces adoption data, not ROI data.** Same diagnosis as Mode 1, and the same three missing pieces: no ownership, no scoped baseline, nothing to present.
- **Duration comes from task cycle time — at least two complete ticket-to-merge cycles per developer.** 25–30 days is the *consequence* for typical migration work, not the rule. If a question gives you a cycle time, use it.
- **Scope creep is answered with "Phase 2", never with "no" and never with "yes".** Log it, protect the original scope.
- **A threshold is a number.** *"25% reduction in PR cycle time"* is a success criterion; *"PR cycle time improved"* is not. Expect this exact contrast as a distractor pair.
- **Existing tooling beats self-reporting** — git, JIRA, PR analytics. Objective data survives scrutiny; satisfaction scores and logged hours do not carry a business case.
- **Lines of code is a vanity metric in both simulations.** It is also a real Analytics API field, which is what makes it the tempting wrong answer.
- **The design rule: a criterion you can't measure before Day 1 is a hypothesis, not a commitment.** Paired with 8.1's qualification rule (*complexity without measurability is a risk*), these are the two sentences most likely to be quoted back on the exam.
- **Splitting a cohort across two use cases scores partial credit, not zero.** The exam distinguishes wrong from costly — and if you do split, **separate baselines from Day 1, never retroactively.**

---

## Lesson 8.3: Baseline Capture and ROI Measurement

**Objective:** capture the right baselines before Day 1, track productivity across four metric categories, and build an ROI story that holds up in a CIO readout.

> *What you don't measure before Day 1 you can't prove at Day 30.*

### The Measurement Window

**Baseline capture is the most important data collection moment in the engagement.** The ROI story is written before Day 1 — without a baseline you have an anecdote.

The failure mode is reconstructing a baseline after the fact, and the lesson's diagnosis of why that fails is the sharpest sentence in Course 8 so far:

> *"Sponsors remember the past as better or worse than it was depending on whether they want the pilot to succeed. A captured baseline is objective data. **An estimated baseline is a negotiation.**"*

That reframing is what makes the rule enforceable. "Capture your baseline early" is advice anyone can defer; "you are choosing between evidence and a negotiation" is a decision with a visible cost. It also explains why the bias runs in *both* directions — a sponsor who wants the pilot to succeed remembers a worse past, one who resents it remembers a better one, and neither is lying. Memory is not a measurement instrument.

**Three baselines, and two to three data points are enough:**

| Baseline | Nature |
|---|---|
| PR cycle time, ticket-to-merge, for the target use case | Objective |
| Self-reported hours on the specific task category | *"Objective"* — see below |
| Developer NPS or satisfaction score | Directional |

> **The measurement rule:** *a baseline captured after the pilot starts is already contaminated. Data collection is pre-work, not post-work.*

⚠️ **The lesson classifies self-reported hours as objective, and [Lesson 8.2](#simulation-the-kellner-industries-pilot-design) explicitly does not.** The exact phrase here is *"the first two are objective; the third is directional"* — which puts self-reported hours in the objective column. Kellner's Decision 2 marks the same metric down as *"self-reported, harder to audit and more susceptible to estimation bias than PR data."* Both cannot be right, and 8.2 is the one that matches the design rule about surviving scrutiny.

The workable reading is a **three-tier hierarchy**, not two categories: **auditable** (PR data from the client's tooling), **self-reported** (logged hours — useful, biased, and biased in the same direction as the sponsor's memory), and **directional** (NPS). Capture all three, because self-report and sentiment are cheap and add texture. Never let either anchor the headline. And note that self-reported hours captured at baseline suffers precisely the contamination the lesson warns about two paragraphs earlier — asking a developer how long a task category takes is asking them to estimate the past.

### The Four-Category Metrics Framework

Presented as coming from *"the Claude Code enablement playbook"*. Use it to structure both the baseline and the Day 30 scorecard.

| # | Category | Metrics | Course says: captured from |
|---|---|---|---|
| **01** | **Developer productivity** | New feature development time, prototyping velocity, **suggested code acceptance rate** | PR analytics, JIRA, sprint data |
| **02** | **Code quality** | First-pass review success rate, security fix velocity, coverage changes | PR review data, static analysis |
| **03** | **Usage and adoption** | DAU/WAU, % still using after 30 days, **hours in tool** | Claude usage analytics |
| **04** | **Sentiment and culture** | Developer NPS, qualitative feedback, other-team interest | Short surveys, 3–5 questions |

**Category 02 is the most valuable idea in the framework and the easiest to drop under time pressure.** *"Signals whether speed came at a quality cost"* is the answer to the question a sceptical engineering director will ask the moment the headline number lands — *"fine, but is the code any good?"*. A readout with a cycle-time improvement and no quality metric invites that question and cannot answer it. First-pass review success rate is the cheapest defence available: it comes from data the client already has, and if it holds flat while cycle time drops, the objection is closed before it is raised.

⚠️ **Two of the collection routes are wrong.**

**Suggested code acceptance rate is not in PR analytics, JIRA or sprint data.** It is an Anthropic metric — *"suggestion accept rate: percentage of times users accept Claude Code's code editing suggestions, including Edit, Write, and NotebookEdit tool usage"* — shown on both the Team/Enterprise and Console dashboards, and derivable from the Analytics API's `tool_actions` as `accepted / (accepted + rejected)`. It is misfiled in category 01 with a client-tooling source when it belongs to category 03's surface. This matters practically: a team that goes looking for it in JIRA will not find it, conclude it is unavailable, and drop the single most diagnostic number in the stack. ✅ [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-scorecard-metrics) already flagged this metric as the one the course's tools appeared not to surface — it does surface, just not where 8.3 says to look.

⚠️ **"Hours in tool" is real — but not from the source given.** These notes first said no time-in-tool metric existed anywhere. **That was wrong, and the surface is OTel.** `claude_code.active_time.total` is a documented metric in seconds: *"tracks actual time spent actively using Claude Code, **excluding idle time**… incremented during user interactions, such as typing and reading responses, and during CLI processing, such as tool execution and AI response generation."* It carries a `type` attribute — `"user"` for keyboard interaction, `"cli"` for tool execution and model responses.

What is wrong is the **route**: the lesson says *"captured from Claude usage analytics"*, and the dashboard and Analytics API have no such figure — they give daily active users, sessions and `num_sessions`. So a team following this table will look in the one place the metric isn't. **Hours in tool requires the [7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#deploying-otel) OTel pipeline**, which makes it the only category-03 metric with a deployment prerequisite — worth knowing before promising it to a client who hasn't stood up a collector.

💡 **The `type` split is more useful than the total.** `type="user"` is time the developer spent typing and reading; `type="cli"` is time Claude spent working. The ratio is a genuine measure of delegation depth — a developer at [Lesson 8.4's](#the-four-stage-progression) stage 1 supervises nearly everything, so user time dominates; one at stage 3 hands off larger chunks and CLI time grows. That is closer to a real plateau detector than any of the four scorecard metrics.

*(The PR cycle time finding in [8.1](#the-measurability-problem-the-lesson-creates) is unaffected — `active_time` measures time inside the tool, not ticket-to-merge elapsed time, which remains an SCM metric.)*

> 💡 **One operational detail behind category 03.** The Claude Code Analytics API's `starting_at` *"returns metrics for this single day only"*, so DAU, WAU and 30-day retention all require **one call per day plus pagination**, then stitching. The claude.ai dashboard draws those charts for you. Build the API pull only if you need the numbers inside your own reporting; otherwise the dashboard is the faster route to the same answer — the [7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-measurement-stack) "right-size the surface to the ask" rule applying again.

### Contribution Metrics: The Surface the Framework Omits

🚨 **The biggest gap in this lesson's framework, and it resolves [Lesson 8.1's](#the-measurability-problem-the-lesson-creates) commit-ratio problem outright.** Claude Code ships a **contribution metrics** feature reporting PRs and lines of code **with *and without* Claude Code assistance** — the total denominator these notes previously said did not exist.

> 🔄 **Scope correction.** These notes first called this *"the surface the course never mentions"*. That is too strong: [Lesson 8.7](#how-to-run-the-readout) lists *"GitHub contribution metrics"* among the supporting data in the Day 30 readout. So the course knows the surface exists — it simply never introduces it in **8.3, where the measurement framework is actually taught**, and routes every category-01 metric to *"PR analytics, JIRA, or sprint data"* instead. The practical effect is the same: a consultant building a measurement plan from this lesson will not find it.

| | Detail |
|---|---|
| **What it gives** | *"PRs with CC"* and *"PRs without CC"* as a daily breakdown; the same split by lines of code; **PRs with Claude Code as a percentage of all merged PRs**; PRs per user; a leaderboard toggling *PRs with Claude Code vs All PRs*; CSV export of all users |
| **How attribution works** | Anthropic matches Claude Code session activity against merged PR diffs — you do **not** build the join |
| **Setup** | GitHub admin installs the Claude GitHub app; a Claude **Owner** enables Claude Code analytics, then the **GitHub analytics** toggle, then authenticates and selects orgs |
| **Plans** | **Public beta, Claude for Teams and Enterprise.** Not available to Console/API customers |
| **Latency** | Data within ~24 hours, daily updates |
| **Coverage** | GitHub Cloud **and** GitHub Enterprise Server |

🚨 **Contribution metrics are unavailable to organisations with Zero Data Retention enabled** — *"the analytics dashboard will show usage metrics only."* That is a direct collision with [Course 6](./Developer%20Package%20-%20Course%206%20Security%20and%20Governance.md), where ZDR is the lever a regulated client reaches for first. **A ZDR client cannot have contribution metrics**, so their commit-ratio story must be built from their own SCM after all. Raise this during qualification, not after the security review has already locked ZDR in — it is a genuine trade-off between a compliance posture and a measurement capability, and the client should get to make it knowingly.

**The attribution rules matter more than the headline, because they decide what the number means:**

- **Deliberately conservative** — *"only lines and PRs where there is high confidence in Claude Code's involvement are counted"*, and the docs state plainly that the metrics *"represent an underestimate of Claude Code's actual impact."* Present it as a floor, not an estimate.
- **Code substantially rewritten by developers — more than 20% different — is not attributed.** Good hygiene, and it means a strong review culture *lowers* the reported number.
- **Only "effective lines" count**: more than 3 characters after normalisation, excluding blanks and bracket-only lines.
- **Time window: 21 days before to 2 days after the merge.** A long-lived branch started outside that window loses attribution.
- **Auto-generated files are excluded** — lock files, protobuf output, `dist/`, `build/`, `node_modules/`, test fixtures, snapshots, and any line over 1,000 characters.

⚠️ **One asymmetry to understand before quoting the percentage.** A PR is tagged *"with Claude Code"* if it contains **at least one** Claude-written line, while the lines metric counts only high-confidence lines. So *"PRs with Claude Code (%)"* is a **generous** measure sitting beside a **conservative** one. Quote the line-level figure when you need a floor you can defend; quote the PR-level figure for adoption breadth. Presenting the PR percentage as a measure of how much code Claude wrote is the misreading this design invites.

> 💡 **Merged PRs containing attributed lines are labelled `claude-code-assisted` in GitHub.** That gives a third access path alongside the dashboard and the CSV export: query the client's own GitHub for the label. Useful when the client's analysts want the data inside their existing reporting, and useful as an independent check — a CIO who can verify your number from their own systems is a CIO who stops asking where it came from.

### Closing the Loop: One Number, One Implication

**The Day 30 readout has one job: give the sponsor a number they can repeat in their next leadership meeting.**

| # | Step | Detail |
|---|---|---|
| **1** | **Lock the headline metric** | One metric, the one most directly reflecting the use case. Migration → PR cycle time. Feature build → spec-to-working-code time. State it as a before/after |
| **2** | **Add one business translation** | Convert to business language. *"PR cycle time dropped 34%"* becomes a roadmap-velocity claim. **The translation is what the CIO quotes** |
| **3** | **Build the Day 30 scorecard** | One page: use case story in a paragraph, headline metric before/after, supporting metrics from the other three categories, champion anecdotes, proposed Day 60 goal. This is the Activation Summary deck |

**"One headline number" is a discipline, not a simplification.** A readout with four co-equal metrics has no headline, and the sponsor picks their own — usually the weakest one, because it is the one that generates questions. Choosing the headline is choosing what gets repeated in a room you will not be in.

💡 **Step 3's champion anecdote is doing real work and reads like decoration.** [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-day-30-readout) established that the champion presents the results; the anecdote is what makes that presentation theirs rather than a recital of your slide. A number the champion can attach a story to is a number they will defend after you leave.

### The Translation Arithmetic Is Wrong

🚨 **The lesson's own worked example does not reconcile, and the same slip is marked correct in the simulation.**

Step 2 gives: *"PR cycle time dropped 34%"* becomes *"the engineering team can ship the equivalent of **1.4x** the features in the same sprint."*

If cycle time falls 34%, the new duration is 66% of the old, so the throughput multiplier is **1 ÷ 0.66 = 1.52x**, not 1.4x. The lesson appears to have computed `1 + 0.34 ≈ 1.3`, rounded up. The simulation repeats it: a drop from **8.2 to 5.4 days** is a 34.1% reduction and a **8.2 ÷ 5.4 = 1.52x** throughput ratio, but the answer scored +2 says *"accelerating the roadmap by roughly **35%** for this use case."*

**A percentage reduction in duration and a percentage increase in throughput are different numbers, and they diverge fast:**

| Cycle time reduction | Throughput multiplier | Throughput increase |
|---|---|---|
| 10% | 1.11× | +11% |
| 25% | 1.33× | +33% |
| **34%** | **1.52×** | **+52%** |
| 50% | 2.00× | +100% |

**The course's error is in the safe direction**, which is why it survives as a "defensible" answer: understating a gain never blows up in a readout. But it has a real cost. If the CFO divides 8.2 by 5.4 themselves — and someone always does — they get a larger number than the one you presented, and the question becomes whether you understand your own data. **Present the arithmetic, then hedge explicitly**: *"a 34% reduction in cycle time is a 1.5× throughput ratio; we're claiming roughly 35% because throughput is only cycle-time-bound if nothing else is the constraint."*

⚠️ **That hedge is the substantive point, and the lesson never makes it.** Cycle time converts to delivered throughput **only if cycle time is the binding constraint**. If the team is capacity-bound, WIP-limited, or waiting on review, QA or a deployment window, halving cycle time yields far less than 1.52×. So *"roughly 35%"* may be the right number to present — but for a reason the course does not give, and one you should be able to state when asked. Naming the constraint is what makes the hedge look like rigour instead of arithmetic trouble.

### Simulation: The Voxfield ROI Review

> **Voxfield** — enterprise SaaS, 30-day pilot on new feature development velocity, Day 28, data in. Three decisions, 6 points. **Scored 6/6.**

| # | The decision | Chosen | Verdict |
|---|---|---|---|
| **1** | Headline metric. (A) **PR cycle time 8.2 → 5.4 days, 34%**, (B) satisfaction 6.2 → 7.8, (C) lines of code +55% | **A** | ✓ **Correct, +2.** *"Objective, directly tied to the use case, and it exists in existing tooling. The CIO can verify it independently"* |
| **2** | Business translation. (A) *"developers are 34% more productive"*, (B) *"transforming our engineering culture"*, (C) **ships in 5.4 days what took 8.2 — roughly 35% roadmap acceleration for this use case** | **C** | ✓ **Correct, +2** — though the number is understated; see above |
| **3** | Expansion. (A) **same use case to 20 developers plus one new use case with its own baseline**, (B) all 60 immediately, (C) another 30-day pilot with the same 8 | **A** | ✓ **Correct, +2.** *"The original ROI story continues to build evidence while Phase 2 starts clean"* |

**Decision 1's distractor set is the whole course in miniature.** Lines of code rises **55%** — the largest number on the page and the one a nervous consultant reaches for. It is the third appearance of the LOC vanity trap (Arvana Decision 2, Kellner Decision 2, now here), and the course is hammering it because the metric is genuinely available, genuinely large, and genuinely meaningless. *"More code faster doesn't mean faster feature delivery."*

**Decision 2's option A is the more instructive wrong answer.** *"Developers are 34% more productive"* fails not because it is too bold but because it **generalises from one signal to the whole person** — PR cycle time on one use case is not total productivity, and the claim is falsifiable by anyone who looks at anything else the team does. Option C's *"for this use case"* is the entire difference between a defensible claim and an indefensible one. Scope is what makes a business translation survive.

**Decision 3 closes the cohort thread that ran through 8.1 and 8.2.** *"Expand the same use case to 20 developers, plus one new use case with its own baseline"* is a controlled expansion that keeps the original ROI story accumulating while Phase 2 starts clean — and it is the point at which the course and [Anthropic's published guidance](#the-cohort-tension-worth-resolving) converge. The single owning cohort was right for Phase 1 because attribution mattered most; breadth arrives at Phase 2 because repeatability matters next. The two views were never in conflict — they were sequenced.

Option B is the awareness-cohort error for the third time — *"broad but thin"*. Option C is the one worth naming as a distinct failure: **doing the work again instead of deciding.** *"The data is sufficient. Delay risks losing sponsor momentum."* A pilot that produced a clean result and is followed by another pilot tells the sponsor you do not trust your own evidence.

### The Course Artefact: ROI Scorecard Section

**Lesson 8.3 contributes the ROI scorecard section** of the Delivery Plan Pack:

1. **Name the headline metric** and state the Day 1 baseline value.
2. **Write the business translation** in one sentence — how the metric maps to roadmap velocity, engineering capacity or cost.
3. **List three supporting metrics** drawn from the four categories.
4. **Draft the Day 30 scorecard structure** — use case story, headline before/after, supporting metrics, one champion anecdote, Day 60 goal.

💡 **Part 3 pairs with [Lesson 8.2's](#the-course-artefact-delivery-plan-pack) criterion template, and the pairing is the artefact's real design.** 8.2 forces the headline into *"[Metric] will [improve/decrease] by [threshold] compared to the Day 1 baseline by [date]"*; 8.3 requires three supporting metrics from *different* categories. Together they prevent the two commonest scorecard failures — a headline with no threshold, and four metrics from the same category dressed up as corroboration. Take one from productivity, one from quality, one from adoption or sentiment; three productivity metrics are one metric measured three ways.

### What Lesson 8.3 Leaves Out

**Contribution metrics** — the one Anthropic surface purpose-built for the ROI question this lesson exists to answer. [Lesson 8.7](#how-to-run-the-readout) names it in passing as readout supporting data, but nothing anywhere covers its GitHub setup path, its Owner-role requirement, its conservative attribution rules or its ZDR exclusion. Covered above.

**Who owns baseline capture, and when the access is requested.** Third lesson running with this gap. The lesson says capture before kickoff; it never says that the GitHub app install needs a *GitHub* admin, the analytics toggle needs a Claude **Owner**, and contribution data takes ~24 hours to appear. Three parties and a day of latency is a pre-kickoff plan, not a Day 1 task.

**How long a baseline window should be.** *"Before Day 1"* fixes the deadline and not the duration. Two weeks of PR data straddling a release freeze or the December holidays produces a flattering baseline and an indefensible improvement. Pull a quarter of history — it already exists and costs nothing more to query — and check it for anomalies before locking the number.

**What to do when the headline metric moves the wrong way.** The lesson assumes a good result throughout, and every simulation hands you strong data. The [Lesson 7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-day-30-readout) rule applies and should be carried across: name the gap, bring a plan, and never present all-Green. An honest Amber readout with a diagnosis earns the next meeting; a headline metric quietly swapped for a friendlier one does not survive the first follow-up question.

**Statistical honesty.** Eight developers over 30 days is a small sample, and 8.2 sized it to a minimum of two cycles each. Cycle-time distributions are skewed — one abandoned PR distorts a mean badly — so use the **median**, and say which you used. A CIO who discovers the 34% was a mean over sixteen data points will discount everything else in the deck.

### Exam Focus: ROI Measurement Distinctions

- **The measurement rule: a baseline captured after the pilot starts is already contaminated.** Data collection is **pre-work**. Paired with 8.1's qualification rule and 8.2's design rule, these are the three sentences most likely to be quoted back.
- **"An estimated baseline is a negotiation"** — the reason reconstruction fails is sponsor memory bending toward the desired conclusion, in *either* direction.
- **Three baselines: PR cycle time (objective), self-reported hours, developer NPS (directional).** Note the internal contradiction — 8.3 calls self-reported hours objective, 8.2 marks it down for estimation bias. **8.2's reading is the safe one**; treat it as a three-tier hierarchy.
- **Four categories: developer productivity, code quality, usage/adoption, sentiment and culture.** Code quality is the one that answers *"did speed cost us quality?"* — the question a sceptical engineering director always asks.
- **The readout has one headline number and one business translation.** Four co-equal metrics means the sponsor picks the headline, and they will pick the weakest.
- **Scope the translation.** *"Developers are 34% more productive"* over-generalises from one signal; *"…for this use case"* is what makes it defensible.
- **Lines of code is the vanity metric in all three simulations** — and always the biggest number on the page.
- **Expansion after a strong pilot: same use case wider, plus one new use case with its own baseline.** Not everyone at once (broad but thin), and not another pilot (the data is sufficient; delay loses momentum).
- 🚨 **Two client-facing corrections:** *"hours in tool"* is real but comes from **OTel** (`claude_code.active_time.total`, seconds, idle excluded), **not** from *"Claude usage analytics"* — so it needs a collector deployed; and **suggestion accept rate comes from Claude's analytics, not from JIRA or PR data.**
- 🚨 **Know contribution metrics even though this lesson's framework omits them** (8.7 names them only in passing) — PRs and lines **with and without** Claude Code, Team/Enterprise beta, Claude GitHub app, Owner role, deliberately conservative, and **blocked entirely by ZDR**.

---

## Lesson 8.4: The Adoption Curve

**Objective:** read the adoption curve, recognise the two dynamics unique to AI tool rollouts, and know when to intervene and when to let it run.

> *Adoption is a curve. Every pilot follows it.*

### The Four-Stage Progression

The lesson calls it a three-phase curve and then lists four stages. Take the four.

| Stage | When | What it looks like |
|---|---|---|
| **1 · Supervised use** | Week 1 | Manual approval for every action. Developers building trust in the output and calibrating prompting style. **Velocity is often slower than without Claude — this is expected. Don't intervene on velocity in Week 1** |
| **2 · Increasing autonomy** | Weeks 2–3 | Approving actions in advance, running Claude on larger chunks. Plan mode usage rises; some explore auto-accept on low-risk tasks. **This is where CLAUDE.md quality starts to matter** |
| **3 · Agentic mode for defined task classes** | Weeks 3–4 | Specific task types identified where output is reliable, handed off with minimal supervision. **PR cycle time improvement becomes visible here** |
| **4 · Institutionalised pattern** | Day 30+ | Routine, not experimental. Informal team norms about what to delegate, how to supervise, how to brief Claude for new task types. **The target state — it can't be forced earlier** |

**"The phases don't vary much by client; the duration and depth vary a lot."** That is the sentence to carry, because it makes the curve a diagnostic rather than a schedule. If a client is at stage 1 in week 3 you know exactly what is wrong and what the intervention is. If you expected everyone at stage 3 by week 3, you have a plan, not a diagnosis.

⚠️ **Note the timing collision with the measurement window.** PR cycle time — the headline metric in every Course 8 simulation — only becomes visible at **stage 3, weeks 3–4**. [Lesson 8.2](#the-four-scoping-decisions) sizes the pilot at two complete ticket-to-merge cycles. So a 30-day pilot may collect its headline metric across only the final week or two of the window, from a cohort that reached stage 3 at different times. This is the strongest argument in Course 8 for **using the median rather than the mean**, and for treating a flat week-2 number as uninformative rather than bad.

### The Curve Is Instrumented

💡 **The lesson describes this progression as something you observe socially. It is directly measurable, and the course never says so.**

The four stages map onto Claude Code's **permission modes**, and mode changes are emitted as OTel events. Current documented modes:

| Mode | Behaviour | Curve stage |
|---|---|---|
| `default` | Prompts on first use of each tool | Stage 1 |
| `plan` | Reads files and runs read-only commands to explore; doesn't edit source | Stage 2 |
| `acceptEdits` | Auto-accepts file edits and common filesystem commands in the working directory | Stage 2–3 |
| `auto` | Auto-approves tool calls **with background safety checks that verify actions align with your request** | Stage 3 |
| `dontAsk` | Auto-*denies* anything not pre-approved | — |
| `bypassPermissions` | Skips prompts almost entirely | *Not a curve stage — see below* |

[Lesson 7.5](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#three-access-patterns) established that **`claude_code.permission_mode_changed`** carries `from_mode`, `to_mode` and `trigger`. That means the transition from supervised to autonomous use — the exact thing this lesson asks you to read from behaviour and anecdote — **arrives as a timestamped event per developer**. A client already running the OTel pipeline from [7.2](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#deploying-otel) can chart the adoption curve directly instead of inferring it, and can spot a plateau on the day it starts rather than at the Day 16 touchpoint.

🚨 **Two corrections to the lesson's vocabulary.** There are **six** permission modes, not the two it names — and `auto`, which it never mentions, is the better stage-3 target than `bypassPermissions`, because it auto-approves *with* background safety checks. **`bypassPermissions` is not an adoption milestone at all**: [Course 6](./Developer%20Package%20-%20Course%206%20Security%20and%20Governance.md) treats a switch into it as a security event worth alerting on, and `permissions.disableBypassPermissionsMode` exists precisely to prevent it. If a client's developers "progress" into bypass mode, that is a governance failure being mistaken for maturity. `disableAutoMode` is the equivalent lock for `auto`.

### Two Dynamics Unique to AI Rollouts

> *Treat Claude Code like a SaaS rollout and you'll misread the early data and intervene at the wrong moments.*

**The Week 1 dip — velocity slows before it accelerates.** Developers are learning an interaction model, not a tool: the prompting loop, the supervision decisions, the judgement about what to delegate. Usage looks low and output looks inconsistent. *"This is not a signal to intervene with training. It's a signal that calibration is happening."*

**The plateau effect — usage stabilises at sub-optimal levels without a catalyst.** After the dip, many developers find a comfortable level and **stop experimenting**. They learn one or two delegation patterns that work and stick to them. Without champion intervention or a structured Week 2/3 session, *"plateau can look like adoption but the ceiling is much lower than it should be."*

> **The adoption rule:** *a developer who has stopped experimenting is not a success story. **Plateau is not adoption.***

**These two dynamics generate opposite errors, and that is why they are taught together.** The dip punishes intervening too early; the plateau punishes intervening too late. Both present as *"usage is lower than I expected"*, and the correct response is opposite in each case. **The discriminator is time, not the metric** — the same flat number means "leave it alone" in week 1 and "act today" in week 3.

💡 **The plateau is the more dangerous of the two because it is invisible on the standard scorecard.** [Lesson 7.2's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-scorecard-metrics) four metrics — DAU, sessions per day, retention, cost — would all read healthy for a plateaued team. They measure *whether* developers are using Claude Code, never *how ambitiously*. What distinguishes plateau from progress is the **permission mode distribution** and the trend in **task size**, neither of which is on the scorecard. This is the clearest case in the track for adding a fifth metric.

### When to Intervene

**The test:** is the developer stuck on a **Claude Code problem** or a **workflow design problem**?

| Symptom | Diagnosis | Response |
|---|---|---|
| Can't get Claude to do what they want — hallucinated output, prompt failures, context issues | **Technical** | Help now |
| Doing the same tasks they always did, with Claude as a faster autocomplete | **Workflow design** | The delegation pattern needs rethinking, not the prompting technique |

**The intervention map by week:**

| Week | Interventions | Watch for |
|---|---|---|
| **1** | Technical calibration, CLAUDE.md setup, **first CLAUDE.md commit**. *Don't push for velocity* | The dip — expected |
| **2** | Delegation pattern review, plan mode encouragement, Code 201 session | **Plateau** |
| **3** | Auto-accept for defined task classes, hook configuration, agentic task structuring | Teams still climbing **vs** teams that plateaued |
| **4** | Document the usage patterns — what worked, what broke, what the CLAUDE.md should say that it doesn't yet | — |

**The technical-versus-workflow test is the most transferable idea in the lesson**, because the two failures present identically in a status meeting. Both sound like *"it's not really helping."* The distinction is whether the developer is failing to get the output they want, or getting exactly the output they want on tasks that were never worth delegating. The second is invisible to anyone monitoring quality, because the quality is fine.

💡 **Week 1's "first CLAUDE.md commit" is doing more work than its position suggests.** It is a *commit*, not a file — the point is getting the team into the habit of treating project memory as maintained code rather than one-off setup. [Lesson 8.6](#lesson-86-the-six-failure-modes) makes an unmaintained CLAUDE.md one of the six failure modes, and the habit that prevents it is established here, in week 1, by a consultant who is still in the room.

### Simulation: The Helios Software Day 16

> **Helios Software** — Day 16 of a 30-day pilot, 10 developers, Java-to-Kotlin migration. Three decisions, 6 points. **Scored 6/6.**

| # | The decision | Chosen | Verdict |
|---|---|---|---|
| **1** | PR cycle time flat vs baseline; developers averaging **45 minutes a day** in Claude Code; prompting patterns unchanged since Week 1. (A) adoption is failing, (B) **plateau — needs a Code 201 session**, (C) too early to conclude | **B** | ✓ **Correct, +2.** *"Flat PR cycle time with consistent usage is the plateau signature"* |
| **2** | (A) **Code 201 on plan mode and auto-accept for low-risk migration subtasks**, (B) share what other teams achieve, (C) daily standups | **A** | ✓ **Correct, +2.** *"Monitoring doesn't change behaviour. The plateau is a workflow design problem, not a visibility problem"* |
| **3** | Priya is down 40% from baseline; the rest are at plateau. (A) **30-minute peer demo of her CLAUDE.md, delegation patterns and two before/after PRs**, (B) feature her in the CTO report, (C) individual mentoring | **A** | ✓ **Correct, +2.** *"Not a success story, a replicable method"* |

⚠️ **Decision 1's "45 minutes per day" is obtainable, but only from OTel.** These notes first called it unmeasurable; that was wrong. `claude_code.active_time.total` reports exactly this — active time in seconds, idle excluded. What the scenario doesn't say is that the figure requires a **deployed collector**, so a client running only the dashboard and the Analytics API cannot produce it. Assume the OTel pipeline is in place and Decision 1's data is entirely realistic. Without it, reach the same plateau diagnosis from **sessions per developer per day plus an unchanged permission-mode distribution**.

**Option C is the trap the lesson was built to prevent, and its rebuttal is the sharpest line in the simulation:** *"Day 16 is not too early. This is exactly when plateau becomes visible. Waiting until Day 25 leaves insufficient time to intervene."* Patience is the correct response to the Week 1 dip and the wrong response to a Day 16 plateau — the same instinct, right once and wrong once, which is precisely why the two dynamics are taught as a pair.

**Decision 2's option C — "increase check-in frequency to daily standups" — deserves naming as a category error.** *Monitoring doesn't change behaviour.* Adding observation to a workflow-design problem produces a better-documented plateau. It is the same instinct as [Lesson 7.2's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-scorecard-metrics) warning about scorecards that report colours without interpretation: measurement is not an intervention.

**Decision 3 is the bridge into champion enablement.** The feedback's distinction — *"not a success story, a replicable method"* — is what separates a peer demo from a testimonial. Priya's **specific CLAUDE.md and specific delegation patterns** are the transferable artefact; her 40% is only the reason to listen. Option B fails for the same reason a CTO report never changes a team's behaviour: it addresses the sponsor, not the practitioners. Option C fails on arithmetic — ten one-to-ones costs Priya ten sessions to reach the same ten people one group demo reaches once.

### What Lesson 8.4 Leaves Out

**How to detect a plateau without asking.** The lesson's signals are qualitative — *"prompting patterns haven't changed"* — which requires someone watching closely enough to notice. The measurable version is above: permission-mode distribution, sessions per developer, and the trend in accepted lines per session.

**What plateau looks like at team level versus individual level.** Priya breaking out while nine developers stay flat is not a team plateau; it is a distribution. The interventions differ — a team-wide Code 201 is right for the former, targeted coaching for the latter — and the lesson treats plateau as though it were uniform.

**Anything about developers who never leave stage 1 by choice.** Some developers will decline the workflow change, which [Lesson 8.1](#the-four-qualification-criteria) called the developer-readiness criterion and treated as a pre-pilot filter. Mid-pilot it reappears as an individual, and the honest position is that this is a client-side management question, not a coaching one.

**The relationship between plateau and CLAUDE.md quality.** Stage 2 is where *"CLAUDE.md quality starts to matter"*, and [8.6](#lesson-86-the-six-failure-modes) makes an unmaintained CLAUDE.md a cause of regression **back** to supervised mode. So a plateau may be a symptom of thin project memory rather than of delegation habits — and a Code 201 session aimed at technique will not fix it. Check the CLAUDE.md before booking the training.

### Exam Focus: Adoption Curve Distinctions

- **Four stages: supervised (Wk 1) → increasing autonomy (Wk 2–3) → agentic for defined task classes (Wk 3–4) → institutionalised (Day 30+).** The phases are consistent across clients; **duration and depth vary**.
- **Don't intervene on velocity in Week 1.** The dip is calibration, not failure — developers are learning an interaction model, not a tool.
- **Plateau is not adoption.** *"A developer who has stopped experimenting is not a success story."* Usage can be real and the ceiling still unraised.
- **The dip and the plateau generate opposite errors and look identical.** The discriminator is **time**: the same flat number means "wait" in Week 1 and "act" at Day 16.
- **The intervention test: Claude Code problem (technical — help now) or workflow design problem (rethink the delegation pattern).** "Claude is just faster autocomplete" is always the second.
- **Monitoring is not an intervention.** More standups produce a better-documented plateau.
- **Peer demonstration is the highest-leverage adoption lever** — and it must transfer a **replicable method** (the CLAUDE.md, the delegation patterns, before/after PRs), not a success story. One group demo beats ten one-to-ones.
- **Day 16 is not too early to call a plateau** — waiting to Day 25 leaves no time to act inside the measurement window.
- ⚠️ **Client-facing:** the *"45 minutes per day"* **is** measurable — `claude_code.active_time.total` — but **only via OTel**, not the dashboard or Analytics API. Without a collector, diagnose plateau from sessions per developer and the permission-mode distribution.
- 🚨 **`bypassPermissions` is not a maturity stage.** Six modes exist; `auto` — auto-approval *with* background safety checks — is the right stage-3 target, and Course 6 treats a bypass switch as a security event.

---

## Lesson 8.6: The Six Failure Modes

**Objective:** recognise the six failure modes that appear consistently across Claude Code deployments, spot each before Day 30, and know the specific action that prevents it.

> *Most deployments don't fail on the technology. They fail on the handoff.*

⏳ **Lesson 8.5 (Champion Enablement) has not been filed** — its notes never arrived. It is referenced repeatedly below and supplies the Delivery Plan Pack's fourth section. Send the notes and it slots in ahead of this lesson.

### The Six Modes and Their Preemptions

**None of these failures are technical.** Every one is a process gap that appears before Day 30 and compounds after the consultant leaves.

| # | Failure | What it looks like | Preemption |
|---|---|---|---|
| **1** | **No baseline captured** | The ROI case falls apart at the readout — no before state, no defensible number, renewal can't land | **Baseline sprint in the week before kickoff. Non-negotiable** |
| **2** | **Champion not identified** | Adoption drops sharply **30–60 days after the engagement ends**. Nobody owns the CLAUDE.md, new developers aren't onboarded, the deployment **decays to zero within a quarter** | **Name the champion by Day 15**; begin handoff preparation in Phase 2 |
| **3** | **Use case too marginal** | Metrics flat at Day 30 *despite high usage*. The sponsor expected transformation and saw increments. **Renewal fails on scope, not execution** | Run the structural-vs-marginal qualification from [8.1](#marginal-gain-vs-structural-gain) before scoping |
| **4** | **Supervised mode stagnation** | Usage low or plateaued after week one. Developers call the tool *"slow"* or *"not useful"*. No productivity story at Day 30 | Weekly CoE touchpoint with usage review; workflow-fit coaching for stalled developers |
| **5** | **CLAUDE.md not maintained** | Claude reverts to generic behaviour as the codebase evolves past what the file describes. Trust erodes, developers stop delegating complex work, **adoption regresses to supervised mode** | **Weekly CLAUDE.md review as a named champion responsibility**; include it in the champion plan artefact |
| **6** | **Readout not tied to business outcome** | Usage metrics and testimonials, no business translation. The CIO disengages, **the conversation moves to cost rather than value**, renewal stalls in procurement | Align the CIO narrative with the sponsor in week one, using [8.3's](#closing-the-loop-one-number-one-implication) framework |

**Every failure mode is the negative image of an earlier lesson**, which is what makes this the course's synthesis lesson rather than new material: 1 is 8.3's measurement rule, 3 is 8.1's qualification filter, 4 is 8.4's plateau, 6 is 8.3's business translation. Only **2 and 5 are new**, and both are handoff failures — which is the lesson's thesis stated structurally.

🚨 **Failure 3 is the one that costs the most and looks like success the longest.** *"Metrics look flat at Day 30 even with high usage"* — every adoption signal is green, the developers are happy, and the renewal fails anyway. **The qualification error is unrecoverable by execution**, because no amount of delivery quality converts a marginal use case into a structural result. It is also the failure most likely to be blamed on the tool. This is the argument for holding the line at qualification when a client is enthusiastic about the wrong use case.

⚠️ **Failure 2's timing is the detail to carry: adoption drops 30–60 days *after* the engagement ends**, not during it. That means the pilot's own metrics cannot detect it — the deployment looks healthy at Day 30 and decays afterwards, and by the time anyone notices, the consultant has left and the renewal has already been decided. The **only** defences are structural: a named champion by Day 15 and a scheduled post-engagement health check. This is why [8.7's](#five-phases-and-their-exit-conditions) week-3 exit condition includes champion identification.

💡 **Failure 5 is the mechanism behind Failure 2, and the pairing is worth seeing.** An unmaintained CLAUDE.md is *how* a championless deployment decays: the codebase moves, the project memory doesn't, output quality falls, trust erodes, and developers regress to supervised mode. That is stage 4 running backwards to stage 1. [Course 4](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md) taught CLAUDE.md as a configuration artefact; this lesson reveals it as a **maintenance liability** — the only handover artefact that degrades if nobody touches it, precisely because the codebase around it keeps moving.

### The Four Closing Artefacts

> *If any of these four is missing at Day 30, the deployment's 90-day health is at risk. The list is short by design.*

| Artefact | Contents | Addresses |
|---|---|---|
| **Delivery Plan Pack (complete)** | All four sections: qualification, pilot design, ROI scorecard, champion plan. Anchors the renewal conversation and the Phase 2 scoping | 1, 3, 6 |
| **CLAUDE.md and command catalogue** | A populated enterprise-level CLAUDE.md, **at least one repo-specific CLAUDE.md** for the pilot project, and a catalogue of **3–5 documented commands** | 5 |
| **Day 30 readout vs success criteria** | Headline number, supporting data, CIO narrative — **in the client's hands 48 hours before the showcase, not distributed during it** | 6 |
| **Named champion with documented escalation path** | A person, a role description, a clear line to the consultant for out-of-scope issues, and **the 30-day post-engagement check-in date documented before you leave** | 2 |

💡 **"Enterprise-level CLAUDE.md" plus "at least one repo-specific CLAUDE.md" is the memory hierarchy from [Lesson 4.2](./Developer%20Package%20-%20Course%204%20Configuration%20and%20Customisation.md) arriving as a deliverable.** Worth being precise on a client call: the enterprise file is the **managed policy CLAUDE.md** at the system path, or the `claudeMd` key inside `managed-settings.json`; the repo file is committed with the code. They **concatenate rather than override**, so the enterprise file carries standards that apply everywhere and the repo file carries what is true of that codebase. Shipping only the repo file leaves nothing for the next project; shipping only the enterprise file leaves Claude generic in the one repository the pilot measured.

**The 48-hour rule is the artefact requirement most often broken and the cheapest to honour.** A readout handed out in the room is read in the room, which turns a business-case presentation into a document review. Sent 48 hours ahead, the sponsor arrives with questions, has had time to react privately to a disappointing number, and — the actual point — has had the opportunity to socialise the headline before the meeting.

### Scenario: Which Items Put This Deployment at Risk?

> Day 30 readout is two days away on a 12-developer pilot. Select the **3 items** indicating renewal risk. **Scored 3/3.**

| Item | Risk | Why |
|---|---|---|
| **No baseline captured** — pre-pilot collection deferred to week one of the pilot | 🚨 **HIGH** | The ROI case has no before state to anchor to. Failure 1 |
| **No champion identified as of Day 28** | 🚨 **HIGH** | The deployment has no owner after Day 30. Failure 2 |
| **No custom commands built; CLAUDE.md exists but catalogue is empty** | 🚨 **HIGH** | The handoff lacks the configuration infrastructure the champion needs to maintain quality |
| Four of 12 developers still in supervised mode at Day 28 | ✅ Low | *"Normal pilot variance"* — expected, not a renewal risk |
| PR cycle time improved **20%** vs baseline for the migration cohort | ✅ Low | A good result that **should anchor the CIO narrative** |
| Three developers at high weekly session counts | ✅ Low | **Champion candidates**, not a risk signal |

**The scenario's real skill is not spotting the risks — it is refusing to flag the distractors**, and each is a specific discipline:

- **Four of twelve still supervised at Day 28** tests whether you have internalised [8.4's](#the-four-stage-progression) curve. A third of a cohort at stage 1 in week 4 looks alarming and is normal; the lesson is explicit that depth varies by developer. Flagging it is treating a distribution as a failure.
- **20% PR cycle time improvement** tests whether you can recognise a good result. It is a strong, defensible, structural number — and note that it is smaller than Voxfield's 34%, which is the point. A consultant conditioned by simulations to expect a third may read 20% as underperformance.
- **Three high-usage developers** tests [8.4's](#simulation-the-helios-software-day-16) Priya lesson: high usage is where champions come from. This item is not merely "not a risk" — it is **the mitigation for the risk two rows above it**, and a Day 28 engagement with no champion and three obvious candidates has a solvable problem.

⚠️ **The empty command catalogue as a HIGH risk is the most debatable judgement in Course 8**, and worth being able to argue either way. Against: it is a configuration gap, not a business-case gap, and a champion with a good CLAUDE.md can write commands later. For — and this is the course's position, consistent with its own artefact list requiring 3–5 documented commands: commands are how a delegation pattern becomes **institutional rather than personal**. An undocumented pattern lives in the head of whoever discovered it and leaves when they move team. On a client call, argue it as **handoff infrastructure**, not as configuration completeness.

### What Lesson 8.6 Leaves Out

**What to do when a failure mode has already occurred.** Every entry gives a preemption and none gives a remediation, yet the scenario presents a Day 28 engagement with three of them live. The honest answers differ sharply in cost: no champion at Day 28 is **recoverable** (three candidates are visible in the same data); no baseline at Day 28 is **not** — 7.2's rule stands, name the gap and present absolute progress rather than inventing a comparison.

**Any ranking among the six.** They are presented as equals. They are not: Failure 3 is unrecoverable by execution and decided before Day 1, while Failure 6 can be fixed in the week before the readout. A triage order matters when you inherit a troubled engagement.

**Who pays for the pre-kickoff baseline sprint.** *"Non-negotiable"* is a strong claim about work that happens before the engagement formally starts, and on a fixed-fee activation somebody has to absorb it. This is a commercial conversation the lesson doesn't have.

**The 90-day health check has no owner.** The artefact list requires the date to be documented before you leave; nothing says whose calendar it lands in or what happens if the champion has moved role by then.

### Exam Focus: Failure Mode Distinctions

- **None of the six failure modes is technical.** If an option blames the tool, the model, or the configuration, it is wrong.
- **Champion not identified → adoption drops 30–60 days *after* the engagement ends**, decaying to zero within a quarter. The pilot's own metrics cannot detect it. **Name the champion by Day 15.**
- **Use case too marginal → flat metrics *despite high usage*, and renewal fails on scope, not execution.** Unrecoverable by delivery quality.
- **Unmaintained CLAUDE.md → regression back to supervised mode.** The mechanism by which a championless deployment decays.
- **Readout without business translation → the conversation moves to cost rather than value**, and stalls in procurement.
- **Four closing artefacts: complete Delivery Plan Pack; CLAUDE.md (enterprise + repo) with 3–5 documented commands; the Day 30 readout; a named champion with an escalation path and a documented check-in date.**
- **The readout goes to the client 48 hours before the showcase**, not in the room.
- **Normal pilot variance is not risk:** some developers still supervised at Day 28, a solid-but-unspectacular improvement, and a few high-usage developers are all healthy — the last are **champion candidates**.

---

## Lesson 8.7: The 30-Day Activation Arc

**Objective:** walk the full activation arc — pre-kickoff discovery to the Day 30 showcase, the weekly rhythm that holds it together, and what a clean handoff looks like.

> *The activation arc is not a project plan with tasks. It is a rhythm with **phase gates**. Knowing when to exit each phase is as important as knowing what to do in it.*

### Five Phases and Their Exit Conditions

| # | Phase | What happens | **Exit condition** |
|---|---|---|---|
| **1** | **Pre-kickoff discovery** | Use case qualification ([8.1](#the-four-qualification-criteria)), cohort selection and availability confirmed, **baseline data collected from version control**, draft CLAUDE.md for the pilot project | Baseline captured, CLAUDE.md drafted, cohort confirmed, kickoff date set |
| **2** | **Week 1 · Onboarding sprint** | Cohort installs, connects to the approved deployment configuration from [Course 3](./Developer%20Package%20-%20Course%203%20Deployment%20Architecture.md), runs first tasks in supervised mode. **First office hours on Day 3 or 4** | Full cohort active, no installation blockers outstanding |
| **3** | **Weeks 2–3 · Active pilot** | CoE touchpoints on **Day 8 and Day 15**, usage review at each, workflow coaching for stalled developers, **champion candidate identified in week three** | **At least half the cohort past supervised mode**; champion candidate identified |
| **4** | **Week 4 · Ramp and showcase prep** | Metrics compiled against success criteria, readout and CIO narrative drafted, champion conversation and handoff prep — CLAUDE.md review, command catalogue build, escalation path documented. **Readout to sponsor 48 hours before the showcase** | Readout sent, champion briefed, four artefacts complete |
| **5** | **Day 30 · Showcase and readout** | Live demo from two or three cohort developers on real code, metrics against success criteria headline-first, renewal conversation. **Sponsor in the room — if the sponsor is not available, reschedule** | — |

**"Phase gates, not tasks" is the organising idea, and the exit conditions are where the real content sits.** Phase 3's gate — *at least half the cohort past supervised mode* — is the single most useful number in the lesson, because it converts [8.4's](#two-dynamics-unique-to-ai-rollouts) plateau from a judgement call into a threshold. Below half at the end of week 3, you have a plateau and a fortnight to act. It is also, notably, the only quantified gate in the arc.

🚨 **"If the sponsor is not available, reschedule" is the strongest instruction in Course 8, and it is easy to skim past.** Moving a Day 30 showcase is expensive and awkward, which is exactly why the lesson makes it a rule rather than a preference: a readout delivered to the sponsor's deputy is a status update, and the renewal decision is not made in the room. Every artefact, every metric, and thirty days of work exist to produce one conversation with one person. Holding it without them wastes all of it.

⚠️ **Phase 1's baseline comes "from version control", not from Claude Code** — a fourth independent confirmation of the [8.3](#the-four-category-metrics-framework) finding. Note the sequencing consequence the lesson doesn't state: the baseline must be pulled **before** the kickoff date is set, which means SCM access is needed before there is a signed engagement start. Combined with [8.6's](#lesson-86-the-six-failure-modes) *"baseline sprint in the week before kickoff, non-negotiable"*, that access request is genuinely the first task of the engagement.

💡 **Phase 2's "approved deployment configuration from Course 3" is where the whole track converges.** By the time a cohort installs, Course 2's install path, Course 3's deployment decision, Course 4's settings and CLAUDE.md, Course 5's MCP allowlist and Course 6's managed policy have all already been decided. Week 1 of the pilot is the first moment any of it is visible to a developer — which is why [7.1's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-four-steps-in-order) pre-kickoff checklist has to be complete before phase 2 opens, not during it.

### The Weekly Rhythm

> *Deployments happen once and drift. Activations have a structured weekly cadence that holds the adoption curve in place.*

| | **CoE touchpoint** | **Office hours** |
|---|---|---|
| **Length** | 30 minutes | 60 minutes |
| **Led by** | Consultant | Consultant → champion (see below) |
| **When** | Day 8 and Day 15 | Weekly, first session Day 3–4 |
| **Who attends** | The **champion candidate or engineering lead** — *not the full cohort* | Open attendance |
| **Agenda** | Fixed: review last week's usage data, identify developers stuck in supervised mode, agree **one concrete coaching action per stalled developer**, check the CLAUDE.md for needed updates | **None.** Developers bring real tasks, real friction, real code |
| **Output** | *"A specific intervention or a green light to proceed"* | — |

**The office hours progression is the lesson's best idea and the one most likely to be skipped under time pressure:**

> Session 1 — consultant-led. Session 2 — **champion co-facilitates**. Session 3 — **champion runs it, consultant observes**.
>
> *"This is the primary handoff mechanism: not a conversation about owning office hours, but doing it while still supported."*

That sentence is the answer to [8.6's](#lesson-86-the-six-failure-modes) Failure 2. A champion named on a slide is a nomination; a champion who has run the session twice with the consultant in the room is a demonstrated capability, and the difference shows up 30–60 days later when nobody is there to catch a stumble. **Handoff is a rehearsal, not a document** — and it has to start by session two, which means the champion must be identified well before phase 3's week-three gate.

⚠️ **The two touchpoints have deliberately opposite designs, and understanding why makes both work.** The CoE touchpoint is **tight, agenda-fixed, small, and must produce a decision**; office hours are **open, agenda-free, and must not**. Running office hours to an agenda kills the thing it exists for — developers bringing problems they haven't articulated yet. Running the CoE touchpoint without one turns a 30-minute decision meeting into a status call. The commonest failure is letting them converge into two similar-looking weekly meetings.

💡 **"Both touchpoints should be calendar items with video links created before the kickoff meeting."** The stated reason is the good one: *"scheduling them after kickoff introduces friction and signals that the structure is not fixed."* A meeting scheduled after the engagement starts is negotiable by definition. **Treat them as immovable until the Day 30 showcase is complete.**

### How to Run the Readout

> *The Day 30 showcase is not a project update. It is a business case presentation with a live demo.* Three parts, thirty minutes, sponsor in the room.

| Part | Time | Contents |
|---|---|---|
| **1 · Live demo** | 10 min | Two or three cohort developers on a **real task from the pilot**. Not a script, not a recording. *"Real code, real friction, real workflow"* |
| **2 · Metrics readout** | 10 min | **Headline number first** — *"PR cycle time dropped 36% for the migration cohort over 30 days."* Then adoption metrics, **GitHub contribution metrics**, developer sentiment. Every metric framed against the pre-agreed success criteria |
| **3 · Renewal conversation** | 10 min | Phase 2 shape, who the champion is, the 90-day health check, **a specific next step**. *"The sponsor should leave the room with a decision to make, not a follow-up to schedule"* |

🚨 **Demo selection is a stated rule and an easy mistake:** *"pick developers who are at Stage 3 or 4 on the adoption curve. Stage 1 developers demo supervised mode interactions, which undersell the capability."* The instinct is to pick a representative developer for honesty's sake; the lesson says pick a **capable** one, because you are demonstrating what the tool becomes, not what the median currently is. The adoption curve from [8.4](#the-four-stage-progression) is what makes this selectable at all — you need to know who is at which stage.

**"The rawness is the point"** is the counter-intuitive half, and the two rules resolve together: a *polished* demo from a stage-3 developer is a sales pitch, while an *unpolished* one shows the sponsor *"what a developer's day looks like six weeks after deployment."* Pick the capable developer, then don't rehearse them.

⚠️ **"If the criteria weren't met, name them and explain why before the sponsor asks"** is [Lesson 7.2's](./Developer%20Package%20-%20Course%207%20Administration%20and%20Measurement.md#the-day-30-readout) honest-Amber rule reappearing at the last possible moment. Volunteering a miss costs a minute; being caught in one costs the renewal. And note the ordering — **before the sponsor asks** — because the same information delivered thirty seconds later reads as a concession rather than a briefing.

✅ **Part 2's *"GitHub contribution metrics"* is the course's only acknowledgement of the surface [8.3's](#contribution-metrics-the-surface-the-framework-omits) framework omits.** It is listed as supporting data with no explanation of what it is, where it comes from, that it needs the Claude GitHub app and an Owner-enabled toggle, or that ZDR blocks it outright. A consultant who reaches this slide without having read the analytics documentation will be promising a client a metric they have not enabled — and enabling it takes a GitHub admin, a Claude Owner, and ~24 hours.

**Part 3's *"a decision to make, not a follow-up to schedule"* is the sentence that defines the whole arc.** Everything upstream — the qualification filter, the locked scope, the captured baseline, the champion rehearsal — exists so that this conversation can end in a decision rather than another meeting. It is also the cleanest statement of why [8.6's](#lesson-86-the-six-failure-modes) Failure 6 is fatal: a readout with no business translation cannot produce a decision, only a follow-up.

### The Bonus Artefact: Sample Activation Plan

1. **Map the five phases to real calendar dates** for the client's engagement window. Assign an **exit condition owner** for each phase — usually the consultant for phases 1 and 5, the **champion candidate for phases 2–4**.
2. **Schedule the CoE touchpoints (Day 8, Day 15) and the office hours series before the kickoff meeting.** Treat them as immovable; calendar links go in the kickoff deck.
3. **Draft the Day 30 showcase agenda in Week 4** — three parts, thirty minutes, sponsor confirmed. Readout sent 48 hours ahead.

💡 **Item 1 quietly contains the strongest handoff mechanic in the course.** Making the **champion candidate** the exit-condition owner for phases 2–4 means they are accountable for the pilot's progress gates from week one — before the formal handoff, while the consultant is still there to support them. That is the office hours progression applied to the whole arc, and it converts "champion" from a title conferred at Day 30 into a role performed for three weeks first.

### What Lesson 8.7 Leaves Out

**Phase 1 has no duration.** Every other phase is dated; discovery is *"pre-kickoff"*. Yet it contains baseline capture, cohort confirmation, a drafted CLAUDE.md, and — from [8.3](#what-lesson-83-leaves-out) — a GitHub app install requiring a GitHub admin and a Claude Owner, with ~24 hours of data latency. That is a week of elapsed time with three parties in it, and the lesson gives it no calendar space.

**No contingency when a phase gate fails.** The gates are stated as conditions and never as decisions. *"At least half the cohort past supervised mode"* — and if it is a third at the end of week 3, does the pilot extend, does the readout reframe, or does it proceed and report Amber? [8.4](#when-to-intervene) supplies the intervention; nothing supplies the decision.

**The 90-day health check appears in three lessons and is specified in none.** It surfaces in 8.6's artefact list, 8.7's renewal conversation, and by implication in the champion plan — always as a date to document, never as a scope, an owner, or a commercial arrangement. It is the one commitment that extends past the engagement, and it is the least defined thing in the course.

**Nothing on what phase 2 actually contains.** The renewal conversation names *"broader cohort, additional use cases, or deeper integration"*, which is 8.3's Voxfield Decision 3 in three words. Given that the whole arc exists to earn a Phase 2, its shape being left to a bullet list is a real gap.

### Exam Focus: Activation Arc Distinctions

- **Five phases with exit conditions, not tasks.** Discovery → onboarding sprint (Wk 1) → active pilot (Wk 2–3) → ramp and showcase prep (Wk 4) → Day 30 showcase.
- **The only quantified gate: at least half the cohort past supervised mode by the end of week 3**, plus a champion candidate identified.
- **Baseline comes from version control in phase 1**, before the kickoff date is set.
- **Two touchpoints, opposite designs.** CoE: 30 min, consultant-led, fixed agenda, **champion candidate or engineering lead only — not the full cohort**, must end in a specific intervention or a green light. Office hours: 60 min, open attendance, **no agenda**, real code.
- **Office hours are the primary handoff mechanism**: consultant leads session 1, champion co-facilitates session 2, champion runs session 3 with the consultant observing. *"Not a conversation about owning office hours, but doing it while still supported."*
- **Both are calendared before the kickoff meeting** and treated as immovable — scheduling after kickoff signals the structure is negotiable.
- **Readout: three parts, ten minutes each, headline number first.** Demo with **stage 3 or 4 developers** — stage 1 undersells the capability — and don't polish it. **Name missed criteria before the sponsor asks.**
- **No sponsor, no showcase. Reschedule.** The renewal decision is not made in the room without them.
- **The sponsor leaves with a decision to make, not a follow-up to schedule.**

---

## Course 8 Wrap-Up

**The pattern across Courses 1–7 was that the course material *overstated* what a surface could do. Course 8's pattern is different, and more forgivable: it is precise about method and loose about instrumentation.**

The methodology is genuinely strong. The qualification filter, the two-cycle duration rule, the phase gates, the office hours handoff progression and the six failure modes are all sharper than the equivalent material you would find in a generic change-management playbook, and several of the rules — *"an estimated baseline is a negotiation"*, *"plateau is not adoption"*, *"a decision to make, not a follow-up to schedule"* — are quotable on a client call as they stand.

**The measurement layer is where it drifts, and it drifts consistently in one direction: the course assumes numbers exist because they are conceptually obvious.**

| The course assumes | Reality |
|---|---|
| Commit ratio is *"directly measurable"* | True — via **contribution metrics**, a surface the framework never teaches, requiring a GitHub app, an Owner toggle, and **blocked entirely by ZDR** |
| PR cycle time is a Claude metric | It is an **SCM** metric. No duration metric exists on any Anthropic surface |
| *"Hours in tool"* comes from Claude usage analytics | The metric is real — `claude_code.active_time.total` — but it lives in **OTel**, not the dashboard or the Analytics API, so it needs a deployed collector |
| Developers averaged *"45 minutes a day"* | Obtainable, from the same OTel metric. Realistic if the pipeline exists; unavailable if it doesn't |
| Acceptance rate comes from JIRA | It comes from **Claude's own analytics** |
| A 34% cycle-time cut is *"roughly 35%"* more throughput | It is **1.52×**, i.e. **+52%** |

**Four themes worth carrying out of the course:**

1. **Everything decisive happens before Day 1.** Qualification, cohort, scope, success criteria, baseline, calendar. The course's three rules — *complexity without measurability is a risk*, *a criterion you can't measure before Day 1 is a hypothesis*, *a baseline captured after the pilot starts is contaminated* — are one rule stated three times.
2. **The failure modes are process gaps, never technical ones**, and the two genuinely new ones (no champion, unmaintained CLAUDE.md) are both **handoff** failures that manifest 30–60 days after you leave, where no pilot metric can see them.
3. **Handoff is rehearsal, not documentation.** The champion runs office hours while supported and owns the phase gates for weeks 2–4. A champion named on a slide at Day 30 is a nomination.
4. **The instrumentation is real, but it is split across two estates.** Claude Code's telemetry measures **adoption** — sessions, active users, acceptance rate, permission modes, and with the GitHub app, contribution share. The client's SCM measures **outcomes** — cycle time, throughput, review quality. A readout needs both, and the access for both is a pre-kickoff dependency with a lead time.

---

**Course 8 progress**

| Lesson | Status |
|---|---|
| 8.1 Qualifying a use case | ✅ Filed |
| 8.2 Designing the pilot | ✅ Filed |
| 8.3 Baseline capture and ROI measurement | ✅ Filed |
| 8.4 The adoption curve | ✅ Filed |
| 8.5 Champion enablement | ⏳ **Notes never arrived** — referenced by 8.6 (champion plan artefact) and 8.7 (office hours handoff); send them and it slots in |
| 8.6 The six failure modes | ✅ Filed |
| 8.7 The 30-day activation arc | ✅ Filed |

**Next:** the Capstone — *"demonstrate practical competency across the core engagement workflows."*
