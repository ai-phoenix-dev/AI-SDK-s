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
