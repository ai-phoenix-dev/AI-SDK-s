# Developer Package — Course 1: Product Foundations

*Course 1 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 28 July 2026

---

## Table of Contents

- [Lesson 1.1: Claude Code — An Agent Built for the Codebase](#lesson-11-claude-code--an-agent-built-for-the-codebase)
  - [What Claude Code Is](#what-claude-code-is)
  - [Chat Interface vs Claude Code](#chat-interface-vs-claude-code)
  - [The Agentic Loop: Observe, Plan, Act, Verify](#the-agentic-loop-observe-plan-act-verify)
  - [Where Claude Code Runs: The Four Surfaces](#where-claude-code-runs-the-four-surfaces)
  - [Exam Focus: Key Distinctions to Remember](#exam-focus-key-distinctions-to-remember)
  - [Check Your Understanding: Questions and Answers](#check-your-understanding-questions-and-answers)
- [Lesson 1.2: Three Models, One Recommendation, and When to Deviate](#lesson-12-three-models-one-recommendation-and-when-to-deviate)
  - [The Model Family](#the-model-family)
  - [The Decision Framework](#the-decision-framework)
  - [The Effort Lever](#the-effort-lever)
  - [Exam Focus: Model Selection Distinctions](#exam-focus-model-selection-distinctions)
  - [Scenario Question: 50-Developer Rollout](#scenario-question-50-developer-rollout)
- [Lesson 1.3: Seven Paths to Claude Code, One Right Fit](#lesson-13-seven-paths-to-claude-code-one-right-fit)
  - [The Seven Paths and Three Categories](#the-seven-paths-and-three-categories)
  - [The Three-Question Deployment Picker](#the-three-question-deployment-picker)
  - [Enterprise vs Teams](#enterprise-vs-teams)
  - [The Cloud-Native Path and LLM Gateways](#the-cloud-native-path-and-llm-gateways)
  - [Seat Types and Procurement Flags](#seat-types-and-procurement-flags)
  - [Exam Focus: Deployment Distinctions](#exam-focus-deployment-distinctions)
  - [Scenario Question: Financial Services on AWS](#scenario-question-financial-services-on-aws)
- [Course Wrap-Up: Product Foundations](#course-wrap-up-product-foundations)

---

## Lesson 1.1: Claude Code — An Agent Built for the Codebase

*Lesson 1 of 3 · Product Foundations*

**Learning objective:** explain what Claude Code is, how it operates inside a repository, and why that's different from a chat interface.

### What Claude Code Is

Claude Code works **inside the codebase**, and that changes what it can actually do. Most AI tools sit outside the work — they answer questions about code you paste in. Claude Code sits inside it: it has direct access to your files, your terminal, and your project's context, and it keeps working until the task is done.

### Chat Interface vs Claude Code

| | Chat interface | Claude Code |
|---|---|---|
| **Core behaviour** | Answers questions, generates text | Reads, edits, runs, and loops |
| **File access** | None — you paste code in | Reads and writes files directly across the codebase |
| **Terminal access** | None | Runs bash commands and sees their output |
| **State** | Stateless between messages | Maintains session context |
| **Persistence** | Stops after each response | Keeps working until the task is complete or you pause it |
| **Best suited for** | Drafting and explaining | Building — real changes in a real repository |

> The one-line summary the exam wants: a chat interface **generates**; Claude Code **acts**. The difference isn't intelligence — it's access and the agentic loop.

### The Agentic Loop: Observe, Plan, Act, Verify

Claude Code doesn't generate code and stop. It works in a **loop** until the task is complete or you pause it.

**1. Observe** — Reads the relevant files, terminal context, and project history to build an understanding of the current state before planning anything. In practice it greps the codebase, opens the files it judges relevant, and reads recent terminal output. It does **not** assume your project's structure; it looks first.

**2. Plan** — Breaks the task into steps: which files to touch, which commands to run, and in what order. For larger tasks it can surface the plan for your review *before* acting, so you approve the approach rather than reacting to changes after they land.

**3. Act** — Edits files, runs bash commands, calls tools. Every action is a real operation on the machine, logged and visible in the terminal — not simulated output in a chat window. You see the diff, the command, and its output, which is what makes the work auditable rather than opaque.

**4. Verify** — Surfaces the result and waits for your approval. If something needs correcting — a failed test, unexpected output — it feeds that back into a fresh Observe pass and tries again.

**Verify feeds back into Observe.** The loop runs until the task is *done* or *you pause it*. Every tool call (file edit, bash command, search) is logged and reviewable — that auditability is what makes autonomous operation safe to authorise.

### Where Claude Code Runs: The Four Surfaces

**Same model. Same agentic loop.** The surface changes the *integration point*, not the intelligence. The critical exam distinction is the **access surface** — what each deployment can reach.

| # | Surface | Access | What it is | Access surface |
|---|---|---|---|---|
| 1 | **CLI** | Native | The core product. Native terminal access with the full capability set; the primary interface for developer workflows and the reference point for all configuration decisions. | Direct, at the operating-system level. Filesystem and terminal available without any extra invocation. The baseline every other surface is measured against. |
| 2 | **IDE extensions** | Native | VS Code and JetBrains extensions surfacing the same agent inline with the editor. Reduces context switching without changing what Claude Code can do. | Same as the CLI, because the extension runs the *local* agent. The editor is a wrapper, not a lighter version of the product. |
| 3 | **Agent SDK** | Native | Programmatic access for pipeline and automation use cases — embedding Claude Code into CI/CD, tooling, or multi-agent workflows. | Whatever the host environment grants. In CI/CD it has the runner's access; the scope is defined by where you run it. |
| 4 | **Desktop / Web / Mobile** | Scoped | Runs tasks in the cloud without requiring a local environment. Suited for business-facing work that doesn't need filesystem or terminal access. | Reaches filesystem and terminal only when the developer explicitly invokes the agent tooling — not directly from the host OS. |

⚠️ **The distinction that matters when scoping a deployment:** the CLI (and IDE extensions, which run the local agent) have filesystem and terminal access *at the OS level*. Desktop, Web, and Mobile reach those capabilities only through explicit invocation of the agent tooling. When an exam question asks about scoping what a deployment can do, this access-surface difference is the answer it's looking for.

### Exam Focus: Key Distinctions to Remember

- **Everything is a wrapper around the CLI.** The four surfaces share one model and one agentic loop; only the integration point and access surface differ.
- **Same model tier as Claude.ai.** Claude Code does not use a special or different model — the differentiator is agentic access (files, terminal, loop), not model intelligence.
- **The IDE extension is not a lighter product.** It runs the same local agent as the CLI, with identical capabilities.
- **The loop has an exit condition.** It runs until the task is *done* or the *user pauses it* — those are the only two terminators the course names.
- **Auditability is the safety argument.** Autonomous operation is safe to authorise because every tool call is logged and reviewable, and Verify keeps the human in control of the cycle.
- **Agent SDK scope is environmental.** Its access equals whatever the host environment (e.g. a CI runner) grants — a useful framing for security-scoping questions.

### Check Your Understanding: Questions and Answers

**Activity · True or false?**

| Statement | Answer | Why |
|---|---|---|
| "Claude Code uses a different model tier than Claude.ai." | **False** | All surfaces — and Claude.ai itself — use the same underlying models. What differs is the agentic loop and direct access to files and terminal, not the model tier. |
| "Claude Code can run bash commands and edit files on the machine where it's installed." | **True** | This is the core of the product: it reads and writes files directly and runs real bash commands, with every action logged in the terminal. |
| "The IDE extension gives Claude Code different capabilities than the CLI." | **False** | The extension surfaces the *same local agent* inline with the editor. It reduces context switching; it does not add or remove capabilities. The editor is a wrapper. |

---

## Lesson 1.2: Three Models, One Recommendation, and When to Deviate

*Lesson 2 of 3 · Product Foundations*

**Learning objective:** recommend a model for a new Claude Code deployment and defend that choice against cost, speed, and capability objections.

> The course frames the family as three models. Newer models exist above and alongside these (the Claude 5 family), but the exam works within this three-tier framing, so learn it as presented: Haiku is cheapest, Opus is sharpest, and Sonnet is where most production work lands.

### The Model Family

| | Claude Haiku 4.5 | Claude Sonnet 4.6 | Claude Opus 4.8 |
|---|---|---|---|
| **Cost tier** | Lowest | Mid-range | Highest |
| **Pricing (per 1M tokens, input/output)** | $1 / $5 | $3 / $15 | $5 / $25 |
| **Context window** | 200k | 1M | 1M |
| **Strength** | Fastest and cheapest | Best balance of speed and intelligence | Sharpest reasoning |
| **Use when** | Volume and speed matter more than reasoning depth | The production default for most Claude Code work | Complex, long-horizon, high-autonomy work where accuracy outweighs cost |

⚠️ The course's cost/speed/depth bars show *relative position across the family*, not exact figures. Always verify current rates at [anthropic.com/pricing](https://www.anthropic.com/pricing) before any client conversation — that caveat itself is exam-relevant framing for consultative work.

### The Decision Framework

**Start with Sonnet, move to Opus for sustained reasoning tasks, and reach for Haiku when volume and cost dominate.** Most pilots start with Sonnet and expand from there; high-volume or high-autonomy use cases are where the model mix gets more deliberate.

| Path | Trigger | Typical workloads |
|---|---|---|
| **Start fast (Haiku)** | High-volume or time-sensitive — throughput and latency matter more than reasoning depth | Sub-agent pipelines, CI/CD scripting, rapid prototyping, cost-sensitive deployments, classification, docstring generation, inline completions |
| **Start capable (Opus)** | Complex or long-horizon tasks — getting it right the first time outweighs cost | Autonomous refactoring runs, multi-hour tasks, architectural review |
| **Sonnet** | Everything in between — the default | Routine feature work: writing functions, generating tests, updating documentation |

### The Effort Lever

Before switching models, **try adjusting effort first — it's a cheaper move**. The `effort` parameter tunes reasoning depth *within* a tier without switching models.

- On **Opus 4.8**, `xhigh` is available and is the recommended setting for coding and agentic work — often a better first lever than paying for a higher tier. The full ladder on Opus 4.8 is `low` / `medium` / `high` / `xhigh` / `max`, with `high` as the default.
- On **Sonnet 4.6**, `xhigh` is *not* available — the ladder is `low` / `medium` / `high` / `max` (`xhigh` arrived with Opus 4.7). Effort is a useful lever before committing to Opus pricing.
- Higher effort pays off where the task has genuine reasoning depth: writing unit tests for a 20-line utility function produces the same result at default effort as at extended thinking, whereas a multi-file refactor with cross-module dependency analysis is where higher effort produces materially better output.

💡 **The line to memorise:** *model selection is an architecture decision; effort tuning is a performance lever.* Know which you're reaching for before making a recommendation.

⚠️ **Course-vs-docs discrepancy:** the course says the effort parameter on Sonnet 4.6 "goes up to high". Current Anthropic documentation says Sonnet 4.6 supports `low`/`medium`/`high`/`max` — it lacks `xhigh` but does have `max`. The course's underlying point (Sonnet's effort ceiling is lower than Opus 4.8's) still holds. For the exam, answer with the course's framing; for real client work, use the documented ladder.

### Exam Focus: Model Selection Distinctions

- **The default answer is Sonnet.** When a scenario describes routine production work, the expected recommendation is Sonnet 4.6 — deviate only with a stated trigger (volume/cost → Haiku; complexity/autonomy → Opus).
- **Tiered beats uniform.** Scenario questions reward matching the model to the *task type*, not picking one model for everything. "One model keeps configuration simple" is a distractor.
- **Know the cost delta.** Opus over Sonnet adds roughly 65% cost ($5/$25 vs $3/$15) — the exam uses this to penalise "Opus for everything" answers when routine work gains no meaningful quality.
- **Haiku's ceiling.** Haiku handles simple, high-volume tasks well but cannot reliably deliver the reasoning depth that complex refactoring, architectural review, and multi-step agentic tasks require.
- **Context windows differ.** Haiku 4.5 has a 200k context window; Sonnet 4.6 and Opus 4.8 both have 1M.
- **Effort before escalation.** If output quality is the concern within a tier, raise effort before recommending the next model tier — architecture decision vs performance lever.

### Scenario Question: 50-Developer Rollout

**Scenario:** A client is rolling out Claude Code for 50 developers doing routine feature work (writing functions, generating tests, updating documentation). A small group will also run overnight autonomous refactoring tasks across legacy modules. What's your model recommendation?

| Option | Verdict | Why |
|---|---|---|
| A · Haiku 4.5 for all tasks | ✗ | Haiku works for simple, high-volume tasks, but complex refactoring, architectural review, and multi-step agentic tasks require Sonnet or Opus. The overnight autonomous runs specifically need reasoning depth Haiku cannot deliver reliably — this degrades quality on the tasks that matter most. |
| B · Opus 4.8 for all tasks | ✗ | Opus is right for the overnight runs, but running 50 developers on Opus for routine feature work adds roughly 65% cost for no meaningful quality gain — Sonnet handles function writing, test generation, and documentation at comparable quality. Match the model to the work, not to a single ceiling. |
| **C · Sonnet 4.6 default; Opus 4.8 for overnight runs** | ✓ **Correct** | Sonnet handles routine feature work well at reasonable cost; Opus covers the overnight autonomous runs where task complexity and duration justify the premium. The tiered approach gives cost efficiency on high-volume daily work while preserving reasoning depth where it's needed. |
| D · Sonnet 4.6 for all tasks | ✗ | A safe default, but it overpays for high-volume scripted tasks Haiku handles just as well (docstring generation, inline completions) at lower cost and latency. Most enterprise teams do better with a tiered model than one model for everything. |

> Note the asymmetry in why D is wrong: the *official* correct answer (C) doesn't use Haiku at all, yet D is marked wrong partly for not using Haiku. The takeaway the exam wants: **the principle is tiering** — the correct option is whichever one matches models to task types, and single-model answers are always distractors.

---

## Lesson 1.3: Seven Paths to Claude Code, One Right Fit

*Lesson 3 of 3 · Product Foundations*

**Learning objective:** map a client's cloud commitments, governance requirements, and feature needs to the right deployment option — and explain why you're *not* recommending the others.

### The Seven Paths and Three Categories

The seven deployment paths: **Claude.ai Teams, Claude.ai Enterprise, Amazon Bedrock, Google Cloud Vertex AI, Microsoft Azure AI Foundry, Anthropic API, and Anthropic Console.** They collapse into three categories, and which category fits determines everything else.

| # | Category | Paths | What you get | Choose when |
|---|---|---|---|---|
| 1 | **Claude-managed** | Teams, Enterprise | Full feature set, Claude on web and mobile, centralised billing, no infrastructure setup. Best for most GSI-led activations. | The client wants the fastest path to value and has no hard requirement to route through their own cloud. **This is the default recommendation unless something rules it out.** |
| 2 | **Cloud-native** | Bedrock, Vertex AI, Foundry | Routes through the client's existing cloud provider: IAM integration, regional data controls, billing through the cloud. **No Claude.ai web surface.** | Existing cloud commitments or data-residency rules force processing into a region the client controls. Always flag the governance gap versus Enterprise. |
| 3 | **API / Console** | Anthropic API, Console | Individual developers, API key auth, pay-as-you-go. **No enterprise controls.** | A single developer or prototype needs quick access. For a 200-seat governed rollout this is the wrong category — name it only to rule it out. |

> **Naming note (fact-check):** the course says "Microsoft Azure AI Foundry"; Anthropic's current documentation calls the platform **Microsoft Foundry**. Same platform — expect either name on the exam. Also worth knowing for client work (though outside the course's seven-path framing): **Claude Platform on AWS** now exists as an Anthropic-operated offering on AWS infrastructure with full API parity, distinct from Amazon Bedrock.

### The Three-Question Deployment Picker

This mirrors the real discovery-call decision — **cloud posture first, then governance, then feature surface**:

1. **Does the client require processing to stay inside a cloud region they control** (residency, sovereign cloud, existing commitment)? → Yes-AWS → Bedrock; Yes-GCP → Vertex AI; Yes-Azure → Foundry. No hard requirement → continue.
2. **Is the security team asking for SSO, audit logs, managed settings, or Compliance API?** → Yes → Enterprise. No → continue.
3. **What's the scope of the rollout?** → A team or whole org → Teams (or Enterprise). A single dev or prototype → API / Console.

> A guide, not a contract. Real deployments weigh procurement path, existing licensing, and security sign-off alongside these three questions.

### Enterprise vs Teams

**Enterprise isn't more seats — it's the controls tier.**

| | Teams | Enterprise |
|---|---|---|
| **Positioning** | For getting started — a starting tier, not the right fit for most enterprise rollouts | For governed rollouts |
| **Billing** | Usage-based billing plus a per-seat subscription fee (verify current pricing at anthropic.com/pricing) | Enterprise agreement |
| **Controls** | Team management, admin tools, basic SSO | SSO with domain capture, SCIM provisioning, RBAC, Compliance API, managed policy settings |

💡 For most GSI-led activations, recommend **Enterprise**. If a client asks about SSO with domain capture, managed settings, or audit logs, **Teams won't satisfy the requirement**.

### The Cloud-Native Path and LLM Gateways

Bedrock for AWS-first clients, Vertex AI for GCP, Foundry for Azure. The trade-off: billing through their cloud, IAM integration, and regional data controls — but **no Claude.ai web surface, no managed settings, no Compliance API**.

An **LLM Gateway** is a middleware layer that routes model API calls through corporate network controls, adding logging, filtering, and policy enforcement before requests reach the model provider. It can sit between Claude Code and any cloud provider to add centralised auth, usage tracking, and rate limiting on top.

> **To remember:** *cloud-native routing satisfies an existing commitment, not a security requirement.* The governance gap compared to Enterprise is real and worth flagging to the client.

### Seat Types and Procurement Flags

Usage-based Claude Code access requires the right seat type — **flag this early in procurement**.

| Seat type | Includes | Watch for |
|---|---|---|
| **Standard** | Chat only — **no Claude Code access**. The most common default seat. | A client who assumes "we have Claude" means developers can run Claude Code. A Standard seat does not include it — this is the most common mismatch. |
| **Chat + Code** | The minimum tier for Claude Code access. | The gap between what was demoed and what was purchased. If the pilot used Code, the contract must include this tier or higher. |
| **Claude Enterprise** | Claude Code, all enterprise controls, and Compliance API access — the right seat for governed rollouts. | Security teams asking about audit logs or managed settings — that requirement points here, not at the lower tiers. |

⚠️ **Procurement flag:** seat type mismatches are a common cause of activation delays — add seat-type confirmation to the pre-kickoff checklist. Procurement closing on the wrong tier weeks before kickoff is far cheaper to catch early than to fix with a mid-engagement contract amendment.

> These seat names reflect the **usage-based pricing model**. Clients on legacy seat-based plans use **Standard and Premium** seat types instead. Confirm which model the client is on before procurement — it affects both naming and what each seat includes.

### Exam Focus: Deployment Distinctions

- **Claude-managed (Enterprise) is the default; deviate only with a stated trigger.** The trigger for cloud-native is a *hard* residency/commitment requirement, never a preference for the familiar.
- **Enterprise is a SaaS product — Anthropic's infrastructure determines where processing occurs.** The client has no control over which region handles their data. Explicit regional data boundaries (GDPR, sovereign cloud, data-residency contracts) therefore *rule out* Enterprise and force a cloud-provider deployment. This is the single most common reason enterprise clients choose cloud-native over managed SaaS — and the single most-tested fact in this lesson.
- **Cloud-native's losses are as important as its gains.** No Claude.ai web surface, no managed settings, no Compliance API. An exam answer that recommends Bedrock without flagging this gap is incomplete.
- **An LLM Gateway adds controls on top of cloud-native; it does not restore the Enterprise feature set.** It gives centralised auth, usage tracking, and rate limiting — not managed settings or the Compliance API.
- **Endpoint management (e.g. Intune) is a distribution question, not an architecture question.** How Claude Code gets to developer devices is orthogonal to which deployment path the data flows through — a classic distractor detail.
- **Seat-type traps:** Standard = chat only; Chat + Code is the minimum for Claude Code; usage-based vs legacy plans use different seat names.
- **API/Console exists to be ruled out** in enterprise scenarios — mention it to show you considered it, then dismiss it for lacking enterprise controls.

### Scenario Question: Financial Services on AWS

**Scenario:** Your client is a financial services firm. They are heavily invested in AWS, their security policy requires all data processing to stay within approved AWS regions, and their IT team manages developer devices with Intune. They want a Claude Code rollout for 200 developers.

| Option | Verdict | Why |
|---|---|---|
| A · Claude for Enterprise direct | ✗ | Enterprise is SaaS — Anthropic's infrastructure determines where processing occurs, and the client has no control over the region. A hard regional-data-boundary requirement (as here) forces a cloud-provider deployment. |
| **B · Amazon Bedrock with LLM Gateway** | ✓ **Correct** | Satisfies the regional data processing requirement and routes through the client's existing AWS infrastructure and billing. The gateway adds centralised auth and usage tracking. Be explicit about the trade-off: no Claude.ai web surface, no Enterprise admin features — assess with the security team whether that gap needs addressing separately. |
| C · Google Vertex AI | ✗ | Technically capable, but the client is AWS-committed — Vertex introduces a second cloud relationship for no benefit. Match the cloud-native path to the client's *existing* provider. |
| D · Anthropic Console | ✗ | Individual API-key access with no enterprise controls — the wrong category entirely for a 200-developer governed rollout. |

**On the Intune detail:** it's a deliberate distractor. Intune governs how Claude Code is *distributed* to developer endpoints, not the deployment architecture. The architecture decision is driven by data residency, existing cloud commitments, and procurement path.

**The closing principle:** Claude for Enterprise is the right default *when cloud-native routing is not a requirement*. Here, it is — so Bedrock wins.

---

## Course Wrap-Up: Product Foundations

You can now explain what Claude Code is (Lesson 1.1), recommend the right model for a workload profile (Lesson 1.2), and map a client's cloud posture to the right deployment path (Lesson 1.3).

💡 **Practice drill from the course:** take three client scenarios with different cloud postures, automation requirements, and team sizes, and pair each with a deployment path and model. If you can explain the deciding factor for each in a single sentence, you're ready to make that call in the room.

**Up next:** the *Installation and Environments* course — OS-specific installation, IDE integration, authentication, and the security boundaries to configure before the first developer session. Notes from that course are in [Course 2: Installation and Environments](./Developer%20Package%20-%20Course%202%20Installation%20and%20Environments.md).

---
