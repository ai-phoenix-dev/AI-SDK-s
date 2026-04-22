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
