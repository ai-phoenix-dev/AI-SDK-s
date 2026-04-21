# Claude Tool Use Starterpack

*A practical reference for building with tool use (function calling) on the Claude API. Built from course notes and fact-checked against Anthropic's official documentation.*

---

## Table of Contents

- [What is Tool Use?](#what-is-tool-use)
- [Client Tools vs. Server Tools](#client-tools-vs-server-tools)
- [Defining a Tool](#defining-a-tool)
- [A Single-Turn Example](#a-single-turn-example)
- [The Agentic Loop](#the-agentic-loop)
- [Detecting Tool Requests](#detecting-tool-requests)
- [Handling Multiple Tool Calls](#handling-multiple-tool-calls)
- [Tool Result Blocks](#tool-result-blocks)
- [Error Handling](#error-handling)
- [Scalable Tool Routing](#scalable-tool-routing)
- [A Complete Runnable Example](#a-complete-runnable-example)
- [Common Gotchas](#common-gotchas)
- [The Tool Runner: When to Stop Writing the Loop Yourself](#the-tool-runner-when-to-stop-writing-the-loop-yourself)
- [Official Documentation](#official-documentation)

---

## What is Tool Use?

**Tool use** (also called function calling) is how you let Claude call functions in your code. You define what operations are available and what shape their inputs take; Claude decides when and how to call them based on the conversation.

The model never executes anything on its own. It emits a structured request — "I'd like to call `get_weather` with `{location: 'Cape Town'}`" — and your code runs the operation and passes the result back. Claude then continues the conversation using that result.

This turns Claude from a text generator into something closer to a typed function interface: you expose capabilities, Claude chooses when to use them. Common use cases:

- **Actions with side effects** — send an email, write a file, update a database record.
- **Fetching fresh data** — weather, stock prices, calendar events, anything past the training cutoff.
- **Structured output** — force Claude's response into a schema by defining a tool it must call.
- **Domain-specific operations** — search your product catalog, run a pricing calculation, look up a customer.

> 💡 Tool use is the foundation of agents. Every Claude-based agent — Cowork, Claude Code, the computer use demo — is built on the same loop described in this document.

---

## Client Tools vs. Server Tools

Tools differ primarily by **where the code executes**.

| Type | Where it runs | What you do | Examples |
|---|---|---|---|
| **Client tools** | Your application | Receive `tool_use` blocks, execute locally, send back `tool_result` | User-defined tools; Anthropic-schema tools like `bash`, `text_editor`, `computer`, `memory` |
| **Server tools** | Anthropic's infrastructure | Receive results directly — no execution on your end | `web_search`, `web_fetch`, `code_execution`, `tool_search` |

**Client tools** require you to drive a loop: Claude asks, you execute, you report back, Claude continues. That's what the rest of this document focuses on.

**Server tools** run inside a single API request. A call with `web_search` enabled might perform several searches internally before returning — you see the final answer, not the intermediate steps. If the server-side loop hits its iteration cap, you'll get `stop_reason: "pause_turn"` and can resend the conversation to let it continue.

> **Anthropic-schema client tools** (`bash`, `text_editor`, `computer`, `memory`) are a middle ground: Anthropic publishes the schema, but *you* execute them. They're worth using over a custom equivalent because Claude has been trained on thousands of trajectories using these exact signatures — tool calls are more reliable and error recovery is cleaner.

---

## Defining a Tool

A tool definition has three required fields: `name`, `description`, and `input_schema`. The schema is standard JSON Schema.

```python
get_weather_schema = {
    "name": "get_weather",
    "description": "Get the current weather for a given location. Returns temperature, conditions, and humidity.",
    "input_schema": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "City and country, e.g. 'Cape Town, South Africa'",
            },
            "unit": {
                "type": "string",
                "enum": ["celsius", "fahrenheit"],
                "description": "Temperature unit. Defaults to celsius.",
            },
        },
        "required": ["location"],
    },
}
```

A few things to get right:

- **The `description` is the most important field.** Claude chooses whether to call your tool based on it. Be specific about what it does, what it returns, and when to use it. Vague descriptions lead to missed calls or wrong-tool calls.
- **Parameter descriptions matter too.** Claude uses them to decide *how* to fill in the arguments. "City and state" is weaker than "City and country, e.g. 'Cape Town, South Africa'".
- **Mark required parameters.** Anything not in `required` is optional — Claude may omit it.
- **Use `enum` for fixed choices.** It's more reliable than saying "must be one of celsius, fahrenheit" in prose.

> ⚠️ **Namespacing matters as tool libraries grow.** If you have tools spanning multiple services, prefix them: `github_list_prs`, `slack_send_message`, `stripe_create_invoice`. This keeps tool selection unambiguous and becomes essential when using tool search on large tool sets.

---

## A Single-Turn Example

Before building the loop, it helps to see the basic shape: send a message, get a `tool_use` block back, execute, send the result.

```python
from anthropic import Anthropic

client = Anthropic()
MODEL = "claude-haiku-4-5-20251001"

# 1. Send the initial request with tools available
response = client.messages.create(
    model=MODEL,
    max_tokens=1024,
    tools=[get_weather_schema],
    messages=[
        {"role": "user", "content": "What's the weather in Cape Town?"}
    ],
)

print(response.stop_reason)  # "tool_use"

# 2. Find the tool_use block in Claude's response
for block in response.content:
    if block.type == "tool_use":
        print(f"Tool: {block.name}")
        print(f"Input: {block.input}")
        print(f"ID: {block.id}")
```

Claude's response comes back with `stop_reason: "tool_use"` and a `content` list that may contain text blocks, tool_use blocks, or both. A single response can request multiple tools at once.

To continue the conversation, you execute the tool and send a new `user` message containing a `tool_result` block that references the tool_use `id`:

```python
# 3. Execute the tool (in real code, call your actual API)
weather_data = {"temperature": 22, "unit": "celsius", "condition": "Sunny"}

# 4. Send the result back to Claude
follow_up = client.messages.create(
    model=MODEL,
    max_tokens=1024,
    tools=[get_weather_schema],
    messages=[
        {"role": "user", "content": "What's the weather in Cape Town?"},
        {"role": "assistant", "content": response.content},
        {
            "role": "user",
            "content": [
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(weather_data),
                }
            ],
        },
    ],
)

print(follow_up.content[0].text)
# "It's currently 22°C and sunny in Cape Town."
```

This is the whole pattern in miniature. The loop section below generalises it.

---

## The Agentic Loop

Real tasks usually need more than one tool call. Claude might check your calendar, then look up an address, then draft an email — three tool calls across multiple turns before producing a final answer. The **agentic loop** is the pattern that keeps the conversation going until Claude is done.

The canonical shape is a `while` loop keyed on `stop_reason`:

1. Send a request with your tools and the user message.
2. If `stop_reason == "tool_use"`, execute the requested tools and append the results as a new user message. Go back to step 1.
3. If `stop_reason` is anything else (`end_turn`, `max_tokens`, `stop_sequence`, `refusal`), Claude is finished. Exit the loop.

```python
def run_conversation(messages):
    while True:
        response = chat(messages, tools=[get_current_datetime_schema])
        add_assistant_message(messages, response)
        print(text_from_message(response))

        if response.stop_reason != "tool_use":
            break

        tool_results = run_tools(response)
        add_user_message(messages, tool_results)

    return messages
```

That's the whole skeleton. The rest of this document fills in the helpers (`chat`, `run_tools`, `add_user_message`, `add_assistant_message`) and the edge cases.

> 💡 In practice, always pair this with a **max iteration count**. A bug in a tool or a confused model can keep requesting tools indefinitely. `while iterations < 25 and stop_reason == "tool_use":` is a reasonable guard.

---

## Detecting Tool Requests

The key to knowing whether Claude wants to use a tool lies in the `stop_reason` field of the response. When Claude decides it needs to call a tool, this field is set to `"tool_use"`. That gives you a clean way to check whether to continue the loop:

```python
if response.stop_reason != "tool_use":
    break  # Claude is done — no more tools needed
```

The loop exits on any other stop reason:

| `stop_reason` | Meaning |
|---|---|
| `"end_turn"` | Claude produced a final answer and is done. |
| `"max_tokens"` | The response was cut off by your `max_tokens` cap. The answer is incomplete. |
| `"stop_sequence"` | Claude hit a custom stop sequence you defined. |
| `"refusal"` | Claude declined to respond for safety reasons. |
| `"tool_use"` | Claude wants to call a tool. **Continue the loop.** |
| `"pause_turn"` | A server-side tool (e.g. web_search) hit its iteration cap. Resend to continue. |

---

## Handling Multiple Tool Calls

Claude can request multiple tools in a single response. The message `content` is a list of blocks, and you need to process each `tool_use` block separately — they can appear alongside `text` blocks, too.

The `run_tools` function filters for tool use blocks and processes each one, collecting the results:

```python
def run_tools(message):
    tool_requests = [
        block for block in message.content if block.type == "tool_use"
    ]
    tool_result_blocks = []

    for tool_request in tool_requests:
        try:
            tool_output = run_tool(tool_request.name, tool_request.input)
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": json.dumps(tool_output),
                "is_error": False,
            }
        except Exception as e:
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": f"Error: {e}",
                "is_error": True,
            }

        tool_result_blocks.append(tool_result_block)

    return tool_result_blocks
```

The resulting list of `tool_result` blocks becomes the `content` of the next `user` message in the conversation.

> ⚠️ **Tool result blocks must immediately follow their corresponding tool_use blocks in the message history.** If Claude requested three tools, the next user message must contain all three `tool_result` blocks — you can't split them across multiple messages or interleave other content.

---

## Tool Result Blocks

Every `tool_use` block must be answered with a matching `tool_result` block. The connection is made through the `tool_use_id` field:

```python
tool_result_block = {
    "type": "tool_result",
    "tool_use_id": tool_request.id,
    "content": json.dumps(tool_output),
    "is_error": False,
}
```

**Field reference:**

| Field | Required? | Notes |
|---|---|---|
| `type` | Yes | Always `"tool_result"`. |
| `tool_use_id` | Yes | Must match the `id` from the corresponding `tool_use` block. |
| `content` | Yes | The tool's output. Can be a plain string, or a list of content blocks (e.g. text and image blocks). |
| `is_error` | No | Defaults to `false`. Set to `true` when the tool failed — Claude will interpret it as an error and may retry or adjust its approach. |

> 💡 `content` doesn't have to be JSON. `json.dumps(...)` is a common convention because it's unambiguous for structured output, but a plain string like `"Temperature: 22°C, Sunny"` works fine. Claude reads whatever you send. For tools that return images (screenshots, charts), use a list of content blocks with an `image` block inside.

---

## Error Handling

Robust tool execution requires handling failures. When a tool fails, you still need to provide a `tool_result` — leaving the tool_use unanswered will break the conversation. The pattern is to catch exceptions and return them as an error result:

```python
try:
    tool_output = run_tool(tool_request.name, tool_request.input)
    tool_result_block = {
        "type": "tool_result",
        "tool_use_id": tool_request.id,
        "content": json.dumps(tool_output),
        "is_error": False,
    }
except Exception as e:
    tool_result_block = {
        "type": "tool_result",
        "tool_use_id": tool_request.id,
        "content": f"Error: {e}",
        "is_error": True,
    }
```

Setting `is_error: True` tells Claude the tool failed. In practice, Claude will often:

- Retry with different arguments if the error suggests invalid input.
- Apologise to the user and explain what went wrong if the error is terminal.
- Try a different tool that achieves the same goal.

Return an error message that's **useful to Claude** — "Error: timezone 'Atlantis/Lost_City' is not recognised. Valid timezones follow IANA format (e.g. 'Africa/Johannesburg')" is far more actionable than "Error: invalid input".

---

## Scalable Tool Routing

With one tool, an `if` statement is fine. With ten tools, you want a routing function that maps tool names to implementations:

```python
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    elif tool_name == "add_duration_to_datetime":
        return add_duration_to_datetime(**tool_input)
    elif tool_name == "set_reminder":
        return set_reminder(**tool_input)
    else:
        raise ValueError(f"Unknown tool: {tool_name}")
```

A cleaner pattern once you have more than a handful of tools is a dispatch table:

```python
TOOL_REGISTRY = {
    "get_current_datetime": get_current_datetime,
    "add_duration_to_datetime": add_duration_to_datetime,
    "set_reminder": set_reminder,
}

def run_tool(tool_name, tool_input):
    if tool_name not in TOOL_REGISTRY:
        raise ValueError(f"Unknown tool: {tool_name}")
    return TOOL_REGISTRY[tool_name](**tool_input)
```

This keeps the core conversation loop untouched as you add tools — you only update the registry and the `tools` parameter passed to `client.messages.create()`.

---

## A Complete Runnable Example

Putting it all together — a minimal agent that can tell the time. Three helpers (`add_user_message`, `add_assistant_message`, `chat`, `text_from_message`) wrap the API, `run_tools` handles execution, and `run_conversation` drives the loop.

```python
import json
from datetime import datetime
from anthropic import Anthropic
from anthropic.types import Message

client = Anthropic()
MODEL = "claude-haiku-4-5-20251001"

# --- Message helpers ---

def add_user_message(messages, message):
    messages.append({
        "role": "user",
        "content": message.content if isinstance(message, Message) else message,
    })

def add_assistant_message(messages, message):
    messages.append({
        "role": "assistant",
        "content": message.content if isinstance(message, Message) else message,
    })

def chat(messages, tools=None):
    params = {"model": MODEL, "max_tokens": 1024, "messages": messages}
    if tools:
        params["tools"] = tools
    return client.messages.create(**params)

def text_from_message(message):
    return "\n".join(
        block.text for block in message.content if block.type == "text"
    )

# --- Tool definition ---

def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    return datetime.now().strftime(date_format)

get_current_datetime_schema = {
    "name": "get_current_datetime",
    "description": "Returns the current date and time formatted according to the specified format string. Uses Python's strftime format codes.",
    "input_schema": {
        "type": "object",
        "properties": {
            "date_format": {
                "type": "string",
                "description": "strftime format string, e.g. '%Y-%m-%d' for date only, '%H:%M' for time only. Default: '%Y-%m-%d %H:%M:%S'.",
            }
        },
        "required": [],
    },
}

# --- Tool execution ---

def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    raise ValueError(f"Unknown tool: {tool_name}")

def run_tools(message):
    tool_requests = [b for b in message.content if b.type == "tool_use"]
    tool_result_blocks = []

    for tool_request in tool_requests:
        try:
            tool_output = run_tool(tool_request.name, tool_request.input)
            tool_result_blocks.append({
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": json.dumps(tool_output),
                "is_error": False,
            })
        except Exception as e:
            tool_result_blocks.append({
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": f"Error: {e}",
                "is_error": True,
            })

    return tool_result_blocks

# --- The loop ---

def run_conversation(messages):
    while True:
        response = chat(messages, tools=[get_current_datetime_schema])
        add_assistant_message(messages, response)
        print(text_from_message(response))

        if response.stop_reason != "tool_use":
            break

        tool_results = run_tools(response)
        add_user_message(messages, tool_results)

    return messages

# --- Run it ---

messages = []
add_user_message(
    messages,
    "What is the current time in HH:MM format? Also, what is the current time in SS format?",
)
run_conversation(messages)
```

A typical trace for the prompt above: Claude asks for `get_current_datetime` with `date_format="%H:%M"`, gets `"11:16"` back, asks again with `date_format="%S"`, gets `"30"` back, then produces a final text answer combining both. Two tool calls, three assistant turns, one final answer — all driven by the same loop.

---

## Common Gotchas

A few things that trip people up on the first real integration:

- **Unanswered tool_use blocks break the conversation.** Every `tool_use` in an assistant message must be matched by a `tool_result` in the very next user message. Forgetting one (or splitting them across two messages) will return an API error.
- **Tool results go in a `user` message, not assistant.** The conceptual model is "the tool is part of your side of the conversation" — you're reporting back to Claude.
- **Don't forget to pass `tools` on every call in the loop.** The API is stateless. If you only pass `tools` on the first request, subsequent calls won't know the tools exist and Claude may stop mid-task.
- **The loop can run longer than you expect.** A five-step task is five round trips. Set a `max_tokens` cap per turn, a max iteration count on the loop, and log each step so you can see what's happening.
- **Empty responses with `end_turn` after tool results.** Occasionally Claude returns an empty response (2–3 tokens) with `stop_reason: "end_turn"` right after a `tool_result`. This usually means Claude thinks the task is complete. If you want more, prompt explicitly — appending tool results alone won't always nudge it to continue.
- **`input` is already a dict, not JSON.** `tool_request.input` comes back as a Python dict — no need to `json.loads()` it. (Contrast with the output you send back, which is commonly JSON-encoded.)

---

## The Tool Runner: When to Stop Writing the Loop Yourself

The Anthropic SDK now ships a **tool runner** that handles the loop for you: tool execution, result formatting, conversation management, retries. You register your tools as Python functions, and the SDK drives the loop until Claude produces a final answer.

The manual approach in this document is the **learning** path — it's how you understand what's actually happening. Once you're comfortable with the mechanics, the tool runner is what production code usually looks like: less boilerplate, fewer chances to forget a `tool_result`, built-in error handling for common cases.

When to use the manual loop:

- You're learning and want to see every step.
- You need custom control over what happens between turns (logging, rate limiting, human approval gates).
- You're building on top of the loop — e.g. a multi-agent orchestrator where one agent's conversation feeds another.

When to reach for the tool runner:

- You're shipping a production integration.
- You have many tools and don't want to maintain routing code.
- You want standard behaviour for common error cases (timeouts, malformed arguments, retries).

---

## Official Documentation

- **Tool use overview** — https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview
- **How tool use works** — https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works
- **Implement tool use** — https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use
- **Handling stop reasons** — https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons
- **Anthropic-schema tools** (bash, text_editor, computer, memory) — https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview
- **Advanced tool use** (tool search, programmatic tool calling) — https://www.anthropic.com/engineering/advanced-tool-use
