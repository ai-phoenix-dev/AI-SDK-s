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
| **Course 4: Configuration and Customisation** | CLAUDE.md, managed settings and permission policies — customising a deployment for the client's security posture and team workflows | ⏳ Not yet filed |

**Course artefacts built across the track:**

- **Installation Configuration Pack** — the leave-behind for a client's IT and DevOps leads. The *settings section* comes from Lesson 2.4 (sandbox scoping, network controls, authentication method); the *container spec section* from Lesson 2.5 (devcontainer definition, headless invocation pattern, CI integration path).

---

## Where the Course Material Diverges from Current Docs

The consolidated register of every flagged discrepancy. Worth reading straight through before the exam — knowing which facts are course-specific is what stops a documentation-accurate answer from costing you a mark, and vice versa on a client call.

| Course topic | What the course says | What current docs say | How to handle it |
|---|---|---|---|
| Sonnet 4.6 effort ceiling (1.2) | Effort "goes up to high" | Sonnet 4.6 supports low/medium/high/**max**; `xhigh` arrived with Opus 4.7 and is Opus-only | Exam: course framing. Client work: the documented ladder. |
| Microsoft's cloud-native path (1.3) | "Microsoft Azure AI Foundry" | Now **Microsoft Foundry** | Both names are exam-acceptable. |
| Network endpoints (2.1) | Five endpoints | Also requires `mcp-proxy.anthropic.com`, `storage.googleapis.com`, `bridge.claudeusercontent.com`, `code.claude.com`, and Datadog telemetry hosts | Memorise the five. Send IT the full list. |
| Settings hierarchy (2.2) | Four levels: managed → CLI flags → project → user | Five: `.claude/settings.local.json` sits between CLI flags and shared project settings | Exam: four. Deployment: five. |
| Shift+Tab modes (2.3) | Three modes | Cycles the standard modes **plus any custom modes** a deployment enables | Answer three; don't be surprised by more. |
| `CLAUDE_CODE_MAX_TURNS` (2.3) | An environment variable for turn limits | Not in the env-vars reference; turn limits are documented as the `--max-turns` flag | Verify before putting it in a client config. |
| Isolation matrix — web access (2.4) | Bash sandbox does not restrict web access | The Bash sandbox **does** restrict network for Bash subprocesses via proxy; in-process calls like `WebFetch` are permission-gated instead | Don't recite the course cell to a security team. |
| Isolation matrix — MCP/hooks (2.4) | Sandbox runtime does not restrict MCP servers or hooks | The sandbox runtime "constrains every tool, hook, and MCP server in the session, not only Bash" | Its real coverage is close to the container column. |
| Managed deny rules (2.4) | Cannot be overridden by local config | Permission arrays **merge across scopes** by default; locking requires `allowManagedReadPathsOnly` and/or `allowManagedDomainsOnly` | Set the locks before promising immutability. |
| `permissions.defaultMode` (2.4) | A settings key taking `default`/`acceptEdits`/`plan`/`auto` | The mode *names* are real (plus `bypassPermissions`), but the settings key itself couldn't be confirmed in the reference | Verify against the settings reference before shipping a config pack. |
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

---
