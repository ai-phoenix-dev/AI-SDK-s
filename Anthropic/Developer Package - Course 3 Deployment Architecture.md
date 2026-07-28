# Developer Package — Course 3: Deployment Architecture

*Course 3 of the Anthropic developer and architecture certification track. Part of the [Anthropic Developer and Architecture Package](./Anthropic%20Developer%20and%20Architecture%20Package.md) — see that document for how these notes are structured and how to revise from them.*

**Last updated:** 28 July 2026

---

## Table of Contents

- [Lesson 3.1: One Decision Shapes the Entire Engagement](#lesson-31-one-decision-shapes-the-entire-engagement)
  - [Why the Path Is a One-Way Door](#why-the-path-is-a-one-way-door)
  - [The Four Paths](#the-four-paths)
  - [The Four Decision Drivers](#the-four-decision-drivers)
  - [The Trade-Off to Name Out Loud](#the-trade-off-to-name-out-loud)
  - [From Decision to Day -14: Pre-Kickoff Blockers by Path](#from-decision-to-day--14-pre-kickoff-blockers-by-path)
  - [Exam Focus: Deployment Architecture Distinctions](#exam-focus-deployment-architecture-distinctions)
  - [Scenario Simulation: Meridian Capital](#scenario-simulation-meridian-capital)
  - [Course Artifact: The Deployment Decision Doc](#course-artifact-the-deployment-decision-doc)
- [Lesson 3.2: No Surprises in the File — Parity Gaps and the Gap Memo](#lesson-32-no-surprises-in-the-file--parity-gaps-and-the-gap-memo)
  - [The Gap Map: Six Gaps That Belong in the Memo](#the-gap-map-six-gaps-that-belong-in-the-memo)
  - [How to Write a Gap Memo](#how-to-write-a-gap-memo)
  - [Exam Focus: Parity Gap Distinctions](#exam-focus-parity-gap-distinctions)
  - [Scenario Simulation: Northgate Logistics](#scenario-simulation-northgate-logistics)
- [Lesson 3.3: Day 1 Lives or Dies at the Proxy](#lesson-33-day-1-lives-or-dies-at-the-proxy)
  - [Corporate Proxy vs LLM Gateway](#corporate-proxy-vs-llm-gateway)
  - [The Proxy Variables](#the-proxy-variables)
  - [TLS Inspection and Trust](#tls-inspection-and-trust)
  - [The Allowlist Conversation](#the-allowlist-conversation)
  - [Managed Settings: The Org-Level Policy Layer](#managed-settings-the-org-level-policy-layer)
  - [Exam Focus: Proxy and Managed Settings Distinctions](#exam-focus-proxy-and-managed-settings-distinctions)
  - [Scenario Simulation: Halvern Bank Install Clinic](#scenario-simulation-halvern-bank-install-clinic)
- [Lesson 3.4: A Proxy Passes Traffic, a Gateway Understands It](#lesson-34-a-proxy-passes-traffic-a-gateway-understands-it)
  - [Proxy vs Gateway](#proxy-vs-gateway)
  - [Five Capabilities a Proxy Cannot Replicate](#five-capabilities-a-proxy-cannot-replicate)
  - [Gateway Configuration by Path](#gateway-configuration-by-path)
  - [Session Headers and Per-Team Chargeback](#session-headers-and-per-team-chargeback)
  - [LiteLLM and the Supply Chain Warning](#litellm-and-the-supply-chain-warning)
  - [Exam Focus: Gateway Distinctions](#exam-focus-gateway-distinctions)
  - [Course Artifact: Gateway Recommendation and Configuration](#course-artifact-gateway-recommendation-and-configuration)
- [Lesson 3.5: Answer the Security Questionnaire in the Room](#lesson-35-answer-the-security-questionnaire-in-the-room)
  - [The Three Questions That Decide the Gate](#the-three-questions-that-decide-the-gate)
  - [Training and Retention: The Complete Answers](#training-and-retention-the-complete-answers)
  - [Encryption at Rest by Path](#encryption-at-rest-by-path)
  - [ZDR, Precisely](#zdr-precisely)
  - [Residency and Certifications](#residency-and-certifications)
  - [Exam Focus: Security Questionnaire Distinctions](#exam-focus-security-questionnaire-distinctions)
  - [Scenario Simulation: Corvane Health Security Review](#scenario-simulation-corvane-health-security-review)
  - [Course Artifact: The Completed Deployment Decision Doc](#course-artifact-the-completed-deployment-decision-doc)
- [Course Wrap-Up: Deployment Architecture](#course-wrap-up-deployment-architecture)

---

## Lesson 3.1: One Decision Shapes the Entire Engagement

*Lesson 1 of 5 · Deployment Architecture*

By the end of this lesson you can recommend a deployment path for any client profile and defend it on billing, auth, compliance, and capability grounds.

### Why the Path Is a One-Way Door

Where the client's Claude Code traffic runs determines **who bills them, how users authenticate, where usage data lands, and which features exist at all**. Three workstreams key off it immediately:

- **Procurement** signs against the billing route.
- **Security** reviews the auth model.
- **Finance** builds chargeback on the cost-tracking surface.

Reversing the path after rollout means re-running all three. That's why on a standard 30-day activation this recommendation lands in **pre-kickoff — the two weeks before Day 0** — alongside the security questionnaire and org-level setup, never as a mid-engagement change request.

> **Treat it the way you'd treat a platform selection in any modernisation engagement: a one-way door unless someone pays to walk back through it.**

💡 **Working rule:** the client's existing cloud commitments and compliance posture pick the path. Your job is to **surface them before the client picks by default**.

### The Four Paths

The CLI is identical on every path. What changes is everything around it.

| Path | Billing | Auth | Governance and tooling | Distinguishing features |
|---|---|---|---|---|
| **Claude for Enterprise (direct)** — *Anthropic's recommended default* | Seat-based contract | Claude.ai SSO, domain capture | Role-based permissions, managed policy settings, compliance API, usage dashboard | The only one of the four paths that bundles **Claude on the web**, and the path the course treats as the ZDR route |
| **Amazon Bedrock** | PAYG through AWS — burns down existing AWS commitments | IAM or Bedrock API keys | CloudTrail audit, Cost Explorer, **Bedrock Guardrails** for content filtering | Model traffic stays inside the client's AWS account; client owns model enablement per account and region |
| **Google Vertex AI** | Through GCP | GCP credentials, Application Default Credentials, IAM roles | Cloud Audit Logs | Model access requested per project via **Model Garden — approval can take 24–48 hours**, which matters for activation timelines. Supports global, multi-region and regional endpoints |
| **Microsoft Foundry** | Through Azure | API key or **Microsoft Entra ID** | RBAC policies, Azure Monitor | Client provisions Claude model deployments in the Foundry portal. The course's headline nuance: **Foundry requests route to Anthropic-operated infrastructure**, unlike Bedrock and Vertex — which changes the data-residency conversation (Lesson 3.5) |

⚠️ **Fact-check — Foundry routing depends on the hosting option.** The documentation is more precise than the course: for **"Hosted on Azure"** deployments, prompts and completions remain within Azure and only usage metadata plus safety-flagged content egresses to Anthropic; for **"Hosted on Anthropic"** deployments, requests do route to Anthropic infrastructure. So the course's flat claim holds for one option, not for Foundry as a whole. Carry the course's version for the exam, and on a real call ask **which hosting option the client is provisioning** before ruling Foundry out on residency grounds. Full treatment in [Lesson 3.5](#residency-and-certifications).

### The Four Decision Drivers

Work through these in discovery, in this order. The client's answers do the narrowing.

| # | Question | Why it narrows the field |
|---|---|---|
| 1 | **Where do cloud commitments sit?** | A committed-spend agreement the client needs to burn down — an AWS **EDP** (Enterprise Discount Program), GCP **CUD** (Committed Use Discount), or Azure **MACC** (Microsoft Azure Consumption Commitment) — is the single strongest pull toward the matching cloud path. Spend that counts against the commitment is money the client considers **already spent**. Ask procurement, not just IT. |
| 2 | **How does procurement want to buy?** | Seat-based subscription via a new Anthropic contract, or PAYG through a cloud marketplace vendor already on paper? Many enterprises approve marketplace spend in **days** and a new vendor in **months**. This decides timelines as much as architecture. |
| 3 | **What does the compliance posture demand?** | Zero data retention points to Enterprise direct; a requirement that traffic stay inside the client's own tenancy and regions points to Bedrock or Vertex. Get the security questionnaire early — Lesson 3.5 supplies the answers it will ask for. |
| 4 | **Who manages users and budgets?** | Enterprise direct ships seat management, managed policy settings and a usage dashboard. On cloud paths the client builds the equivalent from IAM plus cloud cost tooling, or adds an **LLM gateway** for central auth and budgets (Lesson 3.4). |

### The Trade-Off to Name Out Loud

Every path recommendation is a trade. **Saying the trade explicitly is what separates a recommendation from a preference.**

| | Cloud provider paths | Claude for Enterprise direct |
|---|---|---|
| **What you get** | The client's perimeter and the client's tooling: IAM they already audit, cost tooling finance already uses, commitments procurement already signed. | The full surface managed by Anthropic: one subscription covering Claude Code and Claude on the web, SSO, seat management, managed settings, compliance API, ZDR eligibility. |
| **What it costs** | No bundled Claude on the web, no Anthropic ZDR, and a handful of capability gaps (Lesson 3.2). | A new vendor relationship, seat-based pricing rather than committed-spend burn-down, and model traffic to Anthropic's platform rather than the client's own tenancy. |

Two consequences of the cloud paths hit the activation directly:

1. **You own model version pinning.** Unpinned aliases resolve to defaults that can lag new releases, or break users when a model isn't enabled in their account yet. Pin versions in managed settings *before* rollout.
2. **You build the usage dashboard.** Cost reporting gets assembled from Cost Explorer, GCP Billing or Azure Cost Management — or centralised through the gateway pattern in Lesson 3.4.

💡 **Docs addition — how to actually pin.** The pinning guidance is confirmed, and the mechanism is the `ANTHROPIC_DEFAULT_*_MODEL` settings (`ANTHROPIC_DEFAULT_OPUS_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL`, `ANTHROPIC_DEFAULT_HAIKU_MODEL`). Set them in managed settings so the whole cohort resolves to the same versions.

### From Decision to Day -14: Pre-Kickoff Blockers by Path

On a 30-day activation, pre-kickoff runs from **Day -14 to Day 0**. Each path puts different blockers on that list, and some have lead times you cannot compress.

| Path | Pre-kickoff checklist | The long pole |
|---|---|---|
| **Enterprise direct** | Configure SSO and domain capture with the client's IdP team · map seat list and role assignments · apply managed policy settings · submit ZDR enablement request to the Anthropic account team if required (confirmed per organisation) | **Identity.** IdP work sets the pace. |
| **Amazon Bedrock** | Submit the use-case form per AWS account (access is immediate) · create IAM policy for model invocation and inference profiles · enable Claude models in target regions · pin model IDs in shared settings before anyone installs | Mostly same-day account plumbing. |
| **Google Vertex AI** | Enable the Vertex AI API on the project · request Claude access in Model Garden (**approval can take 24–48 hours**) · confirm quota in the target region · pin model IDs | **The Model Garden approval wait — file it on Day 1.** This is why the path can't start the week of kickoff. |
| **Microsoft Foundry** | Provision the Foundry resource · create Claude model deployments with **fixed versions rather than auto-update** · agree Entra ID roles or API key handling with the identity team · pin deployment names in settings | Provisioning plus identity agreement. |

⚠️ **Unverified operational specifics.** The Bedrock "access is immediate", the Vertex "24–48 hours", and Bedrock Guardrails as the content-filtering surface are course-sourced and not confirmable in Anthropic's documentation. They're plausible and useful as planning heuristics — just don't quote the SLAs to a client as though they were contractual.

### Exam Focus: Deployment Architecture Distinctions

- **The path is chosen in pre-kickoff, Day -14 to Day 0** — not mid-engagement. Any answer that treats it as a later or reversible decision is wrong.
- **Commitments are the strongest single driver.** An unburned EDP/CUD/MACC pulls hard toward the matching cloud path, because that spend is already considered spent. Ask **procurement**, not just IT.
- **Procurement route drives timeline:** marketplace spend in days vs a new vendor in months.
- **Know each path's four-tuple** — billing, auth, audit, cost tooling: Bedrock = IAM/CloudTrail/Cost Explorer; Vertex = ADC/Cloud Audit Logs/GCP Billing; Foundry = Entra ID/Azure Monitor/Azure Cost Management; Enterprise = SSO/compliance API/usage dashboard.
- **Vertex's Model Garden approval (24–48h) is the lead-time trap** in activation-timeline questions.
- **The two cloud-path consequences** you own: model version pinning and building the usage dashboard.
- **Naming the trade-off is the graded behaviour.** In scenario questions, the answer that states the gap explicitly beats the one that's technically true but incomplete ("functionally nothing" is always wrong).

### Scenario Simulation: Meridian Capital

**Setup:** a financial services client, 800 developers, activating Claude Code. You lead the deployment workstream. Four decisions.

**Decision 1 — Discovery call.** 30 minutes with the platform lead and a procurement manager. What do you pin down first?

| Option | Verdict | Why |
|---|---|---|
| A · Seat count and rollout phasing | ✗ | Matters, but fits any path — it doesn't narrow the decision. |
| **B · Cloud commitments and buying route** | ✓ **Strong call** | Commitments and buying route are the levers that pick the path. With the EDP question answered, every later conversation has an anchor. |
| C · IDE standards and repo structure | ✗ | Setup detail; path-independent. |

**Decision 2 — The recommendation.** Procurement confirms a three-year AWS EDP with significant unburned commitment and the CFO wants AI spend counted against it. The security review is still pending.

| Option | Verdict | Why |
|---|---|---|
| **A · Bedrock, conditional on the security review** | ✓ **Strong call** | Right call, right caveat. The EDP and CFO intent point squarely at Bedrock, and conditioning on the pending review means the compliance answer can't blindside the recommendation. |
| B · Enterprise direct | ✗ | Strong controls, but it ignores the EDP — the client's most-stated priority. |
| C · Microsoft Foundry | ✗ | Entra ID is a real detail, but identity stack doesn't outweigh an unburned AWS commitment. |

**Decision 3 — The CISO pushes back:** "Can we get zero data retention on Bedrock?"

| Option | Verdict | Why |
|---|---|---|
| A · "Yes, ZDR applies on every path" | ✗ | Overclaims a compliance capability in a security review — the worst place to be wrong. |
| **B · "No. On Bedrock, retention is governed by AWS"** | ✓ **Strong call** | Anthropic ZDR is treated as an Enterprise-direct capability; on Bedrock, inference runs inside the client's AWS account under retention policies **they already govern**. The CISO hears a consultant who knows where the boundaries are — and you said it in the room rather than taking it away. |
| C · "Let me take that away and confirm" | ✗ | Defensible in general, but parking a question you should know costs credibility in the room. |

⚠️ **Fact-check — ZDR is not strictly Enterprise-direct-only.** Current documentation lists zero data retention as available on Claude for Enterprise, on the Anthropic Console for qualified accounts, and on Claude Platform on AWS for qualified accounts — and on Bedrock/Vertex/Foundry **subject to the cloud provider agreements**. Option B survives the correction, because its substance ("on Bedrock, retention follows AWS policy you govern") is exactly right. What doesn't survive is the flat statement that ZDR is an Enterprise-direct capability full stop. **Answer B on the exam; on a real CISO call, say ZDR on a cloud path is governed by the provider agreement and confirm the client's specific eligibility with the account team.**

**Decision 4 — The CIO's last question:** "What are we giving up versus going direct?"

| Option | Verdict | Why |
|---|---|---|
| A · Keep it commercial — billing difference and the dashboard they'll build | **Defensible (+1)** | True but incomplete. Billing is the gap the CIO **can already see**. |
| B · "Functionally nothing" | ✗ | The CLI being the same binary doesn't make the surfaces equivalent. |
| **C · Name the parity gaps** | ✓ **Strong call** | No bundled Claude on the web, no Anthropic ZDR, WebSearch unavailable, and the client owns model version pinning — plus a one-page gap memo before sign-off. **The gaps that surface in week three are the ones that needed naming today.** |

⚠️ **Two fact-checks on the parity gaps.** **WebSearch is unavailable on Amazon Bedrock specifically** — not across all cloud paths; the current feature-availability table shows it available on Microsoft Foundry and on Claude Platform on AWS, and partially on Google's platform. It happens to be correct here because Meridian's path *is* Bedrock, so answer C stands — but don't generalise it to "cloud paths don't have WebSearch". Separately, **Claude on the web comes with Claude for Teams as well as Enterprise**; within these four paths Enterprise is the only one that bundles it, which is what the course means, but "Enterprise is the only plan with web access" is wrong.

**The debrief:** anchor on commitments, recommend with a condition, hold the line on retention boundaries, and put the gaps in writing. That sequence is the deployment workstream run the way the methodology intends — carry it into the artefact.

### Course Artifact: The Deployment Decision Doc

Across this course you build a **Deployment Decision Doc** for a sample client: the path recommendation plus the auth, network, gateway and compliance posture that defends it. This lesson contributes the **client profile and path recommendation**:

1. **Define a sample client** — industry, developer count, primary cloud, and one committed-spend agreement (EDP, CUD, or MACC).
2. **Answer the four decision drivers** in one sentence each: commitments, buying route, compliance posture, admin ownership.
3. **Write the recommendation** — one path, two sentences of rationale, and **the single condition that would change your call**.
4. **List the pre-kickoff blockers your path creates**, each with an owner and a lead time, so the doc drops straight into the Day -14 checklist of an activation plan.

---

## Lesson 3.2: No Surprises in the File — Parity Gaps and the Gap Memo

*Lesson 2 of 5 · Deployment Architecture*

Every path has gaps. The gap memo turns them from **week-three defects into contract-time line items with mitigations already attached**.

### The Gap Map: Six Gaps That Belong in the Memo

Match these to the path recommended in Lesson 3.1.

| Scope | Gap | What it means and what to do |
|---|---|---|
| **Bedrock** · capability | **WebSearch is unavailable** | The built-in WebSearch tool does not work on Bedrock. Teams that lean on live documentation lookups need an approved MCP alternative — **scoped during pre-kickoff, not improvised in week two**. |
| **All cloud paths** · product surface | **No bundled Claude on the web** | Only Teams and Enterprise direct include the web surface. On Bedrock, Vertex or Foundry, business stakeholders have no chat surface unless the client buys one separately. This surfaces **the first time an executive asks for a demo**. |
| **All cloud paths** · compliance | **Anthropic ZDR does not apply** | Retention follows the provider policies the client already governs. The accurate framing practised in 3.1: **different control, not absent control**. |
| **All cloud paths** · operations | **Model versions are the client's job** | Aliases like `sonnet` resolve to defaults that can lag releases or point at models the account hasn't enabled. Background tasks also default to a costlier model than they would elsewhere. **Pin versions in shared settings before rollout.** |
| **All cloud paths** · measurement | **Telemetry defaults to off** | Anthropic metrics, error reporting and `/feedback` submission are disabled by default on third-party paths; feedback writes a local bundle instead. The adoption metrics the CoE reviews weekly need **OTel or a gateway** (Lesson 3.4). |
| **Vertex** · lead times and defaults | **Vertex has its own fine print** | Allow **24–48 hours** for Model Garden access approval · **enable MCP tool search explicitly** (off by default, so large tool catalogues load upfront if left unconfigured) · **verify prompt caching by region** — availability varies on both Vertex and Bedrock, so if cache counts sit at zero, check the region. |

💡 **Docs additions — the exact levers behind three of these gaps:**

- **Telemetry:** confirmed off by default on third-party paths, and `/feedback` writes to `~/.claude/feedback-bundles/` rather than submitting. Turn on OpenTelemetry with `CLAUDE_CODE_ENABLE_TELEMETRY=1`, then configure exporters and endpoints via the standard `OTEL_*` variables.
- **MCP tool search:** the setting is `ENABLE_TOOL_SEARCH=true`, off by default on Google's platform specifically, and supported on Sonnet 4.5+ / Opus 4.5+.
- **Prompt caching:** zero cache-token counts are the documented symptom of a region that doesn't support caching for that model.

⚠️ **Fact-check — the background-task claim is inverted.** The course says background tasks "default to the primary model rather than a cheaper Haiku-class one". Documentation puts it the other way round: background tasks normally use the **small/fast (Haiku-class) model**, and it is **on the cloud provider paths that Claude Code falls back to the default Sonnet model** for them. The client-facing consequence the course is reaching for is real — background work costs more on a cloud path than it would otherwise — but the mechanism is a Haiku→Sonnet fallback, not an escalation to the primary model. Describe it correctly in a client memo; the cost point survives either way.

### How to Write a Gap Memo

**A gap memo is one page, not a risk register.** Structure every line the same way:

1. **Name the gap** — which capability is absent or reduced on this path.
2. **Place the moment** — which week, which person, which meeting the client would have hit it.
3. **Lead with the mitigation** — the plan already in place, stated *before* the limitation.

> *"WebSearch is unavailable on Bedrock; your platform docs team would hit this in week one; we'll scope an approved MCP alternative in pre-kickoff."*

That reads as preparation. **A bare feature-comparison table reads as a reason to stall the deal.** Lead with the mitigation and the memo becomes evidence you've done this before.

### Exam Focus: Parity Gap Distinctions

- **Know which gaps are Bedrock-specific and which are all-cloud-paths.** WebSearch is the Bedrock one; the web surface, ZDR, model pinning and telemetry are all-cloud-paths; the Model Garden wait, tool search default and caching-by-region are the Vertex fine print.
- **"Different control, not absent control"** is the phrasing to reach for on retention — the client still governs it, via their provider.
- **Telemetry off by default is the measurement trap.** If a question mentions a CoE tracking DAU or cost per developer on a cloud path, the answer involves OTel or a gateway, never the Anthropic usage dashboard.
- **The memo's three-part line structure** — gap, moment, mitigation — and that **the mitigation leads**.
- **Disclosure is not negotiable.** Every scenario here rewards keeping the memo intact and answering from it; trimming, deferring, or downplaying is always the losing move.
- **Timing is the whole point:** the same fact is a contract-time line item or a week-three defect depending only on when it was said.

### Scenario Simulation: Northgate Logistics

**Setup:** Northgate signed Bedrock. You wrote the gap memo at contract time. The activation is live and the gaps start arriving.

**Decision 1 — Contract week.** The CTO frowns at the memo: *"If I show security this list, they'll stall the whole deal. Can we trim it?"*

| Option | Verdict | Why |
|---|---|---|
| **A · Keep every line, reframe each as a mitigation** | ✓ **Strong call** | Each gap stays, paired with the moment it would surface and the plan already in place — and you offer to walk security through it yourself. Six months on, nobody at Northgate can say they weren't told, and **the CTO learns you don't negotiate on disclosure**. |
| B · Trim to the two gaps security cares about | ✗ | Drops the product-surface items that surface at the first executive demo. |
| C · Move the memo to the kickoff deck | ✗ | Takes disclosure out of the contract conversation — the one place it carries weight. |

**Decision 2 — Week two.** A champion posts: *"WebSearch just doesn't work for anyone. Is our install broken?"* Twenty developers are watching.

| Option | Verdict | Why |
|---|---|---|
| A · File a support ticket, say it's under investigation | ✗ | Treats a documented, already-disclosed gap as a possible defect — and signals you don't know your own memo. |
| **B · Reply with the memo line and the planned alternative** | ✓ **Strong call** | Known gap, flagged at contract, approved MCP alternative already in the catalogue, both linked. **The thread dies and the memo pays for itself in public.** |
| C · Suggest developers use claude.ai in the browser | ✗ | Routes corporate work through personal accounts — a data-governance problem dressed as a quick unblock. |

**Decision 3 — CoE metrics review.** *"Where's our usage data? The plan says we track DAU and cost per developer, and I see nothing."*

| Option | Verdict | Why |
|---|---|---|
| **A · Explain the default and propose the fix** | ✓ **Strong call** | Telemetry to Anthropic is off by default on Bedrock; the data lives in their own stack — OTel for usage events, Cost Explorer for spend, or centralised via the gateway designed in Lesson 3.4. **Names the default, where the data actually lives, and the decision the CoE needs to make.** |
| B · The Anthropic dashboard should have it | ✗ | It won't — the client isn't sending telemetry to Anthropic on this path. |
| C · Run a developer survey this week | ✗ | Self-reported data papers over an instrumentation decision that still has to be made. |

**The debrief:** memo intact, gaps answered from the file, metrics unblocked. **This is what parity-gap management looks like when it works — the client never experiences a surprise, only confirmations of things you already told them.**

---

## Lesson 3.3: Day 1 Lives or Dies at the Proxy

*Lesson 3 of 5 · Deployment Architecture*

By the end of this lesson you can configure Claude Code for a proxied, TLS-inspected corporate network and hand the client's network team the exact allowlist they'll ask for.

**The first support ticket of every enterprise activation is a network ticket.** The activation plan calls it "setup support: confirm blockers prior to kickoff." In practice it means finding out what sits between the developer's terminal and the model endpoint *before* forty people install at once — because the failure mode is forty developers with hanging terminals in the first hour of Week 1.

### Corporate Proxy vs LLM Gateway

Two different components can sit in that path, solving different problems. They **stack** — plenty of clients run both.

| | Corporate proxy *(this lesson)* | LLM gateway *(Lesson 3.4)* |
|---|---|---|
| **Job** | Gets traffic out of the building | Controls what happens to model traffic |
| **What it is** | The client's existing network perimeter: HTTP/HTTPS proxy, TLS inspection, firewall allowlists | Centralised auth, usage tracking, budgets, audit |
| **Nature** | Perimeter plumbing the client already has | A service the client deploys deliberately |
| **Configured via** | Standard proxy environment variables | Base-URL overrides |
| **Owned by** | Network and security teams | Platform / CoE |

### The Proxy Variables

```bash
# Route Claude Code through the corporate proxy
export HTTPS_PROXY=https://proxy.client.com:8080

# HTTP fallback if the proxy has no HTTPS endpoint
export HTTP_PROXY=http://proxy.client.com:8080

# Keep internal hosts off the proxy (comma- or space-separated)
export NO_PROXY="localhost,.client.com,169.254.169.254"

# Proxy requires basic auth? Credentials go in the URL —
# from a secrets manager, never hardcoded in a script
export HTTPS_PROXY=http://user:pass@proxy.client.com:8080
```

Two boundaries to know before the client asks:

- **Rule out SOCKS proxies.** The docs are blunt: *"Claude Code does not support SOCKS proxies."* If the client runs SOCKS for other engineering tools, it is not a viable path here.
- **Escalate NTLM or Kerberos auth to the gateway.** Claude Code can't speak either protocol directly; the documented guidance is to use *"an LLM Gateway service that supports your authentication method"* — one more reason Lesson 3.4 matters.

⚠️ **Fact-check — proxy variables *can* go in settings files.** The course states that proxy env vars are OS-level and "cannot be set via Claude Code's settings files", making MDM the only org-wide route. Current docs say the opposite: *"All environment variables shown on this page can also be configured in `settings.json`"* — via the `env` block, which includes managed settings. MDM is still an excellent delivery mechanism (and it's how managed settings files get onto machines anyway), so the scenario's answer stands — but "impossible via settings" is wrong, and managed settings is the cleaner org-wide lever if the fleet already has it.

### TLS Inspection and Trust

**"Self-signed certificate in chain" means the proxy is working as designed.** TLS-inspecting proxies like Zscaler or Netskope re-sign traffic with the corporate root CA. Claude Code trusts the OS system trust store by default, so on a well-managed fleet this usually just works. When it doesn't, the corporate root certificate isn't where Node can see it.

**The fix is to point at it directly, not to disable verification.** Any suggestion of turning off TLS checks fails the client's own security review — and it should.

```bash
# Trust the corporate root CA directly
export NODE_EXTRA_CA_CERTS=/etc/ssl/corp-root-ca.pem

# Control which trust stores are used
export CLAUDE_CODE_CERT_STORE=system

# Client-certificate (mTLS) environments
export CLAUDE_CODE_CLIENT_CERT=/path/to/client-cert.pem
export CLAUDE_CODE_CLIENT_KEY=/path/to/client-key.pem
```

⚠️ **Fact-check — the cert store default.** This lesson's code comment says the `CLAUDE_CODE_CERT_STORE` default is `system`. It isn't: the docs state *"The default is `bundled,system`"* — both stores. (Lesson 2.3's reference table in Course 2 has this right; this lesson is the one that drifts.) It matters in practice, because a fleet relying on the bundled store as well as the system one behaves differently once someone "helpfully" sets `system` explicitly.

### The Allowlist Conversation

The network team **will** ask. Handing them the list in the first meeting, with rationale per domain, is the difference between a same-week approval and a three-week change request.

| Category | Domain(s) | Why it's needed |
|---|---|---|
| **Model and API** | `api.anthropic.com` | Claude API requests on the direct path — **and the WebFetch domain safety check on *every* path**. Block it on a Bedrock deployment and WebFetch fails even though model traffic flows fine. |
| **Authentication** | `claude.ai` · `platform.claude.com` | Account authentication for Claude.ai and Console accounts respectively. On Bedrock, Vertex and Foundry, auth goes to the cloud provider instead, so these mostly matter on the direct path. |
| **Distribution** | `downloads.claude.ai` | Native installer, auto-updater, and plugin executable downloads. Clients distributing Claude Code through their own artefact registry can often skip this for end users. |
| **Cloud paths** | Provider endpoints instead | Model and auth traffic goes to the provider's endpoints, usually already reachable. Optional telemetry to Anthropic defaults off (Lesson 3.2). **Verify the final posture with `/status` inside Claude Code.** |

💡 **The WebFetch preflight is confirmed, and it has an off switch.** The docs say the WebFetch tool *"still calls `api.anthropic.com` for its domain safety check unless you set `skipWebFetchPreflight: true` in settings."* That setting name is the piece the course leaves out — and it's exactly what an air-gapped or strictly-allowlisted client will need.

### Managed Settings: The Org-Level Policy Layer

Once the allowlist is approved, IT's next question is *"how do we make sure every developer uses the right configuration?"*

`managed-settings.json` sits at the **top of the settings hierarchy** — above user and project settings, and per the docs above command-line arguments too. Rules set here **cannot be overridden by individual developers**. Use it to lock permissions, enforce allowed MCP servers, require SSO login, and pin version floors.

**Three delivery paths**, all requiring admin rights — which is the point:

1. **Server-managed** via the Anthropic admin console (Enterprise).
2. **MDM / OS-level** — plist on macOS, registry on Windows; deployed through Jamf, Kandji or similar.
3. **File-based** — written to the OS system directory:

| OS | Managed settings path |
|---|---|
| macOS | `/Library/Application Support/ClaudeCode/` |
| Linux / WSL | `/etc/claude-code/` |
| Windows | `C:\Program Files\ClaudeCode\` |

💡 **The two managed-only settings the course names but doesn't spell:** enforce SSO with `"forceLoginOrgUUID": "<your-org-uuid>"`, and pin a version floor with `"requiredMinimumVersion": "2.1.200"`. Both are managed-only and cannot be overridden by user or project settings.

### Exam Focus: Proxy and Managed Settings Distinctions

- **Proxy ≠ gateway.** The proxy gets traffic out of the building (perimeter, already exists, env vars); the gateway governs model traffic (deliberate deployment, base-URL override). They stack. Confusing the two is the likely distractor.
- **SOCKS is unsupported, full stop.** NTLM/Kerberos can't be spoken directly either — the answer is an LLM gateway that handles that auth.
- **"Self-signed certificate in chain" = TLS inspection working as designed.** The fix is `NODE_EXTRA_CA_CERTS`; **`NODE_TLS_REJECT_UNAUTHORIZED=0` is always the wrong answer** and fails the client's own security review.
- **`api.anthropic.com` is needed on every path** because of the WebFetch domain safety check — the most counter-intuitive fact in this lesson and prime exam material.
- **Managed settings sit at the top of the hierarchy** and can't be overridden by developers; three delivery routes, all admin-gated.
- **Perimeter work is pre-kickoff work.** Any answer that puts proxy discovery in Week 1 has already failed.

### Scenario Simulation: Halvern Bank Install Clinic

**Setup:** Week 1, Day 1. Kickoff went well, the install session is now, and nothing connects. Forty terminals hanging.

**Decision 1 — Everything hangs.** Forty people, one hour booked, zero working installs.

| Option | Verdict | Why |
|---|---|---|
| **A · Get the network team on the call** | ✓ **Strong call** | Ask the two questions that matter — does outbound traffic transit a proxy, and is TLS inspection on? Everything every terminal does next depends on the answers. **The fix becomes a configuration task instead of a mystery.** |
| B · Everyone uninstall and reinstall | ✗ | Forty *identical* failures point at something common to all forty — the network — not forty bad builds. |
| C · Test one laptop on a phone hotspot | ✗ *(defensible)* | Genuinely diagnostic and fast, but it confirms what the network team can tell you outright while burning clinic time. |

**Decision 2 — Proxy confirmed** at `proxy.halvern.net:8080`. How do you roll the fix to forty machines?

| Option | Verdict | Why |
|---|---|---|
| A · Post export commands in the channel | ✗ | Works within the hour for whoever does it right — and silently fails for whoever doesn't. Fixes a session, not a deployment. |
| **B · Push `HTTPS_PROXY` and `NO_PROXY` via MDM** | ✓ **Strong call** | One settings file, every machine — including wave two's two hundred installs and every laptop reimaged next quarter. **The difference between fixing a session and fixing the deployment.** |
| C · Point at the SOCKS endpoint instead | ✗ | SOCKS is explicitly unsupported. |

**Decision 3 — The certificate error.** `self-signed certificate in certificate chain`, and a developer suggests `NODE_TLS_REJECT_UNAUTHORIZED=0`.

| Option | Verdict | Why |
|---|---|---|
| A · Use the flag as a temporary unblock | ✗ | Disables TLS verification fleet-wide. "Temporary" fixes like this survive to production and fail the security review that follows. |
| **B · Point `NODE_EXTRA_CA_CERTS` at the corporate root CA** | ✓ **Strong call** | The TLS-inspecting proxy is re-signing traffic; trust its root certificate explicitly and ship it **in the same managed settings block as the proxy**. The error disappears for everyone at once. |
| C · Request a TLS-inspection bypass for the API domains | ✗ *(defensible)* | Legitimate, but it's a security change request with its own approval cycle — slower than trusting the certificate you already have. |

**Decision 4 — Security wants the list**, in writing, before wave two.

| Option | Verdict | Why |
|---|---|---|
| **A · Send the allowlist with rationale per domain** | ✓ **Strong call** | API, auth and download domains each with purpose, **plus the WebFetch preflight nuance nobody expects**, and which telemetry endpoints are optional and how to disable them. Security approves wave two the same week and files the memo as the reference doc for the next tool review. |
| B · Suggest `*.anthropic.com` and `*.claude.ai` | ✗ | Wildcards are convenient for you and a red flag to a security team — they approve scope, not convenience. |
| C · "It's all standard HTTPS on port 443" | ✗ | True and useless; it answers a question they didn't ask and dodges the one they did. |

**The debrief:** diagnosed at the perimeter, fixed in managed settings, trusted the right certificate, and handed security a list they could approve on first read. **This is the network posture section of the Deployment Decision Doc, executed live.**

---

## Lesson 3.4: A Proxy Passes Traffic, a Gateway Understands It

*Lesson 4 of 5 · Deployment Architecture*

Enterprise clients with multiple development teams making model calls will eventually ask: **who is spending what?** A proxy cannot answer that question. A gateway can.

### Proxy vs Gateway

| | Proxy | Gateway |
|---|---|---|
| **What it does** | Forwards traffic — routes requests from inside the network to an external endpoint | Understands model traffic — parses the request, applies auth policy, attributes cost to a team, enforces rate limits, logs the interaction, routes to the right provider |
| **Controls applied** | Firewall rules, TLS inspection, egress controls | Auth policy, budgets, attribution, audit |
| **Depth** | **Sees packets. Does not understand what is inside them.** | Reads and acts on the contents |

> **The proxy gets traffic out of the building. The gateway governs what happens to it.**

### Five Capabilities a Proxy Cannot Replicate

A proxy has no concept of a team, a budget, or a provider. A gateway has all three.

| # | Capability | What it gives the client |
|---|---|---|
| 1 | **Centralised authentication** | Provider credentials live in one place the platform team controls; developers hold short-lived gateway tokens. **Credential rotation happens once, centrally**, not across every developer machine. |
| 2 | **Per-team cost attribution** | Session headers map each request to a team token, answering "who spent what" without parsing request bodies or estimating from cloud invoices. |
| 3 | **Budget enforcement** | Rate limits and spend caps applied per team **at the request boundary, before the model call is made**. An enforcement feature, not a reporting feature. |
| 4 | **Model routing** | Switch providers or model versions behind a stable endpoint — a client running Bedrock and Vertex side by side presents both through one base URL, with **no developer machine changes on a provider swap**. |
| 5 | **Compliance audit logging** | Every model interaction logged in the client's own stack. On cloud paths where telemetry to Anthropic defaults off (Lesson 3.2), **the gateway audit log is where observability comes from**. |

💡 **Positioning principle:** every enterprise client with more than one team will eventually ask who is spending what. **Recommend a gateway before they ask, not after the first invoice surprises someone.**

### Gateway Configuration by Path

The pattern is identical across deployment paths — only the variable names change.

```bash
# Gateway exposing the Anthropic API format
export ANTHROPIC_BASE_URL=https://llm-gateway.client.com
export ANTHROPIC_AUTH_TOKEN=team-token-from-gateway

# Bedrock behind the gateway
export CLAUDE_CODE_USE_BEDROCK=1
export ANTHROPIC_BEDROCK_BASE_URL=https://llm-gateway.client.com/bedrock
export CLAUDE_CODE_SKIP_BEDROCK_AUTH=1

# Vertex behind the gateway
export CLAUDE_CODE_USE_VERTEX=1
export ANTHROPIC_VERTEX_BASE_URL=https://llm-gateway.client.com/vertex
export CLAUDE_CODE_SKIP_VERTEX_AUTH=1
```

**The skip-auth flags are the centralised-auth payoff in code:** Claude Code stops signing requests itself because the gateway injects provider credentials server-side.

For rotating per-user tokens, configure **`apiKeyHelper`** in settings to run a script that fetches from the client's vault.

💡 **Docs detail worth having:** `apiKeyHelper` can be set at any settings scope, and the value it returns is sent as both the `X-Api-Key` header and `Authorization: Bearer`. Control refresh frequency with **`CLAUDE_CODE_API_KEY_HELPER_TTL_MS`** — the piece the course omits, and the one that determines whether rotation actually takes effect.

⚠️ **The gateway acceptance criterion:** the gateway **must forward `anthropic-beta` and `anthropic-version` headers intact**. A gateway that strips them silently degrades Claude Code features, and that failure looks like a product bug until someone inspects the traffic. The docs are firmer than the course here on two points: **don't allowlist individual header values**, because the set changes with Claude Code releases; and when a developer authenticates with a claude.ai login, `anthropic-beta` also carries an OAuth capability the upstream requires — **stripping it fails those requests with a `401`**. Put this in the platform team's acceptance criteria as a pilot go/no-go.

### Session Headers and Per-Team Chargeback

Every Claude Code request carries attribution headers a gateway can read **without parsing the request body**. These three are the foundation of per-team chargeback.

| Header | Level | What it does |
|---|---|---|
| `x-claude-code-session-id` | Session | A unique ID for the current session. The gateway aggregates all requests in a session under this ID, giving session-level cost and duration reporting. |
| `x-claude-code-agent-id` | Subagent | Present on requests from subagents. When Claude Code fans out into parallel subagents, each carries its own agent ID so cost attributes to individual agent threads. |
| `x-claude-code-parent-agent-id` | Parent relationship | Links a subagent to its parent, enabling **full nested attribution** — a session that spawns five subagents still rolls up into a single team's cost report. |

> **Header casing:** the docs give these in lowercase; the course writes them title-case (`X-Claude-Code-Session-Id`). HTTP header names are case-insensitive, so both are correct — don't let the difference throw you in an exam question.

**What this enables:** map gateway tokens to teams and the three headers give you cost per team per week, sessions per developer, and budget alerts before the next invoice. **The CoE metrics review and the CFO conversation, served by the same data pipe.**

💡 **For non-technical leads:** these headers are what enable per-team cost reporting in the Day 30 readout. You don't configure them — Claude Code sends them automatically and the gateway reads them.

### LiteLLM and the Supply Chain Warning

The course presents **LiteLLM** as Anthropic's reference gateway implementation, noting that LiteLLM proxies support both Anthropic Messages format and OpenAI-compatible pass-through — so a client already running OpenAI-format tooling can serve both workflows from one gateway. The base-URL override and skip-auth flags work identically whether the path is the Claude API, Bedrock, or Vertex.

⚠️ **Fact-check on the "reference implementation" framing.** LiteLLM isn't identified as Anthropic's reference implementation in the current gateway documentation, which describes a gateway *protocol* and points at Anthropic's own gateway. LiteLLM remains a widely used and legitimate option — just don't tell a client it carries Anthropic's official blessing.

🚨 **The supply chain warning is real — and worth taking seriously.** In March 2026, LiteLLM PyPI versions **1.82.7 and 1.82.8** were compromised with a multi-stage credential stealer. Confirmed details from the public advisories:

- `1.82.8` shipped a malicious `litellm_init.pth` file registered in the package's own `RECORD` with a valid SHA-256 hash; `1.82.7` embedded the identical payload as a base64 blob inside `litellm/proxy/proxy_server.py`.
- The payload harvested **passwords, SSH and private keys, AWS credentials, Kubernetes secrets, Google Cloud credentials, Slack and Discord tokens, and general API keys**.
- The packages were live on PyPI for roughly two hours against a baseline of ~3 million daily downloads, and the incident was linked to the broader **TeamPCP** supply chain campaign that also hit Trivy.
- **Anyone who installed or ran those versions should treat every credential available in that environment as exposed, and rotate accordingly.**

Note that this advisory is **not** in Anthropic's documentation — it comes from LiteLLM's own security notice, PyPI, and multiple security vendors. Verify the current safe version before any client deployment. This is a supply chain risk, not a product limitation — but it's exactly the sort of thing a client's security team will ask whether you knew about.

*Sources: [LiteLLM security update](https://docs.litellm.ai/blog/security-update-march-2026) · [BerriAI/litellm issue #24518](https://github.com/BerriAI/litellm/issues/24518) · [Sonatype](https://www.sonatype.com/blog/compromised-litellm-pypi-package-delivers-multi-stage-credential-stealer) · [StepSecurity](https://www.stepsecurity.io/blog/litellm-credential-stealer-hidden-in-pypi-wheel) · [CSO Online](https://www.csoonline.com/article/4149905/pypi-warns-developers-after-litellm-malware-found-stealing-cloud-and-ci-cd-credentials.html)*

### Exam Focus: Gateway Distinctions

- **The one-line distinction:** a proxy sees packets, a gateway understands them. Proxy = perimeter, already exists, env vars. Gateway = deliberate deployment, base-URL override.
- **The trigger for recommending a gateway:** more than one team, a chargeback requirement, or multi-cloud routing. Recommend *before* the first surprising invoice.
- **Budget enforcement happens at the request boundary, before the model call** — it's enforcement, not reporting. That distinction is exam-shaped.
- **Skip-auth flags exist because the gateway signs requests instead of Claude Code** — `CLAUDE_CODE_SKIP_BEDROCK_AUTH` / `CLAUDE_CODE_SKIP_VERTEX_AUTH`.
- **The three session headers and what each level attributes** — session, subagent, parent — and that Claude Code sends them automatically.
- **Header forwarding is the go/no-go acceptance criterion.** `anthropic-beta` and `anthropic-version` must pass through unchanged; stripping them looks like a product bug.
- **On cloud paths the gateway audit log *is* the observability story**, because telemetry to Anthropic defaults off.

### Course Artifact: Gateway Recommendation and Configuration

This lesson contributes the **gateway section** of the Deployment Decision Doc:

1. **State whether the client requires a gateway**, using the positioning principle as the criterion: more than one team, a chargeback requirement, or multi-cloud routing need.
2. **If yes, record which deployment path the gateway will front** (Claude API, Bedrock, Vertex, or a combination) and confirm **which skip-auth flags apply** for each.
3. **Note the acceptance criterion for the platform team handoff** — the gateway must forward `anthropic-beta` and `anthropic-version` intact. Flag it as a pilot go/no-go requirement.
4. **If recommending LiteLLM, confirm the installed version** against current advisories before recording it — and never `1.82.7` or `1.82.8`.

---

## Lesson 3.5: Answer the Security Questionnaire in the Room

*Lesson 5 of 5 · Deployment Architecture*

Every activation plan starts with the security onboarding questionnaire, because **nothing else proceeds until it clears**. This lesson turns it from a form you fear into a meeting you run.

### The Three Questions That Decide the Gate

| # | The question | The short answer |
|---|---|---|
| 1 | *"Does our data train your models?"* | **No, not under commercial terms** — with one opt-in exception you must know about. |
| 2 | *"What do you retain, and for how long?"* | Governed by the customer agreement; **30 days is the documented commercial default**, and ZDR is the no-server-side-persistence option on one specific path. |
| 3 | *"Where does our data physically go?"* | It depends on the path chosen in Lesson 3.1 — **and one path behaves differently than clients assume**. |

> You've already practised the stakes: in the Meridian scenario, one wrong ZDR answer in front of a CISO cost more credibility than any architecture diagram earned back.

### Training and Retention: The Complete Answers

**Half-right answers are worse than no answer, because security teams verify.**

**Training.** Anthropic does not train generative models on code or prompts sent to Claude Code under commercial terms — Team, Enterprise, API and the cloud paths alike. The one exception is **explicit opt-in**, such as the Development Partner Program, which an org admin must actively join. Confirmed verbatim in the docs, including that the programme *"is available only for Anthropic first-party API, and not for Amazon Bedrock or Google Cloud's Agent Platform users."*

💡 **Say "no, unless you explicitly opt in," not "no, never".** The qualified version survives the client's own research when their analyst finds the Development Partner Program documentation next week.

**Server-side retention.** Governed by the customer agreement — and the documented default for commercial users (Team, Enterprise, API) is a **30-day retention period**. Confirm the specific window for the client's plan with the account team, but the number is documented rather than unquotable.

**Local retention — the answer endpoint-security teams actually need.** Claude Code caches session transcripts **locally in plaintext**, and the docs are specific: stored under **`~/.claude/projects/` for 30 days by default** to enable session resumption, adjustable with the **`cleanupPeriodDays`** setting. **That's a device-management conversation, not a cloud one** — and volunteering it is what signals you know where the data actually is.

### Encryption at Rest by Path

| Path | Encryption | Key control |
|---|---|---|
| **Anthropic direct** | AES-256, infrastructure-level disk encryption | Anthropic-managed; ZDR available as the no-server-side-persistence option for eligible Enterprise orgs |
| **Amazon Bedrock** | AES-256 with AWS-managed keys | Customer-managed keys available through **KMS**; retention and key policy governed by controls the client already audits |
| **Google Vertex AI** | Google-managed encryption keys by default | Customer-managed (**CMEK**) available — same logic as Bedrock, the client's cloud governance applies |
| **Microsoft Foundry** | Depends on the hosting option — see below | The one that surprises people |

⚠️ **Fact-check — Foundry is not one thing, and this is the most important correction in the course.** The course teaches flatly that "Foundry requests route to Anthropic-operated infrastructure, unlike Bedrock and Vertex," and its scenario calls this the single most valuable fact in the course. The documentation is more precise: **Foundry has two hosting options.**

> *"Microsoft Foundry: Depends on the deployment's hosting option. For **Hosted on Azure** deployments, prompts and completions remain within Azure; only usage metadata and content flagged by Anthropic's safety systems egress to Anthropic. For **Hosted on Anthropic** deployments, requests route to Anthropic infrastructure with AES-256 disk encryption."*

So the course's claim is true **only for the "Hosted on Anthropic" option**. For a residency-driven client the right move isn't "Foundry doesn't keep data in your tenancy" — it's **"which Foundry hosting option are you provisioning?"**, because "Hosted on Azure" does keep prompts and completions inside Azure. Answer the exam with the course's framing; ask the hosting-option question on a real call, or you may talk a client off a path that would have met their requirement.

### ZDR, Precisely

**Zero data retention is a scope, not a slogan.** It applies to Claude Code on Claude for Enterprise, **enabled per organisation by the Anthropic account team after eligibility review**. It is *not* in the standard Enterprise plan by default, and *not* available on the cloud paths.

| | Detail |
|---|---|
| **What it covers** | Claude Code inference, full stop. Prompts and model responses are processed in real time and not stored after the response returns, regardless of model — except where law or abuse-handling requires. Admin capabilities (cost controls, analytics, audit logs) keep working. |
| **What it does *not* cover** | claude.ai chat, Cowork, admin metadata such as seat assignments, and anything third-party MCP servers process. |
| **What it disables outright** | Claude Code on the web, remote/cloud desktop sessions, Artifacts, Remote Control, and `/feedback` — all require server-side storage. |
| **The exception that stays** | Flagged sessions can still be retained **up to 2 years** where a session is flagged for a usage-policy violation. |

Two more things worth saying in the room:

- **Analytics under ZDR shows usage metrics but not contribution metrics**, so the Day 30 scorecard should be designed around what will actually be measurable.
- **Each new org under the same account needs its own enablement** — a detail that bites multi-org enterprises at rollout.

> **A client who wants ZDR and Claude Code on the web is choosing between them.** Name the trade; don't let it become a broken promise.

### Residency and Certifications

If the client has a hard residency requirement, **the cloud paths are where region control lives**: Bedrock offers region selection across AWS regions; Vertex offers global, multi-region and regional endpoints. On the direct path, service availability follows Anthropic's supported countries, and **specific region-level processing guarantees are an account-team conversation** — the honest move is to say so rather than improvise one.

For the certification half, the artefact set is self-serve at **`trust.anthropic.com`**: SOC 2 Type 2, ISO 27001:2022, ISO/IEC 27017 and 27018 (cloud security and privacy), ISO/IEC 42001 (AI management systems), CSA STAR Level 2, HIPAA with BAA available, GDPR, NIST 800-171 attestation, FedRAMP High through Claude for Government, and annual third-party penetration test summaries.

> **Knowing that list from memory is optional. Knowing it's all downloadable the same day the CISO asks is not.**

*(The Trust Center URL is confirmed; the specific certification line-up above is as the course gives it and wasn't independently re-verified item by item — check the portal before quoting a specific framework to a client.)*

💡 **Working rule:** answer from the facts you can cite, name the one thing you'll verify, and **never improvise a guarantee**. Security teams forgive "I'll confirm the region commitment." They don't forgive a wrong yes.

### Exam Focus: Security Questionnaire Distinctions

- **The training answer is a *qualified* no** — "not under commercial terms, unless you explicitly opt in." Unqualified "never" and vague "it's anonymised" are both wrong; the latter is a fabrication.
- **Retention has two halves**, and the local one is what earns trust: `~/.claude/projects/`, plaintext, 30 days, `cleanupPeriodDays`. An answer covering only server-side retention is incomplete.
- **ZDR is per-org, after eligibility review, on Enterprise only** — never bundled by default, never on cloud paths.
- **ZDR disables the web surface, remote sessions and `/feedback`.** "ZDR plus Claude Code on the web" is the trap; they conflict.
- **Flagged sessions retain up to 2 years** even under ZDR — the caveat that makes the answer survive verification.
- **Foundry is the residency curveball.** Course answer: it routes to Anthropic infrastructure unlike Bedrock/Vertex. Reality: that depends on the hosting option.
- **Certifications are self-serve at the Trust Center** — "I'll raise a request with legal" and "we're SOC 2, that should cover it" are both losing answers.

### Scenario Simulation: Corvane Health Security Review

**Setup:** a life-sciences client, pre-kickoff, and the CISO wants answers in the meeting rather than a follow-up email. Five questions.

**Q1 — Training:** *"Will our source code be used to train your models?"*

| Option | Verdict | Why |
|---|---|---|
| **A · "No, not under commercial terms, unless you explicitly opt in"** | ✓ **Strong call** | The qualified no survives the CISO's own research. When their analyst finds the Development Partner Program docs next week, your answer already accounted for it. |
| B · "It's anonymised before any training use" | ✗ | Describes something that isn't happening — a fabrication a security team will catch. |
| C · "Let me send you the data usage policy after this" | ✗ | Defers a question you can answer precisely, in a meeting convened to get answers. |

**Q2 — Retention:** *"If we go Enterprise direct without ZDR, what exactly is retained, and where?"*

| Option | Verdict | Why |
|---|---|---|
| A · "Governed by the agreement; check with your account team" | ✗ *(defensible)* | The server-side answer without the local-transcript piece the endpoint team needs. |
| **B · "30 days server-side, plus local transcripts on each laptop"** | ✓ **Strong call** | Session transcripts cache in plaintext on developer machines for 30 days by default, configurable — which belongs in their device-management review. **The local-transcript detail is the one that earns trust**: it shows you know where the data actually is, not just what the brochure says. |
| C · "Nothing is stored; sessions are ephemeral" | ✗ | Flatly wrong in both halves. |

> **Note the course's internal inconsistency here** — its body text advises against quoting a retention number, while its scenario rewards "30 days". The documentation resolves it in the scenario's favour: 30 days is the documented commercial default. Quote it, and still confirm the client's specific plan.

**Q3 — ZDR:** *"We want ZDR, and our teams are excited about Claude Code on the web. Both, yes?"*

| Option | Verdict | Why |
|---|---|---|
| A · "Yes, both — standard Enterprise package" | ✗ | Wrong twice: they conflict, and ZDR isn't bundled by default. |
| **B · "They conflict. ZDR disables the web surface; let's choose deliberately"** | ✓ **Strong call** | ZDR disables Claude Code on the web, remote sessions and `/feedback` because they need server-side storage, and it's enabled per org after eligibility review. **You named the conflict before it could become a broken promise.** |
| C · "Secure ZDR first, revisit the web surface later" | ✗ | Defers a trade the client should make with open eyes — and quietly makes it for them. |

**Q4 — Residency:** *"We're an Azure shop, so we'd use Foundry, and everything stays in our tenancy. Correct?"*

| Option | Verdict | Why |
|---|---|---|
| A · "Broadly yes; I'll validate the specifics" | ✗ *(defensible)* | Hedged, and leaves a residency assumption standing unchallenged. |
| B · "Correct, it's all inside your Azure boundary" | ✗ | Assumes the answer the client wants without checking the deployment's hosting option. |
| **C · "No — Foundry routes to Anthropic infrastructure"** | ✓ **Strong call (per the course)** | The course's point: if hard tenancy residency is the requirement, Bedrock or Vertex satisfies it the way they're assuming and Foundry doesn't. **You may have just changed the path recommendation in the room, which is exactly when it's cheap to change.** |

⚠️ **The correction that matters most in this course.** Answer C is right *for the "Hosted on Anthropic" Foundry option only*. Under **"Hosted on Azure"**, prompts and completions stay within Azure and only usage metadata plus safety-flagged content egresses. On a real call the sharper move is to ask **which hosting option they're provisioning** before declaring the residency requirement unmet — the course's version risks steering an Azure client off a path that would have worked.

**Q5 — Evidence:** *"Send me your certifications and latest pen-test results by Friday."*

| Option | Verdict | Why |
|---|---|---|
| **A · "You'll have them today, from the Trust Center"** | ✓ **Strong call** | SOC 2 Type 2, ISO 27001 and 42001, HIPAA BAA documentation and the annual pen-test summary are self-serve. **Links in their inbox before the meeting ends** — the Friday deadline dissolves and the first impression of Anthropic's compliance story is "self-serve and immediate." |
| B · "We're SOC 2 certified; that should cover your framework" | ✗ | Decides for the security team which framework matters to them. |
| C · "I'll raise a request with Anthropic legal" | ✗ | Invents a two-week process for documents available today. |

**The debrief:** five questionnaire answers, in the room, each accurate down to the nuance that survives verification. **This is the compliance posture section of the Deployment Decision Doc** — and with it the course outcome: you can recommend a deployment path and defend the full posture behind it.

### Course Artifact: The Completed Deployment Decision Doc

This is the final section. With it the doc carries everything an engagement lead needs: path recommendation, parity-gap memo, network posture, gateway design, and compliance posture.

1. **Write the compliance section** for your sample client: the training answer, the retention answer **including local transcripts**, and the ZDR position with its trade-offs.
2. **Add the residency statement** for your recommended path and the certification artefacts you'd send, with the Trust Center as source.
3. **Assemble all five sections**, then have a colleague play the client CISO and **red-team it for fifteen minutes**. Every question they ask that the doc can't answer is your edit list.

---

## Course Wrap-Up: Deployment Architecture

Five lessons ago, deployment was a checkbox. Now it's a sequence you own: the **path decision** driven by commitments and compliance (3.1), the **gaps flagged before contract** (3.2), the **network posture** configured for Day 1 (3.3), the **gateway** that governs and attributes model traffic (3.4), and a **security questionnaire you answer in the room** (3.5).

💡 **Practice drill from the course:** take a sample client profile and recommend a deployment path, writing up the rationale — cloud commitments, data residency position, and the parity gaps that would affect this client. That's the core of the Deployment Decision Doc, and the judgment call you'll make on every engagement.

**Up next:** *Configuration and Customisation* — the configuration decisions that shape how developers experience Claude Code across a client organisation: CLAUDE.md, managed settings, and permission policies. Notes from that course will be filed as a Course 4 document alongside this one.

---
