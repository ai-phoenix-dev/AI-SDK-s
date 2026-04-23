# Claude Features Starterpack

Practical notes on advanced Claude API features — how they work, when to use them, and how to implement them. Fact-checked against current Anthropic documentation.

## Table of Contents

- [Feature Availability Classifications](#feature-availability-classifications)
- [Model Capabilities Overview](#model-capabilities-overview)
- [Extended Thinking](#extended-thinking)
  - [Supported Models](#supported-models)
  - [How Extended Thinking Works](#how-extended-thinking-works)
  - [When to Use Extended Thinking](#when-to-use-extended-thinking)
  - [Basic Implementation](#basic-implementation)
  - [Summarized Thinking (Default on Claude 4)](#summarized-thinking-default-on-claude-4)
  - [Controlling Thinking Display (summarized / omitted)](#controlling-thinking-display-summarized--omitted)
  - [Streaming Thinking](#streaming-thinking)
  - [Extended Thinking with Tool Use](#extended-thinking-with-tool-use)
  - [Interleaved Thinking](#interleaved-thinking)
  - [Preserving Thinking Blocks](#preserving-thinking-blocks)
  - [Toggling Thinking Modes in Conversations](#toggling-thinking-modes-in-conversations)
  - [Thinking Encryption and Signatures](#thinking-encryption-and-signatures)
  - [Redacted Thinking Blocks](#redacted-thinking-blocks)
  - [Extended Thinking with Prompt Caching](#extended-thinking-with-prompt-caching)
  - [Thinking Block Preservation (Opus 4.5+)](#thinking-block-preservation-opus-45)
  - [Context Window and Max Tokens](#context-window-and-max-tokens)
  - [Pricing and Billing](#pricing-and-billing)
  - [Adaptive Thinking (Opus 4.7+, Opus 4.6, Sonnet 4.6)](#adaptive-thinking-opus-47-opus-46-sonnet-46)
  - [Feature Compatibility and Restrictions](#feature-compatibility-and-restrictions)
  - [Differences Across Model Versions](#differences-across-model-versions)
  - [Best Practices](#best-practices)
- [Vision (Images)](#vision-images)
  - [How to Use Vision](#how-to-use-vision)
  - [Image Limits](#image-limits)
  - [Image Sizing and Tokenization](#image-sizing-and-tokenization)
  - [High-Resolution Support on Opus 4.7](#high-resolution-support-on-opus-47)
  - [Sending Images: Three Methods](#sending-images-three-methods)
  - [Image Quality Guidelines](#image-quality-guidelines)
  - [Prompting Techniques for Images](#prompting-techniques-for-images)
  - [Real-World Example: Fire Risk Assessment](#real-world-example-fire-risk-assessment)
  - [Vision Limitations](#vision-limitations)
- [PDF Support](#pdf-support)
  - [PDF Requirements and Limits](#pdf-requirements-and-limits)
  - [How PDF Processing Works](#how-pdf-processing-works)
  - [Sending PDFs: Three Methods](#sending-pdfs-three-methods)
  - [What Claude Can Extract](#what-claude-can-extract)
  - [Cost Estimation](#cost-estimation)
  - [Platform Support and Bedrock Caveat](#platform-support-and-bedrock-caveat)
  - [Optimizing PDF Processing](#optimizing-pdf-processing)
  - [Scaling: Caching and Batching](#scaling-caching-and-batching)
- [Citations](#citations)
  - [Why Citations Matter](#why-citations-matter)
  - [Enabling Citations](#enabling-citations)
  - [How Citations Work Under the Hood](#how-citations-work-under-the-hood)
  - [Document Types](#document-types)
  - [Citation Types and Indices](#citation-types-and-indices)
  - [Response Structure](#response-structure)
  - [Streaming with Citations](#streaming-with-citations)
  - [Citation Token Costs](#citation-token-costs)
  - [Feature Compatibility](#feature-compatibility)
  - [Citations vs Prompt-Based Approaches](#citations-vs-prompt-based-approaches)
- [Prompt Caching](#prompt-caching)
  - [Why Prompt Caching Exists](#why-prompt-caching-exists)
  - [How Prompt Caching Works](#how-prompt-caching-works)
  - [Automatic Caching (Recommended Default)](#automatic-caching-recommended-default)
  - [Explicit Cache Breakpoints](#explicit-cache-breakpoints)
  - [The 20-Block Lookback Window](#the-20-block-lookback-window)
  - [Cache Hierarchy: Tools → System → Messages](#cache-hierarchy-tools--system--messages)
  - [Minimum Cacheable Tokens](#minimum-cacheable-tokens)
  - [Cache Pricing](#cache-pricing)
  - [1-Hour Extended Cache](#1-hour-extended-cache)
  - [Tracking Cache Performance](#tracking-cache-performance)
  - [What Invalidates the Cache](#what-invalidates-the-cache)
  - [What Cannot Be Cached](#what-cannot-be-cached)
  - [Caching with Thinking Blocks](#caching-with-thinking-blocks)
  - [Common Mistakes and Troubleshooting](#common-mistakes-and-troubleshooting)
  - [Best Practices](#best-practices-1)
- [Files API and Code Execution](#files-api-and-code-execution)
  - [Files API: Overview](#files-api-overview)
  - [Uploading Files](#uploading-files)
  - [Referencing Files in Messages](#referencing-files-in-messages)
  - [Managing and Downloading Files](#managing-and-downloading-files)
  - [Files API Limits](#files-api-limits)
  - [Code Execution Tool: Overview](#code-execution-tool-overview)
  - [Tool Versions](#tool-versions)
  - [The Container Environment](#the-container-environment)
  - [Combining Files API with Code Execution](#combining-files-api-with-code-execution)
  - [Retrieving Generated Files](#retrieving-generated-files)
  - [Container Reuse](#container-reuse)
  - [Code Execution Pricing](#code-execution-pricing)
  - [Use Cases Beyond Data Analysis](#use-cases-beyond-data-analysis)

---

## Feature Availability Classifications

Anthropic assigns one of four availability classifications to every API feature. Worth knowing before you build on anything — beta features can change, deprecated features have a migration path, and GA features are covered by standard versioning guarantees.

| Classification | Meaning |
|---|---|
| **Beta** | Preview feature for feedback and iteration. May change significantly or be discontinued. Breaking changes possible with notice. Requires a beta header in requests. |
| **Generally available (GA)** | Stable, fully supported, recommended for production. Covered by standard API versioning guarantees. |
| **Deprecated** | Still functional but no longer recommended. Migration path and removal timeline provided. |
| **Retired** | No longer available. |

> 💡 You can discover which capabilities a given model supports programmatically via the Models API — it returns `max_input_tokens`, `max_tokens`, and a `capabilities` object for every available model.

---

## Model Capabilities Overview

The Claude API is organized into five feature areas. This starterpack focuses primarily on **model capabilities** — the features that steer how Claude reasons and formats responses. For tool-related features, see the Tool Use Starterpack.

| Area | What it covers |
|---|---|
| **Model capabilities** | Reasoning depth, response format, input modalities — e.g. extended thinking, adaptive thinking, effort, structured outputs, citations, streaming, batch processing |
| **Tools** | Server-side tools (web search, web fetch, code execution) and client-side tools (bash, computer use, memory, text editor) |
| **Tool infrastructure** | Discovery and orchestration — Agent Skills, MCP connector, tool search, programmatic tool calling, fine-grained tool streaming |
| **Context management** | Long-running sessions — prompt caching, compaction, context editing, token counting |
| **Files and assets** | Files API for managing documents and data |

Key model capabilities at a glance (all GA on the Claude API unless noted):

| Feature | What it does |
|---|---|
| Extended thinking | Enhanced reasoning for complex tasks with transparency into Claude's thought process |
| Adaptive thinking | Claude dynamically decides when and how much to think. Recommended for Opus 4.7+ |
| Effort | Control token usage vs thoroughness (Opus 4.7, 4.6, 4.5) |
| Context windows | Up to 1M tokens for large documents and long conversations |
| Batch processing | 50% cost savings for asynchronous bulk requests |
| Citations | Ground responses in source documents with exact passage references |
| Structured outputs | Guarantee JSON schema conformance |
| Search results | Natural citations for RAG applications with proper source attribution |
| Prompt caching | Reduce costs/latency with 5-minute or 1-hour cache durations |

---

## Extended Thinking

Extended thinking gives Claude enhanced reasoning capabilities for complex tasks while providing varying levels of transparency into its step-by-step thought process before delivering a final answer. Think of it as Claude's "scratch paper" — the model outputs internal reasoning in `thinking` content blocks, incorporates insights from that reasoning, and then crafts a final response.

> ⚠️ **Modern models use adaptive thinking, not manual thinking.** For Claude Opus 4.7 and later, manual extended thinking (`thinking: {type: "enabled", budget_tokens: N}`) is **no longer supported and returns a 400 error** — you must use [adaptive thinking](#adaptive-thinking-opus-47-opus-46-sonnet-46). For Opus 4.6 and Sonnet 4.6, manual mode is still functional but deprecated.

This feature is eligible for Zero Data Retention (ZDR). With a ZDR arrangement, data sent through extended thinking is not stored after the API response is returned.

### Supported Models

Manual extended thinking (`type: "enabled"` with `budget_tokens`) is supported on all current Claude models **except Claude Opus 4.7 and later**. A few models have mode-specific behavior:

| Model | Thinking support |
|---|---|
| **Claude Opus 4.7** (`claude-opus-4-7`) and later | Manual thinking not supported (returns 400). Use adaptive thinking. |
| **Claude Mythos Preview** | Adaptive thinking is the default. `display` defaults to `"omitted"`. `thinking: {type: "disabled"}` not supported. |
| **Claude Opus 4.6** (`claude-opus-4-6`) | Adaptive recommended; manual mode deprecated but functional. |
| **Claude Sonnet 4.6** (`claude-sonnet-4-6`) | Adaptive recommended; manual mode deprecated but functional. |
| **Claude Opus 4.5, Sonnet 4.5, Haiku 4.5** and earlier 4.x | Manual thinking (`type: "enabled"` with `budget_tokens`) required. |
| **Claude Sonnet 3.7** | Manual thinking only. Returns **full** thinking output (not summarized). |

### How Extended Thinking Works

When extended thinking is enabled, Claude creates `thinking` content blocks in its response where it outputs its internal reasoning, followed by `text` blocks containing the final answer.

```python
# Default response structure with thinking enabled (on Claude 4 models)
{
    "content": [
        {
            "type": "thinking",
            "thinking": "Let me analyze this step by step...",
            "signature": "WaUjzkypQ2mUEVM36O2TxuC06KN8xyfbJwyem2dw3URve..."
        },
        {
            "type": "text",
            "text": "Based on my analysis..."
        }
    ]
}
```

| Benefit | Trade-off |
|---|---|
| Better reasoning on complex tasks | Higher cost (you pay for full thinking tokens) |
| Increased accuracy on difficult problems | Increased latency |
| Transparency into Claude's thought process | More complex response handling |

### When to Use Extended Thinking

The decision should be driven by **prompt evaluations**, not intuition. Run your prompts without thinking first, optimize the prompt itself thoroughly, and only if accuracy still isn't meeting your requirements should you enable extended thinking. Anthropic's guidance: *"Extended thinking adds latency and should only be used when it will meaningfully improve answer quality — typically for problems that require multi-step reasoning. When in doubt, respond directly."*

Good candidate tasks: math, coding, multi-step analysis, logic puzzles, complex planning.

### Basic Implementation

Enable extended thinking by adding a `thinking` object to your API call. The minimum `budget_tokens` value is **1,024**, and `budget_tokens` must be less than `max_tokens` (except when using interleaved thinking with tools — see below).

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=16000,
    thinking={"type": "enabled", "budget_tokens": 10000},
    messages=[
        {
            "role": "user",
            "content": "Are there an infinite number of prime numbers such that n mod 4 == 3?",
        }
    ],
)

# Response contains thinking blocks followed by text blocks
for block in response.content:
    if block.type == "thinking":
        print(f"\nThinking summary: {block.thinking}")
    elif block.type == "text":
        print(f"\nResponse: {block.text}")
```

> 💡 On Claude 4 and later models, `budget_tokens` applies to the **full** thinking tokens generated internally, not to the summarized output you actually see. Claude may not use the entire budget, especially at ranges above 32k.

**Output token limits per model:**

| Model | Max output tokens |
|---|---|
| Claude Opus 4.7, Opus 4.6, Mythos Preview | 128k |
| Claude Sonnet 4.6, Haiku 4.5 | 64k |

On the Message Batches API, the `output-300k-2026-03-24` beta header raises the output limit to 300k for Opus 4.7, Opus 4.6, and Sonnet 4.6.

### Summarized Thinking (Default on Claude 4)

With extended thinking enabled on Claude 4 models, the Messages API returns a **summary** of Claude's full thinking process — not the raw thinking tokens. This provides the full intelligence benefits while preventing misuse.

Key points about summarized thinking:

- You're charged for the **full** thinking tokens generated, not the summary tokens. The billed output token count will **not match** the visible token count in the response.
- The first few lines of thinking output are more verbose on Claude 4 models, providing detailed reasoning that's helpful for prompt engineering. Mythos Preview summarizes from the first token, so it doesn't show this verbose preamble.
- Summarization is performed by a **different model** than the one you target. The thinking model does not see the summarized output.
- Summarization behavior is subject to change as Anthropic iterates on the feature.
- Claude Sonnet 3.7 continues to return **full** thinking output (not summarized) — this is the only current model that does.

### Controlling Thinking Display (summarized / omitted)

The `display` field on the thinking configuration controls how thinking content is returned:

| Value | Behavior | Default on |
|---|---|---|
| `"summarized"` | Returns summarized thinking text in the `thinking` field | Opus 4.6, Sonnet 4.6, earlier Claude 4 |
| `"omitted"` | Returns `thinking` blocks with an **empty** `thinking` field; `signature` still carries encrypted full thinking | Opus 4.7, Mythos Preview |

Setting `display: "omitted"` is useful when your application doesn't surface thinking content to users. The primary benefit is **faster time-to-first-text-token when streaming** — the server skips streaming thinking tokens entirely and delivers only the signature, so the final text response begins streaming sooner.

```python
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=16000,
    thinking={
        "type": "enabled",
        "budget_tokens": 10000,
        "display": "omitted"  # skip thinking content for lower latency
    },
    messages=[{"role": "user", "content": "..."}]
)
```

> ⚠️ **SDK support for `display` is limited.** No SDK currently includes `display` in its type definitions. The Python SDK forwards unrecognized dict keys to the API at runtime, so passing `display` in the thinking dict works transparently. TypeScript requires a type assertion. C#, Go, Java, PHP, and Ruby SDKs require a direct HTTP request until native support lands.

Important considerations for omitted thinking:

- You're **still charged** for the full thinking tokens. Omitting reduces latency, not cost.
- Pass omitted thinking blocks back unchanged in multi-turn conversations — the server decrypts the `signature` to reconstruct the original thinking. Any text you place in the `thinking` field is ignored.
- `display` is invalid with `thinking.type: "disabled"` (nothing to display).
- With `thinking.type: "adaptive"`, if the model skips thinking for a simple request, no thinking block is produced regardless of `display`.

Example response with `display: "omitted"`:

```python
{
    "content": [
        {
            "type": "thinking",
            "thinking": "",
            "signature": "EosnCkYICxIMMb3LzNrMu..."
        },
        {"type": "text", "text": "The answer is 12,231."}
    ]
}
```

### Streaming Thinking

You can stream extended thinking responses via server-sent events (SSE). When streaming is enabled, you receive thinking content via `thinking_delta` events:

```python
with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=16000,
    thinking={"type": "enabled", "budget_tokens": 10000},
    messages=[{"role": "user", "content": "What is the GCD of 1071 and 462?"}],
) as stream:
    for event in stream:
        if event.type == "content_block_delta":
            if event.delta.type == "thinking_delta":
                print(event.delta.thinking, end="", flush=True)
            elif event.delta.type == "text_delta":
                print(event.delta.text, end="", flush=True)
```

The signature is added via a `signature_delta` event just before the `content_block_stop` event for the thinking block. When `display: "omitted"` is set, **no `thinking_delta` events are emitted** — the thinking block opens, a single `signature_delta` arrives, and the block closes. Text streaming begins immediately after.

> 💡 You may notice thinking content arriving in larger chunks alternating with smaller token-by-token delivery. This "chunky" delivery pattern is expected — the streaming system batches thinking content for performance.

### Extended Thinking with Tool Use

Extended thinking works alongside tool use, letting Claude reason through tool selection and results processing. Two important limitations:

1. **Tool choice restriction:** Only `tool_choice: {"type": "auto"}` (default) or `tool_choice: {"type": "none"}` work with thinking. `tool_choice: {"type": "any"}` or `tool_choice: {"type": "tool", "name": "..."}` will error because they force tool use, which is incompatible with thinking.
2. **Preserving thinking blocks:** You must pass `thinking` blocks back unchanged for the last assistant message during tool use flows. See [Preserving Thinking Blocks](#preserving-thinking-blocks).

### Interleaved Thinking

Interleaved thinking enables Claude to think **between** tool calls, making more sophisticated reasoning after receiving tool results. With interleaved thinking, Claude can:

- Reason about tool call results before deciding what to do next
- Chain multiple tool calls with reasoning steps in between
- Make more nuanced decisions based on intermediate results

**Model support:**

| Model | Interleaved thinking support |
|---|---|
| Claude Mythos Preview | Automatic — inter-tool reasoning moves into thinking blocks. No beta header needed. |
| Claude Opus 4.7 | Automatic with adaptive thinking (the only supported mode). |
| Claude Opus 4.6 | Automatic with adaptive thinking. `interleaved-thinking-2025-05-14` header deprecated but safely ignored. |
| Claude Sonnet 4.6 | Automatic with adaptive (recommended). Beta header still works with manual thinking but deprecated. |
| Other Claude 4 models (Opus 4.5, Sonnet 4.5, etc.) | Requires `interleaved-thinking-2025-05-14` beta header. |

With interleaved thinking, `budget_tokens` can **exceed** `max_tokens` — it represents the total budget across all thinking blocks within one assistant turn, effectively bounded by the context window rather than `max_tokens`.

### Preserving Thinking Blocks

When continuing a conversation that involves tool use, you must pass `thinking` blocks back to the API **unmodified**. This is critical for reasoning continuity — when Claude invokes a tool, it's pausing response construction to await external information. When tool results are returned, Claude continues building that same response, so the thinking must be intact.

Rules:

- Always pass back **complete, unmodified** thinking blocks for the last assistant message in tool use flows.
- You **can** omit thinking blocks from prior assistant turns (the API automatically filters them). The API only bills for the input tokens of blocks actually shown to Claude.
- The sequence of consecutive thinking blocks must match the model's original output — you cannot rearrange or modify them.
- If your code filters content blocks by type when round-tripping responses, **include both `thinking` and `redacted_thinking` blocks**. Filtering on `block.type == "thinking"` alone silently drops redacted blocks and breaks the multi-turn protocol.

### Toggling Thinking Modes in Conversations

You **cannot** toggle thinking mid-turn, including during tool use loops. The entire assistant turn must operate in a single thinking mode. From the model's perspective, tool use loops are part of the assistant turn — the turn doesn't complete until Claude finishes its full response (which may include multiple tool calls and results).

Example of a **single assistant turn**:

```
User: "What's the weather in Paris?"
Assistant: [thinking] + [tool_use: get_weather]
User: [tool_result: "20°C, sunny"]
Assistant: [text: "The weather in Paris is 20°C and sunny"]
```

**Graceful degradation:** If you attempt to toggle thinking mid-turn, the API silently disables thinking for that request rather than erroring. To preserve model quality, the API may:

- Strip thinking blocks from the conversation when they would create an invalid turn structure
- Disable thinking when conversation history is incompatible with thinking being enabled

To confirm whether thinking was active, check for the presence of `thinking` blocks in the response.

> 💡 **Best practice:** Plan your thinking strategy at the start of each turn. Toggle thinking between turns, not mid-turn.

Toggling thinking modes also invalidates prompt caching for message history.

### Thinking Encryption and Signatures

Full thinking content is encrypted and returned in the `signature` field on each thinking block. This signature is used to verify that thinking blocks were generated by Claude when passed back to the API. Without this, a developer could tamper with Claude's reasoning to steer the model toward unsafe outputs in subsequent turns.

Key points:

- It's only strictly necessary to send thinking blocks back when using tools with extended thinking. Otherwise, you can omit them (the API strips them automatically).
- When streaming, the signature arrives via a `signature_delta` inside a `content_block_delta` event, just before the `content_block_stop` event.
- `signature` values are significantly longer on Claude 4 models than on older models.
- The `signature` field is opaque — don't interpret or parse it.
- Signatures are compatible across platforms (Claude API, Amazon Bedrock, Vertex AI). A signature generated on one platform works on another.

### Redacted Thinking Blocks

Sometimes the API returns `redacted_thinking` blocks instead of regular `thinking` blocks. This happens when portions of Claude's reasoning get flagged by internal safety systems. The content is encrypted in a `data` field with no readable summary:

```python
{
    "type": "redacted_thinking",
    "data": "EmwKAhgBEgy3va3pzix/LafPs..."  # opaque, encrypted
}
```

Rules for handling redacted thinking:

- Pass `redacted_thinking` blocks back to the API **unchanged** when continuing multi-turn tool use conversations — this preserves context even though you can't read it.
- `redacted_thinking` is a **distinct content block type**, separate from `display: "omitted"`. Omitted thinking returns regular `thinking` blocks with an empty `thinking` field; redacted thinking returns a different block type entirely.
- If your code filters content blocks by type, include both `thinking` and `redacted_thinking` to avoid breaking the multi-turn protocol.

For testing, Anthropic provides a special trigger string you can send to force a redacted thinking block — useful for making sure your application handles them gracefully without crashing.

### Extended Thinking with Prompt Caching

Prompt caching interacts with thinking in several important ways:

- Extended thinking tasks often take longer than 5 minutes. Consider the **1-hour cache duration** to maintain cache hits across long thinking sessions and multi-step workflows.
- Changes to thinking parameters (enabled/disabled or budget allocation) **invalidate message cache breakpoints**. System prompts and tool definitions stay cached despite thinking parameter changes.
- Interleaved thinking amplifies cache invalidation, since thinking blocks can occur between multiple tool calls.
- Thinking blocks from previous turns are removed from context (on models before Opus 4.5), which can affect where cache breakpoints land.
- When continuing conversations with tool use, thinking blocks **are** cached and count as input tokens when read from cache. They don't consume context window space visually, but they still count toward input token usage when cached.
- If thinking becomes disabled and you pass thinking content in the current tool use turn, the content will be stripped and thinking remains disabled for that request.

### Thinking Block Preservation (Opus 4.5+)

Starting with Claude Opus 4.5 (and continuing in Opus 4.6, Opus 4.7, Mythos Preview), **thinking blocks from previous assistant turns are preserved in model context by default**. Earlier models strip thinking blocks from prior turns.

Benefits:

- **Cache optimization** — preserved thinking blocks enable cache hits when passed back with tool results and cached incrementally across the assistant turn, saving tokens in multi-step workflows.
- **No intelligence impact** — preserving thinking blocks has no negative effect on model performance.

Considerations:

- Long conversations consume more context space since thinking blocks are retained.
- Automatic behavior — no code changes or beta headers required.
- To leverage this, continue passing complete, unmodified thinking blocks back as you would for tool use.

For earlier models (Sonnet 4.5, Opus 4.1, etc.), thinking blocks from previous turns continue to be removed from context.

### Context Window and Max Tokens

With Claude 3.7 and 4 models, `max_tokens` (which **includes** your thinking budget when thinking is enabled) is enforced as a **strict limit**. Older models silently adjusted `max_tokens` to fit within context; Claude 3.7+ returns a validation error if prompt tokens + `max_tokens` exceeds the context window size.

When calculating context window usage with thinking enabled:

- Thinking blocks from previous turns are stripped and don't count toward context window (on models before Opus 4.5)
- Current turn thinking counts toward your `max_tokens` limit for that turn

Effective context window formula:

```
context window =
  (current input tokens - previous thinking tokens) +
  (thinking tokens + encrypted thinking tokens + text output tokens)
```

With tool use:

```
context window =
  (current input tokens + previous thinking tokens + tool use tokens) +
  (thinking tokens + encrypted thinking tokens + text output tokens)
```

Use the token counting API to get accurate counts for multi-turn conversations involving thinking.

### Pricing and Billing

You're charged for:

- **Thinking tokens** — output tokens at the model's output rate
- **Thinking blocks passed back** as input tokens in subsequent requests (last assistant turn only)
- **Standard text output tokens**

When extended thinking is enabled, a specialized system prompt is automatically included to support the feature.

| Billing component | Summarized thinking | `display: "omitted"` |
|---|---|---|
| Input tokens | Tokens in your original request (excludes previous-turn thinking) | Same as summarized |
| Output tokens (billed) | Full thinking tokens Claude generated internally | Full thinking tokens (same) |
| Output tokens (visible) | Summarized thinking tokens | Zero (empty `thinking` field) |
| Summary generation tokens | Not charged | N/A |

> ⚠️ **The billed output token count will not match the visible token count in the response.** You're always billed for the full thinking process, regardless of what's visible.

### Adaptive Thinking (Opus 4.7+, Opus 4.6, Sonnet 4.6)

This is the **recommended modern approach** and the **only** supported thinking mode on Opus 4.7+. Instead of manually setting a token budget, adaptive thinking lets Claude decide whether and how much to think based on request complexity.

```python
response = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=16000,
    thinking={"type": "adaptive"},
    messages=[{"role": "user", "content": "Design a caching strategy for..."}]
)
```

The `effort` parameter (`low`, `medium`, `high` default, `max` Opus 4.6 only) provides soft guidance on how much thinking Claude allocates. At high effort, Claude almost always thinks; at lower effort, it may skip thinking for simpler problems.

Key properties of adaptive thinking:

- **Thinking becomes optional** — Claude evaluates complexity and decides whether to think at all
- **Automatically enables interleaved thinking** — Claude can think between tool calls
- **No `budget_tokens` needed** — use `max_tokens` as the hard cap and `effort` as soft guidance
- On Mythos Preview, adaptive is the default — `display` defaults to `"omitted"`, set `display: "summarized"` to see reasoning

| Model | Recommended approach |
|---|---|
| `claude-opus-4-7`, Mythos Preview | Adaptive thinking (required on Opus 4.7) |
| `claude-opus-4-6`, `claude-sonnet-4-6` | Adaptive (recommended); manual deprecated |
| `claude-sonnet-4-5`, `claude-opus-4-5`, `claude-haiku-4-5-20251001` | Manual (`type: "enabled"` with `budget_tokens`) |

### Feature Compatibility and Restrictions

Extended thinking imposes several constraints on other API parameters:

| Parameter / Feature | Behavior with thinking |
|---|---|
| `temperature` | ❌ Not compatible |
| `top_k` | ❌ Not compatible |
| `top_p` | ⚠️ Only values between 0.95 and 1.0 allowed |
| Response pre-filling | ❌ Not compatible |
| Forced tool use (`tool_choice: "any"` or specific tool) | ❌ Not compatible |
| `tool_choice: "auto"` or `"none"` | ✅ Compatible |
| Prompt caching | ✅ Works, but changing thinking params invalidates message cache breakpoints (system prompt and tool caches survive) |
| Streaming | ⚠️ **SDKs require streaming when `max_tokens` > 21,333** to avoid HTTP timeouts. This is client-side SDK validation, not an API restriction. |

> 💡 If you don't need to process streaming events incrementally, use `.stream()` with `.get_final_message()` (Python) or `.finalMessage()` (TypeScript) to get the complete Message object without handling individual events.

### Differences Across Model Versions

| Feature | Claude Sonnet 3.7 | Claude 4 (pre-Opus 4.5) | Opus 4.5 | Sonnet 4.6 | Opus 4.6 (adaptive) | Mythos Preview (adaptive) |
|---|---|---|---|---|---|---|
| Thinking output | Full | Summarized | Summarized | Summarized | Summarized | Omitted by default |
| Interleaved thinking | Not supported | Via beta header | Via beta header | Automatic with adaptive | Automatic | Automatic |
| Thinking block preservation | Not preserved | Not preserved | **Preserved** | **Preserved** | **Preserved** | **Preserved** |

### Best Practices

**Working with thinking budgets:**

- Start at the minimum (1,024 tokens) and increase incrementally to find the optimal range. Higher budgets improve quality with diminishing returns.
- `budget_tokens` is a **target, not a strict limit** — actual usage may vary based on the task.
- For complex tasks, start at 16k+ tokens and adjust from there.
- For budgets above 32k, use **batch processing** to avoid networking issues — long-running requests can hit system timeouts and open connection limits.
- Monitor thinking token usage to optimize cost and performance.

**Performance considerations:**

- Expect longer response times — generating thinking blocks increases overall latency.
- If you don't display thinking content, set `display: "omitted"` to reduce time-to-first-text-token when streaming.
- When streaming, be prepared to handle both thinking and text content blocks as they arrive.

**Usage:**

- Use extended thinking for tasks that benefit from step-by-step reasoning: math, coding, analysis.
- You don't need to manually remove previous thinking blocks — the API automatically ignores them on models that don't preserve them.
- Review Anthropic's extended thinking prompting tips to maximize Claude's reasoning capabilities.

---

## Vision (Images)

Claude's vision capabilities let you include images in your messages and ask Claude to analyze them — describing scenes, comparing multiple images, counting objects, extracting text, reading charts, interpreting documents, and performing other visual analysis tasks. Multiple images in a single request are analyzed jointly, which is useful for comparison or contrast.

### How to Use Vision

You can send images to Claude through three surfaces:

- **claude.ai** — upload or drag-and-drop images directly into the chat
- **Console Workbench** — use the image button at the top-right of each user message block
- **API** — include image content blocks in your `messages` array (covered below)

### Image Limits

There are a few overlapping limits to be aware of:

| Limit | Value |
|---|---|
| Max images per message on claude.ai | 20 |
| Max images per API request (200k-context models) | 100 |
| Max images per API request (other models) | 600 |
| Max image dimensions (≤20 images in request) | 8000 × 8000 px |
| Max image dimensions (>20 images in request) | 2000 × 2000 px |
| Request size limit (standard API endpoints) | 32 MB |
| Supported formats | JPEG, PNG, GIF, WebP |

> ⚠️ **Animated images are not supported** — only the first frame is processed.

> 💡 Even with 600 images allowed per request, the 32 MB request size limit will often be the real bottleneck. For many images, use the [Files API](#sending-images-three-methods) and reference by `file_id` to keep payloads small. And for very large images, downsample before uploading.

### Image Sizing and Tokenization

Each image counts toward your token usage based on its pixel dimensions:

```
tokens ≈ (width × height) / 750
```

Models cap the maximum native image resolution, and images larger than this are resized (preserving aspect ratio) before processing:

| Model | Max image tokens | Max long-edge pixels |
|---|---|---|
| Claude Opus 4.7 | 4,784 | 2,576 px |
| All other models | 1,568 | 1,568 px |

Images are also padded on the bottom and right to a multiple of 28 pixels.

> 💡 If you ask Claude to output coordinates (bounding boxes, points, etc.), they're expressed relative to the **resized/padded** image — you'll need to rescale them client-side based on original dimensions. To simplify this, prefer resizing images yourself before uploading.

Approximate token counts and costs for common image sizes on Claude Sonnet 4.6 (input rate $3/M tokens):

| Image size | ~Tokens | Cost/image | Cost/1k images |
|---|---|---|---|
| 200×200 px (0.04 MP) | ~54 | ~$0.00016 | ~$0.16 |
| 1000×1000 px (1 MP) | ~1,334 | ~$0.004 | ~$4.00 |
| 1092×1092 px (1.19 MP) | ~1,568 | ~$0.0047 | ~$4.70 |
| 1920×1080 px (2.07 MP) | ~1,568 | ~$0.0047 | ~$4.70 |
| 2000×1500 px (3 MP) | ~1,568 | ~$0.0047 | ~$4.70 |

Note that anything above ~1.19 MP on Sonnet 4.6 caps at 1,568 tokens because the image gets downscaled before processing.

### High-Resolution Support on Opus 4.7

Claude Opus 4.7 is the first Claude model with native high-resolution image support — up to **2,576 pixels on the long edge** (versus 1,568 px on prior models), which unlocks up to ~3x more image tokens (4,784 vs 1,568 per image). This is especially valuable for:

- Computer use and screenshot understanding
- Document analysis (small text, tables, forms)
- Detailed chart and diagram interpretation

High-resolution support is **automatic on Opus 4.7** — no beta header or client-side opt-in required. Costs on Opus 4.7 (input rate $5/M tokens):

| Image size | ~Tokens | Cost/image | Cost/1k images |
|---|---|---|---|
| 1000×1000 px | ~1,334 | ~$0.0067 | ~$6.70 |
| 1920×1080 px | ~2,765 | ~$0.014 | ~$14.00 |
| 2000×1500 px | ~4,000 | ~$0.020 | ~$20.00 |

> ⚠️ If you don't need the extra fidelity, **downsample before sending** — high-res processing on Opus 4.7 can triple your per-image cost compared to prior models.

### Sending Images: Three Methods

You can provide images to Claude in three ways. Pick based on how often you'll reuse the image and how large your requests are.

**1. Base64-encoded image** — embed image bytes directly in the request:

```python
import anthropic
import base64

with open("property.jpg", "rb") as f:
    image_data = base64.standard_b64encode(f.read()).decode("utf-8")

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/jpeg",
                        "data": image_data,
                    },
                },
                {"type": "text", "text": "Describe this image."},
            ],
        }
    ],
)
```

**2. URL reference** — let Claude fetch the image from a public URL:

```python
message = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "url",
                        "url": "https://example.com/property.jpg",
                    },
                },
                {"type": "text", "text": "Describe this image."},
            ],
        }
    ],
)
```

**3. Files API** — upload once, reference by `file_id` in many requests:

```python
# Upload the image once
with open("property.jpg", "rb") as f:
    file_upload = client.beta.files.upload(
        file=("property.jpg", f, "image/jpeg")
    )

# Reference it by file_id thereafter
message = client.beta.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    betas=["files-api-2025-04-14"],
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {"type": "file", "file_id": file_upload.id},
                },
                {"type": "text", "text": "Describe this image."},
            ],
        }
    ],
)
```

> 💡 **When to prefer the Files API:** In multi-turn conversations and agentic workflows, each request resends the full conversation history. If images are base64-encoded, the full image bytes are included on **every turn**, ballooning request size and latency. Uploading once via the Files API and referencing by `file_id` keeps payloads small regardless of how many images accumulate.

### Image Quality Guidelines

For best results, pay attention to:

- **Format** — use JPEG, PNG, GIF, or WebP. Animations aren't supported; only frame one is processed.
- **Clarity** — avoid blurry or heavily pixelated images.
- **Legibility** — if text matters, make sure it's large enough to read. Don't crop out key context just to enlarge text.
- **Pre-resize** — since oversized images get resized server-side, you may end up with less legible text than expected. Resize/crop client-side when you need specific framing.

### Prompting Techniques for Images

The same prompt engineering techniques that work for text also work for images — and simple prompts often produce poor results. Asking *"How many marbles are in this image?"* might yield an incorrect count; asking Claude to follow a methodology dramatically improves accuracy.

> 💡 **Placement matters.** Claude works best when images come **before** text in your message. Images after text or interleaved with text still perform well, but lead with the image when your use case allows.

Ways to improve image analysis accuracy:

- **Provide detailed methodology** — give Claude step-by-step analysis procedures
- **Use one-shot or multi-shot examples** — include a reference image with a known answer before your target image
- **Break complex tasks into smaller steps** — rating, classification, and measurement tasks benefit from structured prompts

Example of a methodology-driven prompt for counting:

```
Analyze this image of marbles and determine the exact count using this methodology:

1. Begin by identifying each unique marble one at a time. Assign each a number
   as you identify it.
2. Verify your result by counting with a different method. Start from the
   bottom-left corner and work row by row, from left to right.

What is the exact, verified number of marbles in this image?
```

### Real-World Example: Fire Risk Assessment

A practical application: automating fire risk assessments for home insurance using satellite imagery instead of sending inspectors on-site. The system analyzes aerial images to identify dense tree cover near the residence, difficult access routes for emergency services, and branches overhanging the roof.

Rather than a simple *"provide a fire risk score,"* break the analysis into explicit steps:

```
Analyze the attached satellite image of a property with these specific steps:

1. Residence identification: Locate the primary residence on the property by
   looking for:
   - The largest roofed structure
   - Typical residential features (driveway connection, regular geometry)
   - Distinction from other structures (garages, sheds, pools)

2. Tree overhang analysis: Examine all trees near the primary residence:
   - Identify any trees whose canopy extends directly over any portion of the
     roof
   - Estimate the percentage of roof covered by overhanging branches
     (0-25%, 25-50%, 50-75%, 75%+)
   - Note particularly dense areas of overhang

3. Fire risk assessment: For any overhanging trees, evaluate:
   - Potential wildfire vulnerability (ember catch points, continuous fuel
     paths to structure)
   - Proximity to chimneys, vents, or other roof openings if visible
   - Areas where branches create a "bridge" between wildland vegetation and
     the structure

4. Defensible space identification: Assess the property's overall vegetative
   structure:
   - Identify if trees connect to form a continuous canopy over or near the
     home
   - Note any obvious fuel ladders (vegetation that can carry fire from ground
     to tree to roof)

5. Fire risk rating: Based on your analysis, assign a Fire Risk Rating from
   1-4:
   - Rating 1 (Low Risk): No tree branches overhanging the roof, good
     defensible space around the home
   - Rating 2 (Moderate Risk): Minimal overhang (<25% of roof), some
     separation between tree canopies
   - Rating 3 (High Risk): Significant overhang (25-50% of roof), connected
     tree canopies, multiple vulnerability points
   - Rating 4 (Severe Risk): Extensive overhang (>50% of roof), dense
     vegetation against structure

For each item above (1-5), write one sentence summarizing your findings, with
your final response being the numerical rating.
```

This structured approach turns a subjective question into a deterministic analysis pipeline — much more reliable than a single open-ended prompt.

### Vision Limitations

Claude's vision is strong but not perfect. Known limitations:

| Limitation | What it means |
|---|---|
| **People identification** | Claude refuses to name individuals in images. This is a policy constraint, not a technical one. |
| **Low-quality images** | Claude may hallucinate or err on blurry, rotated, or very small images (under 200 px). |
| **Spatial reasoning** | Claude struggles with precise localization — reading analog clocks, describing exact chess positions, measuring distances in images. |
| **Counting** | Approximate counts are reliable; exact counts of many small objects often are not. Use the methodology prompt pattern above to improve accuracy. |
| **AI-generated image detection** | Claude cannot reliably tell whether an image is AI-generated. Don't use it for deepfake or synthetic media detection. |
| **Inappropriate content** | Images violating the Acceptable Use Policy are refused. |
| **Medical diagnostics** | Claude can discuss medical images in general terms but is **not** designed to interpret complex diagnostic scans (CT, MRI). Outputs are not a substitute for professional medical advice. |

Always review and verify Claude's image interpretations for high-stakes use cases. Human oversight is essential where precision matters.

---

## PDF Support

Claude can process PDF files directly, making it a powerful tool for document analysis. PDF support piggybacks on Claude's vision capabilities — each page is processed as both text **and** an image, which is why Claude can understand charts, diagrams, tables, and visual layouts, not just raw text.

Common use cases:

- Analyzing financial reports and understanding embedded charts and tables
- Extracting key information from legal documents
- Translation assistance for scanned or typeset documents
- Converting document information into structured formats

> 💡 Because PDFs leverage vision, they're subject to the same [vision limitations](#vision-limitations) — spatial reasoning constraints, people identification refusals, and so on.

This feature is eligible for Zero Data Retention (ZDR). With a ZDR arrangement, data sent through PDF support is not stored after the API response is returned.

### PDF Requirements and Limits

| Requirement | Limit |
|---|---|
| Maximum request size | 32 MB (varies by platform) |
| Maximum pages per request (200k-context models) | 100 |
| Maximum pages per request (other models) | 600 |
| Format | Standard PDF — **no passwords or encryption** |

Both limits apply to the **entire request payload**, including any text prompts and other content sent alongside the PDF.

> ⚠️ **Dense PDFs can exceed context before hitting the page limit.** PDFs with many small-font pages, complex tables, or heavy graphics can fill the context window well before you reach 600 pages. Large PDFs may also fail before reaching the page limit even when using the Files API. Strategies: split documents into sections, or downsample embedded images before processing (since each page becomes an image).

### How PDF Processing Works

When you send a PDF to Claude, three things happen server-side:

1. **Content extraction** — each page is converted into an image, and the text from each page is extracted alongside that image.
2. **Joint analysis** — Claude analyzes the text and image representation together. This is why it can answer questions about charts, diagrams, and visual layout — not just typed words.
3. **Response** — Claude responds referencing both textual and visual content as needed.

This dual-representation model is also why PDFs cost what they do (see [Cost Estimation](#cost-estimation) below).

### Sending PDFs: Three Methods

Like images, you can send PDFs to Claude in three ways. Pick based on how often you'll reuse the PDF and how large your requests are.

**1. URL reference** — simplest option when the PDF is publicly hosted:

```python
import anthropic

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {
                        "type": "url",
                        "url": "https://example.com/report.pdf",
                    },
                },
                {"type": "text", "text": "What are the key findings in this document?"},
            ],
        }
    ],
)
```

**2. Base64-encoded** — for local files or when a URL isn't available:

```python
import base64

with open("earth.pdf", "rb") as f:
    pdf_data = base64.standard_b64encode(f.read()).decode("utf-8")

message = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {
                        "type": "base64",
                        "media_type": "application/pdf",
                        "data": pdf_data,
                    },
                },
                {"type": "text", "text": "Summarize the document in one sentence."},
            ],
        }
    ],
)
```

> 💡 Note the differences from image requests: `type` is `"document"` (not `"image"`), and `media_type` is `"application/pdf"`.

**3. Files API** — upload once, reference by `file_id` in many requests:

```python
# Upload the PDF once
with open("document.pdf", "rb") as f:
    file_upload = client.beta.files.upload(
        file=("document.pdf", f, "application/pdf")
    )

# Reference by file_id thereafter
message = client.beta.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    betas=["files-api-2025-04-14"],
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {"type": "file", "file_id": file_upload.id},
                },
                {"type": "text", "text": "What are the key findings in this document?"},
            ],
        }
    ],
)
```

> 💡 **When to prefer the Files API:** For large or frequently-used PDFs. In multi-turn conversations, base64-encoded PDFs are resent in full on every turn, which inflates request size and latency. Files API references stay small regardless of conversation length.

### What Claude Can Extract

Because PDFs are processed as text + image, Claude handles the full range of document content:

- **Text content** throughout the document, including headers, footnotes, and body text
- **Images and charts** embedded in the PDF — Claude can describe, interpret, and reason about them
- **Tables** and their data relationships — row/column structure, cell values, summaries
- **Document structure and formatting** — section hierarchy, layout conventions, visual emphasis
- **Diagrams and figures** — flowcharts, architecture diagrams, scientific illustrations

This makes Claude a one-stop solution for document extraction whether you need summaries, structured data, specific fact retrieval, or visual interpretation.

### Cost Estimation

Each page of a PDF contributes tokens in two ways:

| Source | Approximate tokens per page |
|---|---|
| Text extraction | 1,500–3,000 (depends on content density) |
| Image rendering | Calculated using [image tokenization](#image-sizing-and-tokenization): `(width × height) / 750`, capped per model |

Standard API pricing applies — there are no additional fees for PDF processing itself. Use the token counting API to estimate costs for your specific PDFs before running them in bulk.

> 💡 For a rough mental model: a standard 10-page business report with embedded charts might run somewhere in the 25–50k token range on input. Dense legal or academic PDFs with small fonts and complex layouts will trend higher.

### Platform Support and Bedrock Caveat

PDF support is available across:

- **Direct Claude API** — full feature support, all active models
- **Google Vertex AI** — full feature support
- **Amazon Bedrock** — supported with important caveats (see below)

> ⚠️ **Amazon Bedrock Converse API gotcha:** The Bedrock Converse API has two PDF processing modes. To get Claude's full **visual** PDF understanding (charts, graphs, layouts), you **must enable citations**. Without citations enabled, Converse falls back to basic text extraction only — Claude won't see the images or charts at all. Token usage differs dramatically between the modes: a 3-page PDF uses ~1,000 tokens in text-only mode vs ~7,000 tokens with full visual understanding.

On Bedrock, if you need visual PDF analysis **without** forced citations, use the InvokeModel API instead — it gives you full control over PDF processing without requiring citations.

### Optimizing PDF Processing

Best practices for getting reliable results:

- **Place PDFs before text** in your message. Same principle as images — Claude works best when documents come first.
- **Use standard fonts** and ensure text is clear and legible. OCR on bad-quality scans degrades fast.
- **Rotate pages to proper upright orientation** before sending. Claude's spatial reasoning is limited, and sideways pages produce worse results.
- **Use logical page numbers** (as shown in the PDF viewer) in prompts when referring to specific pages. Avoid "the third page of the attachment" phrasing.
- **Split large PDFs into chunks** when you're bumping against context limits or getting degraded quality on dense documents.
- **Enable prompt caching** for repeated analysis of the same document.

### Scaling: Caching and Batching

For high-volume document processing, combine PDF support with two other features:

**Prompt caching** — cache a PDF once and reuse it across queries at reduced cost:

```python
message = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {
                        "type": "base64",
                        "media_type": "application/pdf",
                        "data": pdf_data,
                    },
                    "cache_control": {"type": "ephemeral"},
                },
                {"type": "text", "text": "Analyze this document."},
            ],
        }
    ],
)
```

**Batch processing** — submit large numbers of PDF analysis jobs asynchronously for 50% cost savings:

```python
message_batch = client.messages.batches.create(
    requests=[
        {
            "custom_id": "doc1",
            "params": {
                "model": "claude-opus-4-7",
                "max_tokens": 1024,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "document",
                                "source": {
                                    "type": "base64",
                                    "media_type": "application/pdf",
                                    "data": pdf_data,
                                },
                            },
                            {"type": "text", "text": "Summarize this document."},
                        ],
                    }
                ],
            },
        }
        # ... additional requests
    ]
)
```

> 💡 Tool use also pairs well with PDF processing — you can extract specific fields from documents and feed them directly into tool calls for downstream workflows.

---

## Citations

When Claude answers questions based on documents you provide, users might reasonably wonder whether it's actually referencing your source material or just pulling from training data. Citations solve this by letting Claude point to specific passages in your documents — each claim gets linked back to the exact text that supports it, creating a transparent trail from response to source.

Citations are supported on all active models **except Haiku 3**. This feature is eligible for Zero Data Retention (ZDR).

### Why Citations Matter

Without citations, users have no way to verify Claude's claims or understand which parts of the answer came from which document. With citations enabled, Claude's responses become grounded — each factual statement can be traced back to a specific sentence, page, or content block in the source material. This is particularly valuable when:

- Users need to verify information for accuracy
- You're working with authoritative documents that users should be able to reference
- Transparency about information sources is critical for the application
- Users might want to explore the broader context around specific facts

Citations transform Claude from a "black box" answer generator into a transparent research assistant that shows its work.

### Enabling Citations

Add two fields to your document block:

```python
{
    "type": "document",
    "source": {
        "type": "base64",
        "media_type": "application/pdf",
        "data": file_bytes,
    },
    "title": "earth.pdf",                    # readable name for the document
    "context": "NASA publication, 2024",     # optional metadata (not cited)
    "citations": {"enabled": True}
}
```

The fields:

- **`title`** — human-readable document name surfaced in citation output
- **`context`** (optional) — metadata string passed to the model but never cited from. Use it for anything that shouldn't appear in citations: dates, source provenance, document IDs, stringified JSON. Useful because `title` has a length limit.
- **`citations: {"enabled": True}`** — turns citations on for this document

> ⚠️ **All-or-none rule:** Citations must be enabled on **all or none** of the documents within a single request. You can't mix cited and uncited documents in the same message.

Full working example:

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {
                        "type": "text",
                        "media_type": "text/plain",
                        "data": "The grass is green. The sky is blue.",
                    },
                    "title": "My Document",
                    "context": "This is a trustworthy document.",
                    "citations": {"enabled": True},
                },
                {"type": "text", "text": "What color is the grass and sky?"},
            ],
        }
    ],
)
```

### How Citations Work Under the Hood

Three things happen behind the scenes when you enable citations:

1. **Documents get chunked** into the minimum granularity Claude can cite. Sentence chunking means Claude can cite a single sentence or chain together multiple consecutive sentences to cite a paragraph (or longer).
2. **Claude generates a response** that interleaves plain text blocks with text blocks that have attached citations. Each citation points to a specific location in the source.
3. **The API parses citation data** and returns it in a structured format, including the exact `cited_text` so you don't have to look it up yourself.

Chunking behavior depends on document type:

- **PDFs** — text is extracted (per [PDF Support](#pdf-support)) and chunked into sentences. Image citations are not yet supported, so scanned PDFs without extractable text can't be cited.
- **Plain text** — chunked into sentences.
- **Custom content** — provided content blocks are used as-is, with no further chunking.

### Document Types

Three document types support citations, each with different chunking and citation formats:

| Type | Best for | Chunking | Citation format |
|---|---|---|---|
| **Plain text** | Simple text, prose, RAG chunks where you want sentence-level citations | Sentence | Character indices (0-indexed) |
| **PDF** | PDF files with extractable text | Sentence | Page numbers (1-indexed) |
| **Custom content** | Lists, transcripts, bulleted content, manual chunking | No additional chunking | Block indices (0-indexed) |

> 💡 **When to use custom content:** If you want control over citation granularity — e.g. citing specific RAG chunks rather than sentences, or citing individual bullet points or transcript entries — wrap your content in a custom content document. The model cites from your provided blocks as-is.

**Plain text document:**

```python
{
    "type": "document",
    "source": {
        "type": "text",
        "media_type": "text/plain",
        "data": article_text,
    },
    "title": "earth_article",
    "citations": {"enabled": True}
}
```

**Custom content document:**

```python
{
    "type": "document",
    "source": {
        "type": "content",
        "content": [
            {"type": "text", "text": "First chunk"},
            {"type": "text", "text": "Second chunk"},
        ],
    },
    "title": "Document Title",
    "context": "Context about the document that will not be cited from",
    "citations": {"enabled": True}
}
```

> 💡 `.csv`, `.xlsx`, `.docx`, `.md`, and `.txt` files are **not** supported as document blocks directly. Convert them to plain text and include the extracted content as a plain text document (or a custom content document if you want manual chunking).

### Citation Types and Indices

Each citation includes a `type` field that determines which location fields are present:

| Citation type | Where it comes from | Location fields |
|---|---|---|
| `char_location` | Plain text documents | `start_char_index`, `end_char_index` (0-indexed, exclusive end) |
| `page_location` | PDF documents | `start_page_number`, `end_page_number` (1-indexed, exclusive end) |
| `content_block_location` | Custom content documents | `start_block_index`, `end_block_index` (0-indexed, exclusive end) |

All citation types also include:

- `cited_text` — the exact text from the source that supports the claim
- `document_index` — 0-indexed position of the source document across **all** document blocks in the request (spanning all messages)
- `document_title` — the `title` you assigned when creating the document

Only content in a document's `source` field can be cited. `title` and `context` are passed to the model but never used as cited content.

### Response Structure

With citations enabled, the response becomes a sequence of text blocks — some plain, some with attached citations. Each cited block represents a claim, and the `citations` array on that block lists the supporting passages:

```python
{
    "content": [
        {"type": "text", "text": "According to the document, "},
        {
            "type": "text",
            "text": "the grass is green",
            "citations": [
                {
                    "type": "char_location",
                    "cited_text": "The grass is green.",
                    "document_index": 0,
                    "document_title": "Example Document",
                    "start_char_index": 0,
                    "end_char_index": 20,
                }
            ],
        },
        {"type": "text", "text": " and "},
        {
            "type": "text",
            "text": "the sky is blue",
            "citations": [
                {
                    "type": "char_location",
                    "cited_text": "The sky is blue.",
                    "document_index": 0,
                    "document_title": "Example Document",
                    "start_char_index": 20,
                    "end_char_index": 36,
                }
            ],
        },
        {"type": "text", "text": ". Information from page 5 states that "},
        {
            "type": "text",
            "text": "water is essential",
            "citations": [
                {
                    "type": "page_location",
                    "cited_text": "Water is essential for life.",
                    "document_index": 1,
                    "document_title": "PDF Document",
                    "start_page_number": 5,
                    "end_page_number": 6,
                }
            ],
        }
    ]
}
```

This structure is what makes interactive citation UIs possible — you can render each cited block with a hoverable marker, let users click through to the source text, or display the original passage inline.

### Streaming with Citations

When streaming a cited response, citations arrive via a new delta type: `citations_delta`. Each `citations_delta` contains a single citation to append to the `citations` list on the current text content block. Handle these alongside normal `text_delta` events when building streaming citation UIs.

### Citation Token Costs

Citations have a unique cost profile:

- **Input tokens increase slightly** — enabling citations adds system prompt content and chunking overhead.
- **`cited_text` doesn't count toward output tokens** — the model outputs citations in a standardized internal format that gets parsed into the final structure. The `cited_text` field is provided for convenience.
- **`cited_text` doesn't count toward input tokens on subsequent turns** either, when the cited response is passed back in conversation history.

This is a meaningful cost advantage over prompt-based approaches that ask Claude to quote source text directly — those quotes count as full output tokens.

### Feature Compatibility

| Feature | Compatible with citations? |
|---|---|
| [Prompt caching](#scaling-caching-and-batching) | ✅ Apply `cache_control` to document blocks — citations generated in responses aren't cached, but the underlying documents are |
| Token counting | ✅ Fully compatible |
| Batch processing | ✅ Fully compatible |
| **Structured Outputs** | ❌ **Incompatible** — returns 400 error |
| Extended thinking | ✅ Compatible |

> ⚠️ **Citations and Structured Outputs don't mix.** If you enable citations on any document and also pass `output_config.format` (or the deprecated `output_format`), the API returns a 400 error. Citations require interleaving citation blocks with text output, which breaks the strict JSON schema constraints of structured outputs.

Caching a cited document works by applying `cache_control` to the document block:

```python
{
    "type": "document",
    "source": {
        "type": "text",
        "media_type": "text/plain",
        "data": long_document,
    },
    "citations": {"enabled": True},
    "cache_control": {"type": "ephemeral"}  # cache the document content
}
```

The document content is cached while still allowing citation generation in responses. Subsequent requests against the same document benefit from the cache hit.

### Citations vs Prompt-Based Approaches

Before the citations feature existed, the workaround was to prompt Claude to quote source text inline ("include direct quotes from the document in your answer"). The built-in citations feature has three clear advantages over that approach:

- **Cost savings** — `cited_text` doesn't count toward output tokens, whereas prompt-based quotes count as full output.
- **Reliability** — citations are parsed into structured response formats and `cited_text` is extracted by the API, so citations are guaranteed to contain valid pointers to the provided documents. Prompt-based quotes can hallucinate or drift from the source.
- **Quality** — in Anthropic's evaluations, the citations feature was significantly more likely to cite the most relevant quotes from documents compared to prompt-based approaches.

If you're building RAG, knowledge retrieval, or any workflow where users need to verify Claude's answers against source material, the built-in citations feature is almost always the right choice over prompt engineering.

---

## Prompt Caching

Prompt caching speeds up Claude's responses and reduces cost by reusing computational work from previous requests. Instead of reprocessing the same content on every call, Claude can store the preprocessing work and reuse it when the same prefix appears in a later request. This is one of the highest-leverage optimizations available on the API — a system prompt that used to cost you full input tokens on every turn can drop to 10% of that price on cache hits.

This feature is supported on **all active Claude models** and is eligible for Zero Data Retention.

### Why Prompt Caching Exists

When you send a message to Claude, the model doesn't immediately generate a response. It tokenizes the prompt, builds embeddings, and runs context analysis — a significant amount of preprocessing — before generating even the first output token. Without caching, all that work is discarded after the response completes.

That becomes wasteful fast. Picture a chatbot with a 5,000-token system prompt full of instructions. On every user turn, you resend those 5,000 tokens and Claude re-processes them from scratch. The system prompt never changed — you just paid full price to have it re-read.

Prompt caching solves this by letting Claude remember the **computed state** of parts of your prompt. The content you send is identical either way; caching just avoids redoing work Claude already did.

> 💡 **Mental model:** Prompt caching is an efficiency layer, not a memory system. It doesn't change what Claude knows — assistant messages in your conversation history do that. Caching changes what Claude has to **re-process** vs what it can **reuse**. Both are needed: think of assistant messages as handing Claude a book, and caching as saying "you've already read chapters 1–5, pick up at chapter 6."

### How Prompt Caching Works

There are two ways to enable caching:

| Approach | How to use | Best for |
|---|---|---|
| **Automatic caching** (recommended default) | Single `cache_control` field at the top level of the request | Multi-turn conversations where the cache point should move forward automatically |
| **Explicit cache breakpoints** | `cache_control` placed directly on individual content blocks | Fine-grained control when different sections change at different frequencies |

Both use the same underlying infrastructure. On a cache miss, the full prompt is processed and the cached prefix is written. On a cache hit, the cached prefix is reused and only the new content is processed.

The default cache TTL is **5 minutes**. The cache is refreshed at no additional cost each time it's hit. Anthropic also offers a 1-hour cache at 2x the write price.

> ⚠️ **Important correction:** The default cache lifetime is **5 minutes, not 1 hour**. The 1-hour TTL is an opt-in extended cache at additional cost. If you've been told caches live for an hour by default, that's outdated.

### Automatic Caching (Recommended Default)

The simplest way to enable caching is a single top-level `cache_control`. The system automatically applies the cache breakpoint to the last cacheable block and moves it forward as the conversation grows.

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    cache_control={"type": "ephemeral"},
    system="You are a helpful assistant that remembers our conversation.",
    messages=[
        {"role": "user", "content": "My name is Alex. I work on machine learning."},
        {
            "role": "assistant",
            "content": "Nice to meet you, Alex! How can I help with your ML work today?",
        },
        {"role": "user", "content": "What did I say I work on?"},
    ],
)

print(response.usage.model_dump_json())
```

How the cache point moves forward in a multi-turn conversation:

| Request | Content | Cache behavior |
|---|---|---|
| 1 | System + User(1) + Asst(1) + **User(2)** ◀ cache | Everything written to cache |
| 2 | System + User(1) + Asst(1) + User(2) + Asst(2) + **User(3)** ◀ cache | System–User(2) read from cache; Asst(2) + User(3) written |
| 3 | System + … + User(3) + Asst(3) + **User(4)** ◀ cache | Through User(3) read; Asst(3) + User(4) written |

You don't need to update `cache_control` markers as the conversation grows — the breakpoint automatically tracks the last cacheable block in each request.

To use a 1-hour TTL instead of the 5-minute default:

```python
cache_control={"type": "ephemeral", "ttl": "1h"}
```

> 💡 Automatic caching is available on the Claude API and Azure AI Foundry (preview). Amazon Bedrock and Google Vertex AI support is coming later — until then, use explicit breakpoints on those platforms.

### Explicit Cache Breakpoints

Place `cache_control` directly on individual content blocks for fine-grained control. This is useful when you need to cache different sections that change at different frequencies — tools rarely change, system prompts change occasionally, conversation history grows on every turn.

Caching a system prompt:

```python
params["system"] = [
    {
        "type": "text",
        "text": system_prompt_text,
        "cache_control": {"type": "ephemeral"}
    }
]
```

Caching tool definitions — apply `cache_control` to the **last** tool in the list. The cache covers everything up to and including that point:

```python
if tools:
    tools_clone = tools.copy()
    last_tool = tools_clone[-1].copy()
    last_tool["cache_control"] = {"type": "ephemeral"}
    tools_clone[-1] = last_tool
    params["tools"] = tools_clone
```

Caching conversation history — apply `cache_control` to the assistant turn that marks the end of the stable prefix:

```python
messages = [
    {"role": "user", "content": "Tell me about Tokyo."},
    {"role": "assistant", "content": "Tokyo is Japan's capital..."},
    {"role": "user", "content": "What's the food like?"},
    {
        "role": "assistant",
        "content": "Tokyo is a food paradise...",
        "cache_control": {"type": "ephemeral"}  # ← cache up to here
    },
    {"role": "user", "content": "Recommend a restaurant."}   # new turn, not cached
]
```

Next request, you move the cache marker to the new assistant turn and the prior exchange stays cached.

You can have **up to 4 cache breakpoints** in a single request — enough to cache tools, system prompt, and two separate points in conversation history independently.

> 💡 **Breakpoints themselves don't cost anything.** You pay only for cache writes (1.25x base input for 5m, 2x for 1h) and reads (0.1x base input). Adding more breakpoints just gives you control over what sections can be cached independently.

### The 20-Block Lookback Window

This is the single most important mechanic to understand about explicit breakpoints, and one of the biggest gotchas.

**How reads and writes actually work:**

1. **Writes happen only at your breakpoint.** Marking a block with `cache_control` writes exactly one cache entry — a hash of the prefix ending at that block. The system never writes entries for earlier positions.
2. **Reads look backward for entries prior requests wrote.** On each request, the system computes the prefix hash at your breakpoint and checks for a cached entry. If none exists, it walks backward one block at a time, checking whether the prefix hash at each earlier position matches something in the cache.
3. **The lookback window is 20 blocks.** If no matching entry is found within 20 positions, the search stops (or resumes at the next explicit breakpoint, if any).

**Why this matters:** In a growing conversation, each new turn pushes older content further back. If your breakpoint sits more than 20 blocks past the last cache write, the lookback window misses it — and you pay for a fresh cache write even though stable content is sitting there.

**The fix for long conversations:** Add a second breakpoint closer to the expected gap position, so a write accumulates there before you need it.

### Cache Hierarchy: Tools → System → Messages

Claude processes request components in a strict order:

```
tools → system → messages
```

Cache breakpoints follow this hierarchy. Content before the breakpoint is cached; content after is processed normally.

Changes at one level invalidate that level **and all subsequent levels**:

| What changes | Tools cache | System cache | Messages cache |
|---|---|---|---|
| Tool definitions (names, descriptions, parameters) | ✘ | ✘ | ✘ |
| Web search or citations toggle | ✓ | ✘ | ✘ |
| Speed setting (`fast` vs standard) | ✓ | ✘ | ✘ |
| `tool_choice` parameter | ✓ | ✓ | ✘ |
| Adding/removing images | ✓ | ✓ | ✘ |
| Thinking parameters (enable/disable, budget) | ✓ | ✓ | ✘ |

This is why tools and system prompts are typically the highest-value cache targets — they change least often and sit earliest in the hierarchy, so they're least likely to get invalidated.

### Minimum Cacheable Tokens

The cache has a **minimum threshold** that varies by model. Prompts below the threshold are silently not cached — no error, but `cache_creation_input_tokens` and `cache_read_input_tokens` both return 0.

| Model | Minimum cacheable tokens |
|---|---|
| Claude Opus 4.7, 4.6, 4.5, Mythos Preview | 4,096 |
| Claude Haiku 4.5 | 4,096 |
| Claude Sonnet 4.6 | 2,048 |
| Claude Sonnet 4.5, 4, Opus 4.1, 4, Sonnet 3.7 | 1,024 |
| Claude Haiku 3.5 | 2,048 |

> 💡 If your prompt falls just short of the minimum, it's often worth expanding the cached content (adding more examples, more context) to cross the threshold. Cache reads cost 10% of normal input tokens, so reaching the minimum pays off quickly on any repeatedly-reused prompt.

### Cache Pricing

Cache writes cost **more** than normal input tokens; reads cost **much less**. The multipliers are the same across models — what varies is the base rate.

| Operation | Multiplier on base input rate |
|---|---|
| Base input (uncached) | 1.0x |
| 5-minute cache write | 1.25x |
| 1-hour cache write | 2.0x |
| Cache read (hit or refresh) | 0.1x |

Per-million-token rates for common models:

| Model | Base input | 5m write | 1h write | Cache hit | Output |
|---|---|---|---|---|---|
| Claude Opus 4.7 | $5 | $6.25 | $10 | $0.50 | $25 |
| Claude Opus 4.6 | $5 | $6.25 | $10 | $0.50 | $25 |
| Claude Sonnet 4.6 | $3 | $3.75 | $6 | $0.30 | $15 |
| Claude Haiku 4.5 | $1 | $1.25 | $2 | $0.10 | $5 |

> 💡 **Break-even math:** A 5-minute cache write costs 1.25x, but a cache read costs 0.1x. So the first request pays a 25% premium to cache; every subsequent hit is 90% off. You break even after the **second** request and save dramatically beyond that.

### 1-Hour Extended Cache

If 5 minutes is too short for your traffic pattern, opt into the 1-hour cache by adding `ttl`:

```python
"cache_control": {
    "type": "ephemeral",
    "ttl": "1h"
}
```

**When to use which:**

| Use case | Recommended TTL |
|---|---|
| Frequently used system prompts (hit more often than every 5 min) | **5 minutes** — refreshes free on each hit |
| Agentic side-tasks that run longer than 5 min | **1 hour** |
| Long chat conversations where users may not respond within 5 min | **1 hour** |
| Rate-limit-sensitive workloads | **1 hour** (cache hits don't count against rate limits) |

You can mix 5-minute and 1-hour breakpoints in the same request, but with one constraint: **1-hour entries must appear before 5-minute entries** in the prompt. Latency is the same either way — the difference is just how long the cached state persists.

### Tracking Cache Performance

Monitor cache behavior via three fields in the response `usage` object:

| Field | Meaning |
|---|---|
| `cache_creation_input_tokens` | Tokens written to the cache on this request |
| `cache_read_input_tokens` | Tokens read from the cache on this request |
| `input_tokens` | Tokens that weren't read from or used to create a cache — i.e. content **after** the last cache breakpoint |

> ⚠️ **Gotcha:** `input_tokens` is only the tokens **after the last breakpoint**, not your total input. The total is `cache_read + cache_creation + input_tokens`.

Example output patterns:

- **First request (cache miss):** `cache_creation_input_tokens=1772`, `cache_read_input_tokens=0`
- **Follow-up request (cache hit):** `cache_creation_input_tokens=0`, `cache_read_input_tokens=1772`
- **Partial hit (system changed, tools stable):** `cache_read_input_tokens=1500` (tools), `cache_creation_input_tokens=800` (new system)

If both are 0, the prompt wasn't cached — usually because it was below the model's minimum token threshold.

### What Invalidates the Cache

The cache is exact-match sensitive — **even a single character change** invalidates it. Common invalidators beyond the obvious content changes:

- `tool_choice` parameter changes
- Adding or removing images anywhere in the prompt
- Toggling web search or citations (modifies the implicit system prompt)
- Switching between `speed: "fast"` and standard speed
- Changing thinking parameters (enable/disable, budget)
- Non-tool-result user content with extended thinking enabled (strips all prior thinking blocks)

For languages that randomize JSON key order (Swift, Go), make sure your `tool_use` content block keys have stable ordering — random key order breaks cache matching even when the content is semantically identical.

### What Cannot Be Cached

Most blocks can be cached — tools, system messages, text, images, documents, tool use, and tool results. The exceptions:

- **Thinking blocks** can't be marked directly with `cache_control`, though they **do** get cached as part of the prefix when they appear in previous assistant turns (and count as input tokens when read from cache). See [Extended Thinking with Prompt Caching](#extended-thinking-with-prompt-caching).
- **Sub-content blocks** like citations — cache the top-level document block instead.
- **Empty text blocks** can't be cached.

### Caching with Thinking Blocks

When extended thinking is combined with prompt caching:

- Thinking blocks **can** be cached as part of the request prefix during tool use flows, even without explicit `cache_control`.
- When cached, thinking blocks count as input tokens on cache hit.
- Cache remains valid when only tool results are added as user messages between turns.
- Cache gets invalidated when **non-tool-result** user content is added — this strips all prior thinking blocks from context (the new user content designates a new assistant loop).
- Changing thinking parameters (enable/disable, budget) invalidates message cache breakpoints. System and tool caches survive.

### Common Mistakes and Troubleshooting

**Cache failures are silent.** The request succeeds, but both `cache_creation_input_tokens` and `cache_read_input_tokens` return 0. The most common causes:

| Symptom | Likely cause |
|---|---|
| Always 0 on both fields | Below minimum token threshold for the model |
| Creation tokens every request, never reads | Breakpoint is on content that changes each request (e.g. a block containing a timestamp) |
| Hits for a while, then misses | Conversation grew more than 20 blocks past the last write — add a second breakpoint |
| Cache works locally, fails in production | JSON key order randomization (Swift/Go) breaking the hash |

**The breakpoint-on-changing-content trap:** If you put `cache_control` on a block whose content varies between requests (a user message, a timestamped wrapper, per-request context), the prefix hash changes every time. The lookback **doesn't find stable content behind the breakpoint and cache it** — it only finds entries that prior requests wrote at their own breakpoints. Writes happen only at breakpoints.

The fix: place `cache_control` on the last block whose content is **identical** across requests. For a prompt with a static prefix and varying suffix, that's the end of the prefix, not the varying block itself.

### Best Practices

- **Start with automatic caching.** It handles breakpoint placement correctly for the most common case (multi-turn conversations). Reach for explicit breakpoints only when you need different cache lifetimes or frequencies for different sections.
- **Cache tools and system prompts first** — they're the highest-value targets because they rarely change and sit earliest in the hierarchy.
- **Place static content at the start of your prompt.** Tools → system → examples → dynamic content → user message. Caching works on prefixes.
- **Place the breakpoint on the last stable block**, not on the varying suffix. In a growing conversation, that's typically the last assistant turn; in a RAG setup, that's the end of the retrieved context before the user's question.
- **Verify cache hits via `usage` fields** after deploying. Don't assume caching is working — check the numbers.
- **If your prompt is close to the minimum threshold**, pad it with useful examples or context rather than accepting an uncached prompt.

> 💡 **Good caching candidates:** 6K-token coding assistant system prompts, 1.7K-token tool schemas, full document contexts for multi-question Q&A, large few-shot example sets. Bad candidates: single short messages, prompts where only the user query changes and nothing else is reused, prompts where the "cached" content actually varies (timestamps, per-request IDs).

---

## Files API and Code Execution

The Files API and the Code Execution tool are two features that pair naturally together. The Files API handles upload, storage, and retrieval of files; Code Execution runs Python and Bash in a sandboxed container. Used together, they turn Claude into a coding assistant that can actually run code against your data — upload a CSV, ask for analysis, and get back plots and reports.

> 💡 Because the code execution container has **no network access**, the Files API is the primary way to get data in and out of the execution environment. If you want Claude to analyze a file, you need to upload it first.

### Files API: Overview

The Files API lets you upload files once and reference them by `file_id` across multiple requests, instead of re-encoding them as base64 every time. This is particularly valuable when:

- The same file gets referenced across many requests (multi-turn Q&A on a document)
- Files are large enough that base64 encoding bloats request payloads
- You're working with the code execution tool, which can only see files via `container_upload` references

| Property | Status |
|---|---|
| Availability | **Beta** — requires `anthropic-beta: files-api-2025-04-14` header |
| ZDR eligibility | ❌ **Not** ZDR eligible |
| Platform support | Claude API and Azure AI Foundry. Not supported on Amazon Bedrock or Google Vertex AI |
| Rate limits | ~100 file-related API calls per minute during beta |

### Uploading Files

Upload a file once, get back a `file_id`:

```python
import anthropic

client = anthropic.Anthropic()

uploaded = client.beta.files.upload(
    file=("document.pdf", open("/path/to/document.pdf", "rb"), "application/pdf"),
)

print(uploaded.id)  # e.g., "file_011CNha8iCJcU1wXNR6q4V8w"
```

The response includes metadata:

```python
{
    "id": "file_011CNha8iCJcU1wXNR6q4V8w",
    "type": "file",
    "filename": "document.pdf",
    "mime_type": "application/pdf",
    "size_bytes": 1024000,
    "created_at": "2025-01-01T00:00:00Z",
    "downloadable": False
}
```

### Referencing Files in Messages

Once uploaded, reference the file by `file_id` using the appropriate content block type for the file:

| File type | Content block type | Used for |
|---|---|---|
| PDF, plain text | `document` | Text analysis, document processing |
| JPEG, PNG, GIF, WebP | `image` | Image analysis, visual tasks |
| CSV, Excel, JSON, etc. | `container_upload` | Code execution on datasets |

**Document reference (PDF or text):**

```python
response = client.beta.messages.create(
    model="claude-opus-4-7",
    max_tokens=1024,
    betas=["files-api-2025-04-14"],
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Please summarize this document."},
                {
                    "type": "document",
                    "source": {
                        "type": "file",
                        "file_id": uploaded.id,
                    },
                },
            ],
        }
    ],
)
```

**Image reference:**

```python
{
    "type": "image",
    "source": {
        "type": "file",
        "file_id": "file_011CPMxVD3fHLUhvTqtsQA5w"
    }
}
```

> 💡 For `.csv`, `.xlsx`, `.docx`, `.md`, and `.txt` files that aren't supported as `document` blocks, either (a) convert to plain text and include the content inline, or (b) upload via the Files API and use them with the code execution tool via `container_upload`.

### Managing and Downloading Files

```python
# List all uploaded files
files = client.beta.files.list()

# Get metadata for a specific file
metadata = client.beta.files.retrieve_metadata(file_id)

# Delete a file
client.beta.files.delete(file_id)

# Download a file (only works for files CLAUDE created)
content = client.beta.files.download(file_id)
content.write_to_file("downloaded_file.png")
```

> ⚠️ **Download restriction:** You can only download files that were **created by Claude** via skills or the code execution tool. Files you uploaded yourself cannot be downloaded back — they're write-only from your side.

### Files API Limits

| Limit | Value |
|---|---|
| Maximum file size | 500 MB per file |
| Total storage per organization | 500 GB |
| File lifecycle | Files persist until explicitly deleted |
| Workspace scoping | Files are scoped to the API key's workspace; other keys in the same workspace can access them |

**File API operations are free.** You pay only for file content used in Messages requests (priced as input tokens). Upload, download, list, metadata, and delete are all no-cost operations.

Common errors:

| Error | Cause |
|---|---|
| `File not found (404)` | `file_id` doesn't exist or you don't have access |
| `Invalid file type (400)` | File type doesn't match the content block (e.g., image in a document block) |
| `File too large (413)` | File exceeds 500 MB limit |
| `Storage limit exceeded (403)` | Organization has hit 500 GB total |

### Code Execution Tool: Overview

The Code Execution tool is a **server-side tool** — you don't need to implement anything. Include the tool definition in your request, and Claude can optionally run Python and Bash in an isolated Docker container, iterate on results, and return analysis alongside the output.

Key characteristics:

- Runs in a **sandboxed Docker container** with strict isolation
- **No network access** — can't make external API calls
- Can execute code **multiple times** during a single response, iteratively building up analysis
- Results are automatically captured and interpreted by Claude
- **Free when combined with web search or web fetch**; billed by execution time otherwise

Minimal setup — just add the tool definition:

```python
response = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=4096,
    messages=[
        {
            "role": "user",
            "content": "Calculate the mean and standard deviation of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]",
        }
    ],
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
)
```

### Tool Versions

There are three code execution tool versions in play — make sure you use the one that matches your model.

| Version | Capabilities | Available on |
|---|---|---|
| `code_execution_20250522` (legacy) | Python only | All supported models |
| `code_execution_20250825` (current) | Python + Bash + file operations | All supported models |
| `code_execution_20260120` (latest) | Adds REPL state persistence + programmatic tool calling | Opus 4.5+, Sonnet 4.5+ only |

> ⚠️ **The course notes reference `code_execution_20250522`, which is the legacy Python-only version.** Use `code_execution_20250825` for Bash and file operations — there's no price difference, and the upgrade is a drop-in replacement for existing Python workflows.

When you use `code_execution_20250825`, Claude automatically gains access to two sub-tools:

- `bash_code_execution` — run shell commands
- `text_editor_code_execution` — view, create, and edit files

### The Container Environment

Specs of the sandboxed container:

| Resource | Value |
|---|---|
| Python version | 3.11.12 |
| Operating system | Linux (x86_64) |
| Memory | 5 GiB RAM |
| Disk space | 5 GiB workspace storage |
| CPU | 1 CPU |
| Internet access | ❌ **Completely disabled** |
| External connections | None permitted |
| Expiration | Containers expire 30 days after creation |
| Workspace scoping | Scoped to the workspace of the API key |

**Pre-installed Python libraries** — no network, no pip install, so this is what you have to work with:

- **Data science**: pandas, numpy, scipy, scikit-learn, statsmodels
- **Visualization**: matplotlib, seaborn
- **File processing**: pyarrow, openpyxl, xlsxwriter, xlrd, pillow, python-pptx, python-docx, pypdf, pdfplumber, pdf2image, reportlab
- **Math**: sympy, mpmath
- **Utilities**: tqdm, python-dateutil, pytz, joblib, sqlite, ripgrep, fd, unzip/unrar/7zip

### Combining Files API with Code Execution

The canonical workflow for data analysis:

1. Upload your data file (CSV, Excel, JSON, image) using the Files API
2. Include a `container_upload` content block in your message with the `file_id`
3. Add the code execution tool to the request
4. Claude writes and executes code against your file, iterating as needed
5. Download any generated outputs (plots, reports) via the Files API

Example — churn analysis on a CSV:

```python
# 1. Upload the CSV
file_object = client.beta.files.upload(
    file=("streaming.csv", open("streaming.csv", "rb"), "text/csv"),
)

# 2. Request analysis with code execution enabled
response = client.beta.messages.create(
    model="claude-opus-4-7",
    max_tokens=4096,
    betas=["files-api-2025-04-14"],
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": """Run a detailed analysis to determine major drivers of churn.
Your final output should include at least one detailed plot summarizing your findings.""",
                },
                {"type": "container_upload", "file_id": file_object.id},
            ],
        }
    ],
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
)
```

### Retrieving Generated Files

When Claude creates files during code execution (plots, reports, CSVs), they're saved into the container and registered with the Files API so you can download them. Extract the file IDs from the response and call `files.download()`:

```python
def extract_file_ids(response):
    file_ids = []
    for item in response.content:
        if item.type == "bash_code_execution_tool_result":
            content_item = item.content
            if content_item.type == "bash_code_execution_result":
                for file in content_item.content:
                    file_ids.append(file.file_id)
    return file_ids

# Download everything Claude produced
for file_id in extract_file_ids(response):
    metadata = client.beta.files.retrieve_metadata(file_id)
    content = client.beta.files.download(file_id)
    content.write_to_file(metadata.filename)
    print(f"Downloaded: {metadata.filename}")
```

The response contains multiple block types from a code execution run:

- **Text blocks** — Claude's explanations, narrative, and analysis
- **`server_tool_use` blocks** — the actual code Claude decided to run
- **`bash_code_execution_tool_result` / `text_editor_code_execution_tool_result`** — stdout, stderr, return codes, and references to any created files

### Container Reuse

Containers persist for 30 days after creation, and you can reuse a container across multiple API requests by passing its `container_id`. This lets you maintain state — files Claude created in one request remain available in the next.

```python
# First request creates a file
response1 = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=4096,
    messages=[{"role": "user", "content": "Save a random number to '/tmp/number.txt'"}],
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
)

container_id = response1.container.id

# Second request reuses the container and reads the file back
response2 = client.messages.create(
    container=container_id,
    model="claude-opus-4-7",
    max_tokens=4096,
    messages=[{"role": "user", "content": "Read '/tmp/number.txt' and square it"}],
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
)
```

> 💡 This is useful for long-running analysis sessions where you're iterating on the same dataset across multiple turns, or for agentic workflows where intermediate state matters.

### Code Execution Pricing

Two pricing modes apply:

**Free mode** — when `web_search_20260209` or `web_fetch_20260209` is also included in the request, code execution tool calls are **free** beyond the standard input/output token costs. This is designed to support agent patterns that combine search with computation.

**Billed mode** — when used alone, code execution is billed by **container execution time**, tracked separately from tokens:

| Billing component | Amount |
|---|---|
| Minimum execution time | 5 minutes |
| Free tier per organization | 1,550 hours per month |
| Overage rate | $0.05 per hour, per container |

> ⚠️ If files are included in the request, execution time is billed **even if the tool isn't invoked** — because files have to be preloaded onto the container regardless.

Usage is tracked in the response:

```python
"usage": {
    "input_tokens": 105,
    "output_tokens": 239,
    "server_tool_use": {
        "code_execution_requests": 1
    }
}
```

### Use Cases Beyond Data Analysis

Data analysis on CSVs is the obvious fit, but the Files API + Code Execution combination supports a much broader set of workflows:

- **Image processing and manipulation** — resize, crop, filter, compose
- **Document parsing and transformation** — extract tables from PDFs, convert formats, restructure data
- **Mathematical computations and modeling** — symbolic math with sympy, numerical solvers with scipy
- **Report generation** — custom-formatted PDFs and documents via reportlab, python-docx, or python-pptx
- **Chart and visualization creation** — matplotlib and seaborn for publication-quality plots
- **File format conversion** — Excel to CSV, PDF to images, CSV to Parquet

The pattern is consistent: upload inputs → delegate computation to Claude with code execution → download the outputs. Claude becomes a coding assistant that can actually execute and iterate, not just write code you have to run yourself.

> 💡 **When to reach for Agent Skills instead:** If you have a reusable capability — a consistent workflow for a specific file type or task — consider packaging it as an [Agent Skill](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) rather than prompting from scratch each time. Skills are instructions + scripts + resources that extend Claude's functionality and can be invoked via the code execution tool. See the Claude Code Skills Starterpack for details.

---
