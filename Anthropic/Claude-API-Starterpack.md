# Claude API Starterpack

*A practical reference for working with the Claude API. Built from course notes and fact-checked against Anthropic's official documentation.*

---

## Introduction to the Claude API

The **Claude API** is Anthropic's programmatic interface for building applications powered by Claude. Instead of using Claude through the web app or desktop chat, you send requests to an HTTP endpoint and get back Claude's responses — the same intelligence, but wired into whatever you're building: a backend service, a mobile app, an internal tool, an automation script, an AI agent, or a product feature.

### What the API actually gives you

At its simplest, the Claude API is a single endpoint (`/v1/messages`) that takes a conversation and returns Claude's reply. But around that core, Anthropic provides a full developer platform:

- **Multiple model tiers** (Opus, Sonnet, Haiku) so you can match cost to task complexity.
- **Large context windows** — up to 1 million tokens on current-generation models, enough to feed in entire books, codebases, or document collections in a single request.
- **Tool use / function calling** so Claude can call your own functions, hit external APIs, or use Anthropic-provided server-side tools like web search and code execution.
- **Vision** — text and image input, with text output.
- **Extended thinking** — an optional mode where Claude generates visible internal reasoning before its final answer, useful for complex problems.
- **Prompt caching** — reuse expensive parts of a prompt across requests at a fraction of the cost (up to 90% savings on repeated input).
- **Batch API** — process large volumes asynchronously for a 50% discount when you don't need real-time responses.
- **MCP (Model Context Protocol) support** — connect Claude to external data sources and tools via a standardized open protocol.
- **SDKs** for Python, TypeScript, Java, Go, and other languages — so you don't have to handcraft HTTP requests.

### Where you can access it

The same Claude models are available through three main channels:

- **Claude API (direct)** — Anthropic's first-party API at `api.anthropic.com`, managed through the Claude Console.
- **AWS Bedrock** — Claude as a managed service inside AWS, for teams already living in that ecosystem.
- **Google Vertex AI** — Claude available inside Google Cloud's AI platform.

Third-party platforms (Bedrock, Vertex) have their own regional pricing and billing. The rest of this document focuses on the first-party Claude API.

### Who it's for

The Claude API is aimed at developers, product teams, and organizations building Claude-powered applications. If you want to use Claude yourself for day-to-day work, the web app, desktop app, and Cowork are the right entry points. If you want Claude embedded in *your* product, automation, or service — or you want programmatic control over how Claude is called — the API is the path.

### How billing works

The API is **usage-based**. You pay per token, priced separately for input (what you send Claude) and output (what Claude writes back). Output tokens cost roughly 5x input tokens across every current model. Your bill is the sum of every request you make, metered at the per-million-token rate of whichever model you called.

A few things that change effective per-token cost:

- **Prompt caching** — up to 90% off repeated input content (system prompts, long documents, conversation history).
- **Batch API** — 50% off when you can wait up to 24 hours for results.
- **Long-context pricing** — requests over 200K input tokens on supported 1M-context models may switch to long-context rates.
- **Fast mode** (Opus 4.6, research preview) — premium pricing (6x standard) for significantly faster output.

Pricing and available features change regularly, so always verify current rates on Anthropic's official [pricing page](https://www.anthropic.com/pricing) before making budget decisions.

---

## Claude Model Family

Claude models come in three capability tiers that trade off intelligence, speed, and cost. As of April 2026, the current-generation recommended models are **Claude Opus 4.6**, **Claude Sonnet 4.6**, and **Claude Haiku 4.5**.

All three support text and image input, text output, vision, multilingual capabilities, extended thinking, tool use, and prompt caching.

### Model comparison

| Attribute | Claude Opus 4.6 | Claude Sonnet 4.6 | Claude Haiku 4.5 |
|---|---|---|---|
| **Description** | Anthropic's flagship model and most intelligent broadly available Claude. Built for the hardest problems — complex reasoning, multi-step agent work, long-horizon planning, and tricky edge cases. | The balanced workhorse. Strong reasoning and coding at a fraction of Opus's cost, fast enough for real-time use, and Anthropic's recommended default for most production workloads. | The speed-and-efficiency tier. Fastest and cheapest current-generation model. Matches older Sonnet 4 on coding at a fraction of the cost. Ideal for high-volume, latency-sensitive workloads. |
| **Input cost (per 1M tokens)** | $5 | $3 | $1 |
| **Output cost (per 1M tokens)** | $25 | $15 | $5 |
| **Context window** | 1M tokens (standard rate) | 1M tokens (standard rate) | 200K tokens |
| **Max output** | 64K tokens (up to 300K via Batch API beta) | 128K tokens (up to 300K via Batch API beta) | 64K tokens |
| **Comparative latency** | Slowest of the three — trades speed for deeper reasoning | Fast — suitable for real-time interactive use | Fastest — dramatically quicker than Opus, noticeably quicker than Sonnet |
| **Extended thinking** | ✅ Supported (adaptive thinking available) | ✅ Supported (adaptive thinking available) | ✅ Supported |
| **Vision / image input** | ✅ | ✅ | ✅ |
| **Tool use** | ✅ | ✅ | ✅ |
| **Best used for** | Complex agentic workflows, deep research, multi-step reasoning, advanced coding across large codebases, hardest problems where quality matters more than speed or cost | Everyday production workloads, most coding tasks, agent building, content generation, document analysis, chat applications — the sensible default for almost everything | Classification, triage, summarization, simple generation, real-time chat, interactive tools, high-volume pipelines where speed and cost dominate |
| **Model ID (API string)** | `claude-opus-4-6` | `claude-sonnet-4-6` | `claude-haiku-4-5-20251001` |

### Pricing notes

- **Output is ~5× input across all tiers.** Output-heavy workloads (agents, content generation, long responses) will burn through budget faster than input-heavy ones (classification, extraction, summarization).
- **The price gap between tiers is much smaller than it used to be.** Opus 4.6 at $5/$25 is roughly 66% cheaper than the previous Opus 4.1 ($15/$75), and the Opus-to-Sonnet multiplier is now under 2× (it used to be 5×).
- **Haiku 4.5 is 5× cheaper than Sonnet 4.6** but significantly more capable than older Haiku generations — extended thinking support, 64K max output, and quality improvements across every task type.
- **Requests over 200K input tokens** on the 1M-context models may be billed at long-context rates. Check the official pricing page for current thresholds.

### A common routing pattern

Most production teams don't use one model for everything. A typical split is **70% Haiku / 20% Sonnet / 10% Opus**:

- **Haiku** for classification, triage, simple generation, formatting, and anything where a straightforward answer is enough.
- **Sonnet** as the default for the bulk of real work — coding, analysis, agent steps, content.
- **Opus** reserved for genuinely hard problems where the extra capability is worth the premium.

This kind of model routing can cut total API costs by more than half on typical workloads compared to sending every request to Sonnet or Opus.

> 💡 **Rule of thumb:** Start with Sonnet. Drop to Haiku for anything where Sonnet is overkill. Reach for Opus only when Sonnet isn't getting you quality you need.

---

*More sections to be added as notes come in.*
