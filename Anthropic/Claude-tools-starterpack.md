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
- [Adding More Tools](#adding-more-tools)
- [Multi-Block Assistant Messages](#multi-block-assistant-messages)
- [A Complete Runnable Example: A Reminder Agent](#a-complete-runnable-example-a-reminder-agent)
- [Text Editor Tool](#text-editor-tool)
- [Web Search Tool](#web-search-tool)
- [RAG and Agentic Search](#rag-and-agentic-search)
  - [The Large Document Problem](#the-large-document-problem)
  - [Option 1: Just Put Everything in the Prompt](#option-1-just-put-everything-in-the-prompt)
  - [Option 2: Retrieval-Augmented Generation (RAG)](#option-2-retrieval-augmented-generation-rag)
  - [How Traditional RAG Actually Works](#how-traditional-rag-actually-works)
  - [Chunking Strategies](#chunking-strategies)
  - [Semantic Search and Embeddings](#semantic-search-and-embeddings)
  - [The RAG Pipeline End-to-End](#the-rag-pipeline-end-to-end)
  - [Lexical Search and Hybrid Retrieval](#lexical-search-and-hybrid-retrieval)
  - [Building a Hybrid Retriever](#building-a-hybrid-retriever)
  - [Contextual Retrieval: Anthropic's Improvement on Standard RAG](#contextual-retrieval-anthropics-improvement-on-standard-rag)
  - [Reranking: The Final Layer](#reranking-the-final-layer)
  - [When to Use What](#when-to-use-what)
  - [Agentic Search (Coming Up)](#agentic-search-coming-up)
- [Common Gotchas](#common-gotchas)
- [The Tool Runner: When to Stop Writing the Loop Yourself](#the-tool-runner-when-to-stop-writing-the-loop-yourself)
- [Fine-Grained Tool Streaming](#fine-grained-tool-streaming)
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

## Adding More Tools

Once the core scaffolding is in place, adding new tools is a four-step pattern — no restructuring required. Each new tool just plugs into the existing loop.

1. **Write the function.** The actual Python that does the thing.
2. **Define the schema.** Tell Claude what the tool is called, what it does, and what arguments it takes.
3. **Add the schema to the tools list** you pass to `client.messages.create()`.
4. **Add a case to the router** so `run_tool` knows how to dispatch to the new function.

That's it. The conversation loop, the result-block machinery, the error handling — all untouched.

### A worked example: a reminder agent

Suppose you want Claude to handle requests like *"Set a reminder for my doctor's appointment — it's 177 days after Jan 1st, 2050."* That needs three capabilities:

- `get_current_datetime` — so Claude knows what "today" is when relative dates come up.
- `add_duration_to_datetime` — date arithmetic is notoriously flaky when Claude does it by hand, so offload it to Python.
- `set_reminder` — the actual action: store the reminder in your system.

> 💡 **Why offload date math?** Claude is perfectly capable of calendar reasoning for simple cases, but adding 177 days to a date, handling leap years, or converting timezones is the kind of thing where a deterministic function is simply more reliable. A good rule of thumb: if there's a "right answer" that Python can compute exactly, give Claude a tool for it rather than asking the model to work it out.

**Step 1 and 2 — implementations and schemas:**

```python
from datetime import datetime, timedelta

def add_duration_to_datetime(datetime_str, duration=0, unit="days", input_format="%Y-%m-%d"):
    date = datetime.strptime(datetime_str, input_format)
    if unit == "days":
        new_date = date + timedelta(days=duration)
    elif unit == "weeks":
        new_date = date + timedelta(weeks=duration)
    # ... (seconds, minutes, hours, months, years)
    return new_date.strftime("%A, %B %d, %Y %I:%M:%S %p")

def set_reminder(content, timestamp):
    # In production, this would write to a database or notification service
    print(f"Setting reminder for {timestamp}: {content}")

add_duration_to_datetime_schema = {
    "name": "add_duration_to_datetime",
    "description": "Adds a specified duration to a datetime string and returns the resulting datetime. Handles seconds, minutes, hours, days, weeks, months, and years, with special handling for month lengths and leap years. Returns a formatted string like 'Thursday, April 03, 2025 10:30:00 AM'.",
    "input_schema": {
        "type": "object",
        "properties": {
            "datetime_str": {
                "type": "string",
                "description": "The input datetime string, formatted according to input_format.",
            },
            "duration": {
                "type": "number",
                "description": "Amount of time to add. Can be negative for past dates. Defaults to 0.",
            },
            "unit": {
                "type": "string",
                "description": "One of: 'seconds', 'minutes', 'hours', 'days', 'weeks', 'months', 'years'. Defaults to 'days'.",
            },
            "input_format": {
                "type": "string",
                "description": "strftime format for parsing datetime_str. Defaults to '%Y-%m-%d'.",
            },
        },
        "required": ["datetime_str"],
    },
}

set_reminder_schema = {
    "name": "set_reminder",
    "description": "Creates a timed reminder that will notify the user at the specified timestamp with the given content. Use this when the user asks to be reminded about something at a future point in time.",
    "input_schema": {
        "type": "object",
        "properties": {
            "content": {
                "type": "string",
                "description": "The message text shown in the reminder, e.g. 'Doctor's appointment' or 'Take medication'.",
            },
            "timestamp": {
                "type": "string",
                "description": "When to trigger the reminder, as an ISO 8601 timestamp (YYYY-MM-DDTHH:MM:SS).",
            },
        },
        "required": ["content", "timestamp"],
    },
}
```

**Step 3 — add the schemas to the tools list:**

```python
response = chat(messages, tools=[
    get_current_datetime_schema,
    add_duration_to_datetime_schema,
    set_reminder_schema,
])
```

**Step 4 — add cases to the router:**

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

That's the entire change. The loop in `run_conversation` stays exactly the same — it doesn't care how many tools exist.

---

## Multi-Block Assistant Messages

Something worth pausing on: a single assistant message can contain **both text and tool_use blocks together**. Claude often narrates what it's about to do before calling a tool, and the narration and the call arrive in the same turn.

Here's what that looks like for the reminder example. When the user says *"Set a reminder for my doctor's appointment. It's 177 days after Jan 1st, 2050,"* Claude's first response looks like this:

```python
{
    "role": "assistant",
    "content": [
        TextBlock(text="I'll set a reminder for your doctor's appointment that's 177 days after January 1st, 2050. Let me calculate that date first."),
        ToolUseBlock(
            id="toolu_01XfWce6...",
            name="add_duration_to_datetime",
            input={"datetime_str": "2050-01-01", "duration": 177, "unit": "days"},
        ),
    ],
}
```

One assistant message, two blocks — a text block explaining the plan, and a tool_use block making the actual call. This is why the `text_from_message` helper iterates through `message.content` and filters for `type == "text"`: you want to print the narration while separately handling the tool calls.

> ⚠️ **Don't assume `content[0]` is always text.** With tool use enabled, the first block might be a `tool_use` block, a `text` block, or nothing at all (Claude can respond with only tool calls and no accompanying text). Always iterate and filter by `block.type`.

---

## A Complete Runnable Example: A Reminder Agent

Putting it all together — an agent that can handle a request like *"Set a reminder for my doctor's appointment. It's 177 days after Jan 1st, 2050"* end to end. Three tools, one loop, multiple turns.

```python
import json
from datetime import datetime, timedelta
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

# --- Tool implementations ---

def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    return datetime.now().strftime(date_format)

def add_duration_to_datetime(datetime_str, duration=0, unit="days", input_format="%Y-%m-%d"):
    date = datetime.strptime(datetime_str, input_format)
    if unit == "seconds":
        new_date = date + timedelta(seconds=duration)
    elif unit == "minutes":
        new_date = date + timedelta(minutes=duration)
    elif unit == "hours":
        new_date = date + timedelta(hours=duration)
    elif unit == "days":
        new_date = date + timedelta(days=duration)
    elif unit == "weeks":
        new_date = date + timedelta(weeks=duration)
    elif unit == "years":
        new_date = date.replace(year=date.year + duration)
    else:
        raise ValueError(f"Unsupported time unit: {unit}")
    return new_date.strftime("%A, %B %d, %Y %I:%M:%S %p")

def set_reminder(content, timestamp):
    # In production, write to a database or notification service
    print(f"---\nSetting reminder for {timestamp}:\n{content}\n---")

# --- Tool schemas ---

get_current_datetime_schema = {
    "name": "get_current_datetime",
    "description": "Returns the current date and time formatted according to the specified format string. Uses Python's strftime format codes.",
    "input_schema": {
        "type": "object",
        "properties": {
            "date_format": {
                "type": "string",
                "description": "strftime format, e.g. '%Y-%m-%d' for date only. Default: '%Y-%m-%d %H:%M:%S'.",
            }
        },
        "required": [],
    },
}

add_duration_to_datetime_schema = {
    "name": "add_duration_to_datetime",
    "description": "Adds a specified duration to a datetime string. Handles seconds, minutes, hours, days, weeks, months, years, with leap-year handling. Returns a formatted string like 'Thursday, April 03, 2025 10:30:00 AM'.",
    "input_schema": {
        "type": "object",
        "properties": {
            "datetime_str": {"type": "string", "description": "Input datetime string, formatted per input_format."},
            "duration": {"type": "number", "description": "Amount to add. Negative for past dates. Defaults to 0."},
            "unit": {"type": "string", "description": "One of: 'seconds', 'minutes', 'hours', 'days', 'weeks', 'months', 'years'. Defaults to 'days'."},
            "input_format": {"type": "string", "description": "strftime format for parsing datetime_str. Defaults to '%Y-%m-%d'."},
        },
        "required": ["datetime_str"],
    },
}

set_reminder_schema = {
    "name": "set_reminder",
    "description": "Creates a timed reminder that will notify the user at the specified timestamp. Use when the user asks to be reminded about something at a future point in time.",
    "input_schema": {
        "type": "object",
        "properties": {
            "content": {"type": "string", "description": "The reminder text, e.g. 'Doctor's appointment'."},
            "timestamp": {"type": "string", "description": "ISO 8601 timestamp (YYYY-MM-DDTHH:MM:SS)."},
        },
        "required": ["content", "timestamp"],
    },
}

# --- Tool execution ---

def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    elif tool_name == "add_duration_to_datetime":
        return add_duration_to_datetime(**tool_input)
    elif tool_name == "set_reminder":
        return set_reminder(**tool_input)
    else:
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
        response = chat(messages, tools=[
            get_current_datetime_schema,
            add_duration_to_datetime_schema,
            set_reminder_schema,
        ])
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
    "Set a reminder for my doctors appointment. Its 177 days after Jan 1st, 2050.",
)
run_conversation(messages)
```

### What actually happens when you run this

The output looks something like this:

```
I'll set a reminder for your doctor's appointment that's 177 days after January 1st, 2050. Let me calculate that date first.
Now I'll set the reminder for your doctor's appointment on June 27, 2050:
---
Setting reminder for 2050-06-27T00:00:00:
Doctor's appointment
---
Your reminder has been set successfully! You will be reminded of your doctor's appointment on Monday, June 27, 2050.
```

Under the hood, the message history walks through **six turns**:

1. **User** — *"Set a reminder for my doctor's appointment. It's 177 days after Jan 1st, 2050."*
2. **Assistant** — text block (*"I'll set a reminder... Let me calculate that date first."*) + tool_use block calling `add_duration_to_datetime("2050-01-01", 177, "days")`.
3. **User** — tool_result: `"Monday, June 27, 2050 12:00:00 AM"`.
4. **Assistant** — text block (*"Now I'll set the reminder..."*) + tool_use block calling `set_reminder("Doctor's appointment", "2050-06-27T00:00:00")`.
5. **User** — tool_result: `null` (the function doesn't return anything, but the result block still has to be there).
6. **Assistant** — final text-only response confirming the reminder is set. `stop_reason` is `"end_turn"`, and the loop exits.

> 💡 **A tool with no return value still needs a tool_result.** `set_reminder` returns `None` in Python, which becomes `"null"` in the tool_result content. Claude doesn't care what the value is — it only cares that *every* tool_use block is answered. Omitting the result would break the conversation.

Notice what Claude didn't do: it didn't try to calculate the date itself, and it didn't hallucinate a "reminder set" confirmation. It orchestrated the two tools in the right order, used the output of the first as input to the second, and only claimed success after the actual `set_reminder` call completed.

---

## Text Editor Tool

The **text editor tool** is an Anthropic-schema *client* tool that lets Claude read and edit files. It's what powers file editing in Claude Code, Cowork, and the Claude Desktop apps — but you can also use it directly via the API when building your own coding assistant, documentation bot, or anything that needs structured file edits.

Like all Anthropic-schema tools, it's a **client tool**: Claude generates the tool_use request, *you* execute the file operation, you return a tool_result. The difference from a user-defined tool is that the schema is **baked into the model** — Claude has been trained on thousands of successful trajectories using this exact tool signature, so it calls it more reliably than a custom equivalent.

### When to use it

- **Code debugging** — Claude reads the file, finds the bug, makes a precise replacement.
- **Code refactoring** — targeted edits to structure, readability, or style.
- **Documentation generation** — adding docstrings, comments, READMEs.
- **Test creation** — writing unit tests alongside implementation.
- **Any file-editing workflow** where you want precise string-replace edits rather than whole-file rewrites.

### Declaring the tool

The text editor tool is **schema-less** — you don't provide an `input_schema`. Just declare the type and name:

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-4-6",
    max_tokens=1024,
    tools=[{
        "type": "text_editor_20250728",
        "name": "str_replace_based_edit_tool",
        "max_characters": 10000,  # optional: truncate large files
    }],
    messages=[
        {"role": "user", "content": "There's a syntax error in my primes.py file. Can you help me fix it?"}
    ],
)
```

A few things to pay attention to:

- **`type`** is the version string. `text_editor_20250728` is the current version for Claude 4 models. The version string must match the model you're calling — older tool versions existed for Sonnet 3.5 and 3.7 and aren't usable on Claude 4.
- **`name`** for the current version is `str_replace_based_edit_tool`. (Earlier versions used the name `str_replace_editor`. If you see code using that name, it's pre-Claude-4.)
- **`max_characters`** (optional) lets you cap file-view output when Claude views large files. Only supported in `text_editor_20250728` and later.

> ⚠️ **No `undo_edit` in the Claude 4 version.** Earlier versions of the text editor tool included an `undo_edit` command; `text_editor_20250728` removed it. If you need undo functionality, you implement it yourself (back up files before editing, keep an edit log).

### The commands Claude will issue

Claude emits a tool_use block with a `command` field plus command-specific parameters. Your application implements each command:

| Command | Purpose | Key parameters |
|---|---|---|
| `view` | Read a file (or list a directory) | `path`, optional `view_range: [start, end]` |
| `str_replace` | Replace an exact string in a file | `path`, `old_str`, `new_str` |
| `create` | Create a new file with content | `path`, `file_text` |
| `insert` | Insert text at a specific line number | `path`, `insert_line`, `new_str` |

### A typical flow

For a debugging request, Claude's first call is almost always a `view`:

```python
# Claude's first response
{
    "type": "tool_use",
    "id": "toolu_01AbCdEf...",
    "name": "str_replace_based_edit_tool",
    "input": {"command": "view", "path": "primes.py"},
}
```

Your code reads the file and returns its contents as the tool_result. For `view` results, it's conventional to include line numbers — this lets Claude reason precisely about where edits should go:

```python
def handle_view(path, view_range=None):
    with open(path) as f:
        lines = f.read().splitlines()
    if view_range:
        start, end = view_range
        lines = lines[start - 1 : None if end == -1 else end]
    # Line-numbered output helps Claude target edits precisely
    return "\n".join(f"{i+1:6d}\t{line}" for i, line in enumerate(lines))
```

After seeing the file, Claude typically follows up with a `str_replace`:

```python
{
    "type": "tool_use",
    "id": "toolu_02XyZ...",
    "name": "str_replace_based_edit_tool",
    "input": {
        "command": "str_replace",
        "path": "primes.py",
        "old_str": "def is_prime(n)\n    if n < 2:",
        "new_str": "def is_prime(n):\n    if n < 2:",
    },
}
```

Your `str_replace` handler reads the file, checks that `old_str` matches exactly once, performs the substitution, and writes it back. Matching must be exact — `str_replace` will (and should) fail if the old string appears zero times or multiple times, because either case means the edit is ambiguous.

### A minimal router

Plugging the text editor into the same loop from the Reminder Agent example is straightforward — just add a case for `str_replace_based_edit_tool` in your `run_tool` function:

```python
def run_tool(tool_name, tool_input):
    if tool_name == "str_replace_based_edit_tool":
        command = tool_input["command"]
        if command == "view":
            return handle_view(tool_input["path"], tool_input.get("view_range"))
        elif command == "str_replace":
            return handle_str_replace(tool_input["path"], tool_input["old_str"], tool_input["new_str"])
        elif command == "create":
            return handle_create(tool_input["path"], tool_input["file_text"])
        elif command == "insert":
            return handle_insert(tool_input["path"], tool_input["insert_line"], tool_input["new_str"])
        else:
            raise ValueError(f"Unknown text editor command: {command}")
    # ... other tools
```

Each handler does the actual filesystem work. The loop, the tool_result formatting, and the error handling are all identical to what you'd write for any other client tool.

> 💡 **Sandbox it.** The text editor tool gives Claude direct write access to your filesystem. In production, run it against a scoped working directory, a git-backed workspace, or a Docker container — somewhere a bad edit won't nuke the wrong file. Claude Code and Cowork both do this.

---

## Web Search Tool

The **web search tool** is a *server* tool — Anthropic runs it, you don't. When you enable it on a request, Claude can decide to search the live web, read results, chain multiple searches if needed, and synthesize the findings into a cited answer, all inside a single API call.

This is the biggest structural difference from every other tool in this document. There's no agentic loop to drive. You don't execute anything. You make one request, and the response comes back with the searches already performed and the answer already written.

### When to use it

- **Fresh information** — news, stock prices, sports scores, weather, anything past Claude's training cutoff.
- **Fact verification** — checking claims against live sources.
- **Research** — letting Claude chain queries to build up information on a topic.
- **Any query where Claude admits it "doesn't know"** and a quick web search would resolve it.

### Enabling web search

Two prerequisites before a request will work:

1. **Your organization admin must enable web search in the Console.** Until this is done, API requests will fail.
2. **The model must support it.** Web search is supported on Claude 4.0 and later (Opus 4.x, Sonnet 4.x, Haiku 4.5). It is *not* available on Claude 3.x models.

Once that's in place, adding web search to a request is a one-liner:

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=4096,
    messages=[
        {"role": "user", "content": "Search for the current prices of AAPL and GOOGL, then calculate which has a better P/E ratio."}
    ],
    tools=[{
        "type": "web_search_20260209",
        "name": "web_search",
        "max_uses": 5,
    }],
)
```

The `type` field is the version identifier. `web_search_20260209` is the current version; `web_search_20250305` is the earlier version that still works on supported models. As with the text editor tool, use the version Anthropic recommends for your model.

### Configuration parameters

| Parameter | Purpose |
|---|---|
| `max_uses` | Caps how many searches Claude can run in one request. Exceeding the cap returns a `max_uses_exceeded` error. |
| `allowed_domains` | Restricts searches to these domains only. Mutually exclusive with `blocked_domains`. |
| `blocked_domains` | Blocks these domains. Mutually exclusive with `allowed_domains`. |
| `user_location` | Localises results. Takes `city`, `region`, `country`, and `timezone`. |

Here's a configuration tuned for a user in Cape Town who only wants results from South African news sources:

```python
tools=[{
    "type": "web_search_20260209",
    "name": "web_search",
    "max_uses": 3,
    "allowed_domains": ["news24.com", "iol.co.za", "dailymaverick.co.za"],
    "user_location": {
        "type": "approximate",
        "city": "Cape Town",
        "region": "Western Cape",
        "country": "ZA",
        "timezone": "Africa/Johannesburg",
    },
}]
```

### What comes back

The response contains an interleaved sequence of content blocks showing what Claude did:

```python
[
    # 1. Claude explains what it's about to search
    {"type": "text", "text": "I'll search for the current prices of AAPL and GOOGL."},

    # 2. The server-side tool call
    {
        "type": "server_tool_use",
        "id": "srvtoolu_01WYG3ziw...",
        "name": "web_search",
        "input": {"query": "AAPL stock price today"},
    },

    # 3. The search results (returned directly by Anthropic — you don't fetch these)
    {
        "type": "web_search_tool_result",
        "tool_use_id": "srvtoolu_01WYG3ziw...",
        "content": [
            {
                "type": "web_search_result",
                "title": "Apple Inc. (AAPL) Stock Price",
                "url": "https://...",
                "encrypted_content": "EqgfCioIARgBIiQ3Y...",  # opaque, for multi-turn context
                "page_age": "2 hours ago",
            },
            # ... more results
        ],
    },

    # 4. More searches, more results, and eventually the final answer with citations
    {"type": "text", "text": "Based on current prices, AAPL trades at..."},
]
```

Two blocks are new: `server_tool_use` (Claude calling the search) and `web_search_tool_result` (what Anthropic returned). Both are informational — your application doesn't need to handle them the way you'd handle a client tool's `tool_use` block. Just read the final `text` blocks for the answer.

> 💡 **Citations are automatic.** Claude cites its sources in the final text output. You don't need to parse citation data yourself unless you want structured links for your UI — the prose answer already has them.

### Usage and pricing

The `usage` block of the response includes a new field:

```python
response.usage.server_tool_use
# {"web_search_requests": 2}
```

That's the billable count. Web search is **$10 per 1,000 searches**, billed separately from and in addition to standard token costs. Every search Claude performs in a request counts as one use, regardless of how many results it returns. Failed searches are not billed.

Standard token costs still apply on top: the search results Claude reads count as input tokens, and they'll continue to count as input tokens in subsequent turns of the same conversation (since they're part of the message history).

### The `pause_turn` stop reason

Server tools run their own internal loop. If Claude is mid-research when the server-side iteration limit is hit, you'll get back `stop_reason: "pause_turn"` instead of `"end_turn"`. This is **not an error** — it means the work isn't finished. Resend the conversation (including the paused response) and Claude will continue from where it left off:

```python
while True:
    response = client.messages.create(
        model="claude-opus-4-7",
        messages=messages,
        tools=[{"type": "web_search_20260209", "name": "web_search"}],
        max_tokens=4096,
    )
    if response.stop_reason != "pause_turn":
        break
    # Pass the paused response back unchanged so Claude can continue
    messages = [
        *messages[:-1] if messages[-1]["role"] == "assistant" else messages,
        {"role": "assistant", "content": response.content},
    ]
```

### Prompt caching with web search

Web search works with prompt caching. Adding a `cache_control` breakpoint after the last `web_search_tool_result` block in a multi-turn conversation lets subsequent turns reuse the cached search content without re-billing the input tokens. This can be a significant cost saver in long research sessions.

---

## RAG and Agentic Search

So far we've seen how Claude can call tools you define, use Anthropic's web search to reach the live internet, and edit files directly. But what about the case where the information Claude needs already exists — it's just locked up in documents you own? A company's internal wiki. A 1,200-page legal contract. Ten years of support tickets. An SEC filing. A codebase.

The answer is some form of **retrieval**: finding the right chunk of information at the right moment and getting it into Claude's context. The two main approaches are **RAG** (a preprocessing pipeline you build once and query many times) and **agentic search** (letting Claude call retrieval tools itself, on demand, during the conversation). This section covers RAG; agentic search is coming up in a future section.

---

### The Large Document Problem

Suppose you have an 800-page financial document and you want to ask Claude *"What risk factors does this company have?"* The information is in the document somewhere, but you need to get it to Claude to answer. How?

You have two fundamentally different options:

1. **Include everything in the prompt.** Dump the whole document in, let Claude read it, ask your question.
2. **Retrieve only what's relevant.** Pre-process the document into chunks, figure out which chunks answer the question, and only send those.

Which is right depends on how big your knowledge base actually is — and the threshold is higher than most people think.

---

### Option 1: Just Put Everything in the Prompt

The simplest approach: extract all the text from the document and stuff it into your prompt along with the user's question.

```
Answer the user's question about the financial document.

<user_question>
{user_question}
</user_question>

<financial_document>
{financial_document}
</financial_document>
```

This used to be a non-starter because of prompt size limits. That's no longer the default situation. Current Claude models support up to **1 million tokens** of context (about 2,000 pages), which makes a lot of "big" documents fit comfortably.

Anthropic's own guidance is: **if your knowledge base is under ~200,000 tokens (roughly 500 pages), just include it all in the prompt**. Don't build RAG. The simpler approach is the better approach at that scale. Pair it with **prompt caching** and you get the document cached between calls — subsequent queries on the same document run up to 2× faster and cost up to 90% less.

The trade-offs are real but easy to reason about:

- **Cost.** More tokens in, more tokens billed. For frequent queries, prompt caching mostly solves this.
- **Latency.** Larger prompts take longer to process. Also mostly solved by caching after the first call.
- **Model focus.** Claude does get somewhat less precise on extremely long prompts — but "extremely long" here means *near the context limit*, not "a few thousand tokens."
- **Hard ceiling.** Eventually you hit the context limit. A corpus of 100 reports each 500 pages long won't fit.

> 💡 **Default to this approach.** If the full corpus fits, skip RAG entirely. The complexity of a retrieval pipeline isn't justified for knowledge bases you could just paste into a single prompt.

---

### Option 2: Retrieval-Augmented Generation (RAG)

When the corpus is too big to fit, **RAG** (Retrieval-Augmented Generation) is the standard answer. The idea is straightforward: break the knowledge base into smaller chunks ahead of time, and when a user asks a question, search through the chunks and include only the most relevant ones in the prompt.

If someone asks *"What risks does this company face?"*, you'd search your chunks, find the "Risk Factors" section, and include just that chunk in the prompt alongside the question.

**Benefits:**

- Claude focuses only on the most relevant content — less noise, better answers.
- Scales to knowledge bases far beyond any context window.
- Works across many documents simultaneously.
- Smaller prompts mean faster, cheaper requests.

**Challenges:**

- Requires a preprocessing pipeline — you have to set this up once and maintain it.
- You need a search mechanism that can actually find "relevant" chunks reliably.
- A retrieved chunk may not contain all the context Claude needs to answer.
- Chunking is more art than science — split by fixed size? By paragraph? By section? Each option changes what gets retrieved.

The trade-off: **RAG swaps simplicity for scalability.** You accept more upfront engineering in exchange for being able to handle corpora that couldn't possibly fit in a prompt.

---

### How Traditional RAG Actually Works

A standard RAG pipeline has two phases: **indexing** (done once, upfront) and **retrieval** (done at query time).

**Indexing phase:**

1. **Chunk** the corpus — break each document into smaller pieces, typically a few hundred tokens each.
2. **Embed** each chunk — use an embedding model to convert it into a vector that encodes its meaning.
3. **Index for lexical search** — build a BM25 index that supports exact keyword matching.
4. **Store** the embeddings in a vector database and the BM25 index alongside it.

**Retrieval phase (at query time):**

1. **Embed the user's query** using the same embedding model.
2. **Semantic search** — find the chunks whose embeddings are closest to the query embedding (measures meaning-similarity).
3. **Lexical search** — use BM25 to find chunks with exact keyword matches.
4. **Fuse the results** — combine and deduplicate the two lists using a rank fusion technique.
5. **Pass the top-K chunks** to Claude as context, along with the original question.

> 💡 **Why use both semantic search and BM25?** They catch different kinds of relevance. Embeddings are great for *meaning* — a query about "auto insurance premiums" will match a chunk about "car coverage rates" even with no overlapping words. BM25 is great for *exact matches* — a query for error code `TS-999` will find the chunk that mentions `TS-999` specifically, where an embedding model might miss it. The combination consistently outperforms either approach alone.

---

### Chunking Strategies

How you cut up your documents is one of the biggest levers you have in a RAG pipeline. Good chunks give Claude the context it needs to answer well. Bad chunks send irrelevant material to the prompt, cut sentences in half, or scatter related ideas across multiple retrievals — and the symptoms look identical to "the model is bad at this."

Consider a document with two sections: one on medical research, one on software engineering. A user asks *"How many bugs did engineers fix this year?"* If your chunking strategy puts the word "bug" from the medical section (where it might mean an insect or a virus) in the same chunk as surrounding medical context, your retriever may happily return the *wrong* chunk because it matches the word. The answer Claude produces will be wrong — and the retrieval pipeline is where the failure started, not the model.

There are four main approaches, each with different trade-offs.

#### 1. Size-based chunking

The simplest approach: split the text into equal-length pieces. A 325-character document becomes three chunks of roughly 108 characters each.

Easy to implement, works on any input — but it cuts words mid-sentence, separates headers from their content, and strips context from the surrounding text. The fix is to add **overlap**: each chunk includes some characters from its neighbours, so boundary context isn't lost.

```python
def chunk_by_char(text, chunk_size=150, chunk_overlap=20):
    chunks = []
    start_idx = 0

    while start_idx < len(text):
        end_idx = min(start_idx + chunk_size, len(text))
        chunks.append(text[start_idx:end_idx])
        start_idx = end_idx - chunk_overlap if end_idx < len(text) else len(text)

    return chunks
```

> ⚠️ **Chunk by tokens, not characters, in production.** Embedding models have token limits (typically 512 to 8,192 tokens depending on the model), not character limits. A quick mental conversion for English: 1 token ≈ 4 characters, or about ¾ of a word. Character-based chunking is fine for learning the mechanics, but production systems should use a tokenizer (e.g., `tiktoken`, or the one shipped with your embedding model) so chunk sizes line up with what the embedder actually sees.

#### 2. Structure-based chunking

Use the document's natural structure — headers, sections, paragraphs — as your chunk boundaries. This produces the cleanest, most meaningful chunks because each one represents a complete logical unit.

```python
def chunk_by_section(document_text):
    # Split a markdown document on ## headers
    pattern = r"\n## "
    return re.split(pattern, document_text)
```

This is the best approach when you can rely on structure — well-formatted Markdown, clean HTML, internal company reports with consistent headings. It's useless when your input is a plain-text PDF dump or arbitrary user content with no reliable markers.

#### 3. Sentence-based chunking

A practical middle ground: split on sentence boundaries, then group N sentences into a chunk, optionally with sentence overlap. Works on any text that has punctuation.

```python
def chunk_by_sentence(text, max_sentences_per_chunk=5, overlap_sentences=1):
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks = []
    start_idx = 0

    while start_idx < len(sentences):
        end_idx = min(start_idx + max_sentences_per_chunk, len(sentences))
        chunks.append(" ".join(sentences[start_idx:end_idx]))
        start_idx += max_sentences_per_chunk - overlap_sentences

    return chunks
```

Good default for prose. Worse for code, tables, or anything without clear sentence structure.

#### 4. Semantic-based chunking

The most sophisticated approach: embed each sentence, measure semantic similarity between consecutive sentences, and start a new chunk when the similarity drops below a threshold. The chunk boundaries line up with actual topic shifts.

This produces the most coherent chunks but is computationally expensive (you're running an embedding model during chunking, not just at retrieval time) and more complex to implement. Worth it for high-value corpora where retrieval quality matters more than preprocessing cost.

#### Recursive chunking: the common production default

One more strategy worth mentioning because it's the go-to in most production systems: **recursive character splitting** (the `RecursiveCharacterTextSplitter` pattern, widely used via LangChain). It tries splitters in order of preference — paragraph breaks first, then sentences, then words, falling back to raw character cuts only as a last resort. You get structure-aware chunks when structure exists, and graceful degradation when it doesn't.

#### How big should chunks be?

Anthropic's canonical guidance: **"no more than a few hundred tokens" per chunk**. In practice, that lands at roughly:

| Chunk size | Best for |
|---|---|
| **128–256 tokens** | Fact-based queries, precise keyword matching. Smaller = more focused, but may miss surrounding context. |
| **256–512 tokens** | General-purpose sweet spot. Most RAG systems live here. |
| **512–1024 tokens** | Analytical questions, long-form content where flow matters. |
| **> 1024 tokens** | Rarely worth it. Larger chunks compress more into each embedding, blurring the distinct ideas inside. |

**Overlap** is typically 10–20% of the chunk size. AWS Bedrock's default is 300 tokens with 20% overlap — a reasonable starting baseline if you're not sure.

> 💡 **Pair chunking with Contextual Retrieval.** Chunking is *upstream* of Contextual Retrieval (covered next). No matter which chunking strategy you pick, prepending chunk-specific context via an LLM pass substantially improves retrieval accuracy — it's the technique that matters most for chunk quality, not the splitter itself.

#### Choosing your strategy

Your choice depends on what guarantees you have about your documents:

- **You control the format** (internal reports, company wikis, clean Markdown) → **structure-based**. Best quality, cleanest chunks.
- **You have general prose** (articles, emails, transcripts) → **sentence-based** or **recursive**. Reliable defaults.
- **You have arbitrary/mixed content** (code, PDFs, user uploads) → **size-based with overlap**, or **recursive** as an improvement. The reliable fallback that won't break.
- **You have a small, high-value corpus** and care about accuracy more than preprocessing cost → **semantic-based**.

> 💡 **There's no single "best" strategy.** Run evals on your actual corpus and query patterns. The difference between a good and a bad chunking strategy can swing retrieval accuracy by tens of percentage points — it's worth testing 2–3 approaches before committing.

---

### Semantic Search and Embeddings

Once your documents are chunked, the next question is: *how do you actually find the right chunk when a user asks a question?* The RAG mechanics section introduced **hybrid search** (semantic + BM25) at a high level. This section zooms in on the semantic half — how text gets turned into numbers that can be compared.

#### The search problem

A user asks *"What risks does this company face?"* and you have 50,000 chunks in your knowledge base. Keyword search would look for chunks containing the word "risk" — which might miss chunks that talk about "exposure," "vulnerabilities," or "headwinds" without using the exact word. **Semantic search** solves this by matching on *meaning* rather than exact words.

The mechanism: convert both the question and every chunk into high-dimensional vectors (embeddings), then find the chunks whose vectors are closest to the question's vector. "Closest" here means semantically similar — the geometry of the embedding space encodes meaning.

#### What is a text embedding?

A text embedding is a numerical representation of the meaning of a piece of text. The process:

1. You feed text into an **embedding model**.
2. The model outputs a long list of numbers (typically 256 to 2048 floats).
3. Each number represents some learned feature of the text — conceptually, one dimension might capture "how much this text is about science," another "how formal the tone is," another "how concrete vs. abstract the language is."

That intuition is useful but **imprecise by design**. The actual features each dimension represents are learned during training and aren't directly interpretable by humans. You never look at a single number in an embedding and say "that's the sentiment score." The meaning emerges from the *geometry* of the whole vector relative to other vectors.

> ⚠️ **A common misconception.** Some sources say each embedding value "ranges from -1 to +1." This isn't strictly true — raw embedding values can fall outside that range. What *is* typically true is that when embeddings are **L2-normalized** (which most modern embedding models, including Voyage's, do by default), the **cosine similarity** between two embeddings ranges from -1 to +1. The similarity score has that range, not the individual values. Don't rely on the -1/+1 range when validating your embeddings — rely on it when interpreting similarity scores.

#### Voyage AI: the recommended embedding provider for Claude

Anthropic doesn't produce its own embedding model. The officially recommended third-party provider is **Voyage AI**, whose models consistently top general-purpose and domain-specific retrieval benchmarks. **Google's Gemini embeddings** are a second Anthropic-recommended option. Your embedding model choice is independent of your generation model — you're free to mix Voyage embeddings with Claude for generation, or any other combination. You'll need a separate Voyage account and API key (free tier available for experimentation).

Current Voyage models worth knowing:

| Model | When to use |
|---|---|
| **`voyage-3-large`** | General-purpose, Anthropic's default recommendation. Excellent multilingual quality. |
| **`voyage-4-large`** | Newest generation (2025). Best overall quality, shared embedding space with other voyage-4 models. |
| **`voyage-4`** | Balanced quality and cost. |
| **`voyage-4-lite`** | Cheap, fast, lower-quality — good for high-volume or latency-sensitive use cases. |
| **`voyage-code-3`** | Tuned specifically for code retrieval. Use for codebases. |
| **`voyage-context-3`** | Contextualized chunk embeddings — handles the "chunks lose context" problem automatically, without a separate LLM pass (see the Contextual Retrieval section below). |
| **`voyage-finance-2`**, **`voyage-law-2`** | Domain-tuned for finance and legal text respectively. |

#### Setup

Getting from zero to your first embedding takes three steps: create a Voyage account, generate an API key, and wire it into your project.

**1. Sign up at Voyage.** Go to [voyageai.com](https://www.voyageai.com/), click **Login** in the top-right corner, and create an account. Free tier credits are included, which is more than enough to experiment.

**2. Create an API key.** Once logged in, open the **API Keys** section in the left nav bar, click **Create new secret key**, give it a descriptive name (e.g. `"Test Key"` or `"rag-experiments"`), and click **Create secret key**. Copy the key immediately — Voyage won't show it again, and if you lose it you'll have to generate a new one.

**3. Add it to your `.env` file.** The variable name must be exactly `VOYAGE_API_KEY` — that's what the Voyage SDK looks for by default.

```bash
# .env (alongside your notebook)
ANTHROPIC_API_KEY="sk-ant-..."
VOYAGE_API_KEY="pa-..."
```

> ⚠️ **Add `.env` to your `.gitignore`.** API keys committed to GitHub are the single most common way beginners leak credentials. Voyage keys are tied to real billing on paid tiers, and leaked keys get scraped by bots within minutes. If you do push a key by accident, rotate it immediately from the Voyage dashboard.

**4. Install the SDK:**

```bash
pip install voyageai
```

**5. Verify it works.** The basic embedding call:

```python
from dotenv import load_dotenv
import voyageai

load_dotenv()
client = voyageai.Client()  # picks up VOYAGE_API_KEY from env

def generate_embedding(text, model="voyage-3-large", input_type="query"):
    result = client.embed([text], model=model, input_type=input_type)
    return result.embeddings[0]

# Returns a list of floats — the embedding vector
query_embedding = generate_embedding("What risks does this company face?")
print(len(query_embedding))  # 1024 by default for voyage-3-large
```

If you get back a list of 1024 floats, you're set. If you get an authentication error, double-check that the variable name in `.env` is exactly `VOYAGE_API_KEY` — typos here are a common gotcha.

#### The `input_type` parameter matters more than it looks

Voyage's `input_type` parameter has three valid values: `"query"`, `"document"`, or `None`. Under the hood, Voyage **automatically prepends a different prompt** to your text based on this value, producing embeddings optimized for the retrieval role.

- **Embedding your chunks during indexing?** Use `input_type="document"`.
- **Embedding the user's question at retrieval time?** Use `input_type="query"`.
- **Not doing retrieval (just generic similarity)?** Use `input_type=None`.

Mixing these up silently degrades retrieval quality — the embeddings still come back, they just don't line up as well geometrically. A clean pattern:

```python
# Indexing time — embed once per chunk
chunk_embeddings = client.embed(
    chunks,
    model="voyage-3-large",
    input_type="document",
).embeddings

# Query time — embed the user's question
query_embedding = client.embed(
    [user_question],
    model="voyage-3-large",
    input_type="query",
).embeddings[0]

# Now compare: cosine similarity between query_embedding and each chunk_embedding
```

#### Choosing output dimensions

Modern Voyage models (`voyage-3-large` and later) support configurable embedding dimensions via **Matryoshka learning**: 2048, 1024 (default), 512, or 256. Smaller dimensions cost less to store and search but lose some retrieval quality.

A practical rule of thumb:

| Dimensions | Trade-off |
|---|---|
| **2048** | Best quality, highest storage cost. Worth it for small-to-medium corpora where quality matters. |
| **1024** (default) | Sensible baseline. Good quality at reasonable cost. |
| **512** | ~4× cheaper storage than 2048. Minor quality drop. |
| **256** | Very cheap. Meaningful quality drop — only worth it at massive scale. |

```python
result = client.embed(
    chunks,
    model="voyage-3-large",
    input_type="document",
    output_dimension=512,  # smaller vectors, cheaper storage
)
```

#### What you do with the embedding

The embedding itself is just a list of numbers — the real work happens when you **compare** embeddings to find similarity. The next section walks through the full pipeline end-to-end: chunking, embedding, storing, and finally retrieving the right chunks for a user's query.

> 💡 **Want embeddings that already solve the chunk-context problem?** Voyage's `voyage-context-3` model produces **contextualized chunk embeddings** — each chunk is embedded with awareness of its surrounding document context, automatically. It's a drop-in replacement for standard embeddings and eliminates the need for the separate LLM-pass approach described further below. Cheaper and faster than manual Contextual Retrieval, though you trade some customisation.

---

### The RAG Pipeline End-to-End

You now have all the pieces: a way to chunk documents, a way to embed them, and an understanding of why hybrid search beats either semantic or keyword search alone. Here's how they fit together into a complete pipeline, with a concrete worked example.

#### The scenario

Suppose we have an internal company report with two sections — picking up the same "bug" example from the Chunking Strategies section earlier:

- **Section 1: Medical Research** — *"This year saw significant strides in our understanding of XDR-47, a 'bug' we have not seen before."*
- **Section 2: Software Engineering** — *"This division dedicated significant effort to studying various infection vectors in our distributed systems."*

The user will eventually ask: *"I'm curious about the company. In particular, what did the software engineering dept do this year?"*

Notice the trap — both sections use words that could appear in either context ("bug," "infection vectors"). Keyword search would struggle here. Semantic search is the right tool, and we need to get the *right* chunk back despite the overlapping vocabulary.

#### Step 1: Chunk the source text

From the Chunking Strategies section — we break the document into retrievable pieces. In this case the two sections become our two chunks. A real system would have thousands or millions.

#### Step 2: Generate embeddings

Each chunk gets run through an embedding model that turns it into a vector. Real embedding vectors have 1024 or more dimensions, which is impossible to visualise — so for intuition, let's pretend we have a toy embedding model that returns just **two numbers per chunk**, and we know what each number represents:

- First number: *"how much this text is about medicine"*
- Second number: *"how much this text is about software engineering"*

> ⚠️ **This is a teaching fiction.** Real embeddings have hundreds or thousands of dimensions, and the meaning of each one is learned during training — not directly interpretable. The two-number version is just to make the geometry visible. The mechanics are identical at scale; the intuition carries over.

For our two chunks, a well-trained toy model might output:

| Chunk | Embedding | Intuition |
|---|---|---|
| Medical Research chunk | `[0.97, 0.34]` | Mostly medical, small software undertone (from the word "bug"). |
| Software Engineering chunk | `[0.30, 0.97]` | Mostly software, small medical undertone (from "infection vectors"). |

#### Normalization

Before storing these, the embedding API performs **L2 normalization** — scaling each vector so its magnitude (length) equals 1. You don't do this yourself; it's handled automatically by the embedding provider.

After normalization, our vectors become:

| Chunk | Normalized embedding |
|---|---|
| Medical Research | `[0.944, 0.331]` |
| Software Engineering | `[0.295, 0.955]` |

Geometrically, every normalized vector now sits on the surface of a unit circle (in 2D) or a unit sphere (in higher dimensions). The only thing distinguishing one vector from another is its **direction** — which is exactly what we want when comparing meaning.

#### Step 3: Store in a vector database

The embeddings get stored in a **vector database** — a specialised database optimised for storing, indexing, and searching through long numerical vectors. Common options:

- **Pinecone** — managed, serverless, widely used in production.
- **Weaviate** — open-source, strong hybrid search support.
- **pgvector** — extension for PostgreSQL. Great if you already run Postgres and don't want another service.
- **Chroma** — lightweight, good for local dev and prototyping.
- **Qdrant** — open-source with strong performance on large corpora.
- **Milvus** — distributed, designed for very large scale.

At this point, all the work is preprocessing — it happens once, ahead of time. Now we wait for a query.

#### Step 4: Process the user's query

The user submits: *"I'm curious about the company. In particular, what did the software engineering dept do this year?"*

We run this query through the **same** embedding model used for the chunks (using `input_type="query"` in Voyage, since we're embedding a question rather than a document). Our toy model might output:

- Raw: `[0.10, 0.89]` — low medical score, high software score.
- Normalized: `[0.112, 0.993]`.

#### Step 5: Find similar embeddings

We send the query embedding to the vector database and ask: *"Which stored chunks are closest to this?"* The database runs similarity calculations across all stored embeddings and returns the top matches — ranked by how similar they are to the query.

In our case, the database returns the Software Engineering chunk as the top match. The Medical Research chunk is much further away in embedding space, even though both chunks contain words that could be confused with the other topic.

#### How similarity is actually measured: cosine similarity

Vector databases use **cosine similarity** to measure how close two embeddings are. It measures the cosine of the angle between two vectors:

- Values range from **-1 to +1**.
- **Close to 1** → vectors point in nearly the same direction → high similarity.
- **0** → vectors are perpendicular → no relationship.
- **Close to -1** → vectors point in opposite directions → very different.

For our toy example:

| Comparison | Cosine similarity |
|---|---|
| Query vs. Software Engineering chunk | **0.983** (very high — these belong together) |
| Query vs. Medical Research chunk | **0.398** (much lower — clearly different topic) |

The database picks the Software Engineering chunk because it has the higher score.

> 💡 **Cosine distance vs. cosine similarity.** You'll often see "cosine distance" in vector DB documentation — it's defined as `1 - cosine_similarity`. So a distance of 0 means perfect match, and larger values mean less similar. It's the same underlying math, just flipped so smaller numbers mean "closer." Use whichever your chosen database expects.

> 💡 **Why cosine and not Euclidean distance?** On L2-normalized vectors, cosine similarity, dot product, and Euclidean distance all produce the **same ranking** — they're mathematically equivalent for ordering purposes. Many vector databases use dot product internally because it's computationally faster, but report results to you as cosine similarity. For raw (non-normalized) embeddings, cosine and Euclidean can give different answers — and cosine is almost always what you want for semantic similarity, because magnitude (how "big" the vector is) doesn't carry meaning in most modern embedding models.

#### Step 6: Construct the final prompt

We take the user's question, stitch in the retrieved chunk as context, and send the whole thing to Claude:

```
Answer the user's question about the company's annual report.

<user_question>
I'm curious about the company. In particular, what did the software
engineering dept do this year?
</user_question>

<report>
## Section 2: Software Engineering
This division dedicated significant effort to studying various
infection vectors in our distributed systems.
</report>
```

Claude generates its answer based only on the retrieved chunk, not the full document. No medical content leaks in, because the retrieval step correctly ruled it out — even though both sections had overlapping vocabulary.

#### The whole pipeline in one view

| Phase | Step | What happens |
|---|---|---|
| **Preprocessing** (once) | 1. Chunk | Split documents into retrievable pieces. |
| | 2. Embed | Run each chunk through an embedding model. |
| | 3. Store | Put the embeddings in a vector database. |
| **Query time** (per request) | 4. Embed query | Run the user's question through the same embedding model. |
| | 5. Retrieve | Ask the database for the top-K chunks closest to the query vector. |
| | 6. Generate | Pass the question + retrieved chunks to Claude; get the final answer. |

That's a complete RAG pipeline. From here, the rest of the RAG section builds on this foundation — **Lexical search** (next) supplements step 4-5 with exact-term matching; **Contextual Retrieval** improves step 2 by prepending chunk-specific context before embedding; **Reranking** improves step 5 by filtering the initial top-K down to the most relevant. Each of these sits on top of the pipeline above; none of them replaces it.

---

### Lexical Search and Hybrid Retrieval

Semantic search is powerful, but it misses things — particularly **exact matches on specific strings**. Imagine your knowledge base contains a cybersecurity report referencing incident `INC-2023-Q4-011`. A user asks *"What happened with INC-2023-Q4-011?"* — and your semantic retriever returns the cybersecurity section (good), plus a finance section about "Q4 incidents affecting the budget" that never mentions the specific incident ID (not good). Semantic search matched on *concepts* — Q4, incidents — not on the exact identifier the user typed.

This failure mode is common and predictable:

- Product SKUs, error codes, IDs: `TS-999`, `PROD-AXR4-77`, `INC-2023-Q4-011`.
- Rare proper nouns: specific people, places, acronyms.
- Technical terms where the exact word matters: `kubelet`, `CVE-2024-3094`, `SIGTERM`.

Semantic search can miss these because the embedding model doesn't have strong signal for strings it never saw much during training. The fix isn't to replace semantic search — it's to add a second retrieval path in parallel and merge the results. This is called **hybrid search**.

#### The hybrid search idea

Run two retrievers side by side over the same corpus:

- **Semantic retrieval** — embedding-based nearest-neighbour search. Catches conceptual matches, paraphrases, and synonyms.
- **Lexical retrieval** — classic text search that rewards exact term matches. Catches IDs, rare words, technical terms.

Then merge the two result lists into a single ranked set of chunks to pass to Claude. You lose neither advantage.

The dominant algorithm for the lexical half is **BM25**.

#### How BM25 works

**BM25** (Best Match 25) is a ranking function from information retrieval that scores how relevant a document is to a search query, based on exact term matching. It's been the default ranking algorithm in Elasticsearch and Lucene for over a decade. The intuition is simple and the math is tractable.

Given a query, BM25 processes it in four conceptual steps:

**1. Tokenize.** Break the query into individual terms. *"What happened with INC-2023-Q4-011?"* becomes `["what", "happened", "with", "inc-2023-q4-011"]`. In practice you'd also lowercase and optionally remove stopwords.

**2. Count term frequency.** For each term, count how often it appears in each document and across the whole corpus.

**3. Weight terms by rarity (inverse document frequency).** Terms that appear in many documents get low weight — they don't discriminate. Terms that appear in few documents get high weight — they're strong signal. So `"with"` gets basically zero weight (it's in every document), while `"INC-2023-Q4-011"` gets a very high weight (it appears in maybe one chunk, tops).

**4. Score each document.** Combine term frequency and weights to produce a relevance score per document. Return the top-K.

BM25 has two standard tuning parameters you'll see in implementations:

- **`k1`** (typically 1.2–2.0) — controls term-frequency saturation. Repeating a term five times shouldn't score five times higher than once; `k1` controls where the curve flattens.
- **`b`** (typically 0.75) — controls document-length normalisation. Longer documents are naturally more likely to contain any given term by chance; `b` penalises that.

You rarely need to change these defaults. The `rank_bm25` library's `BM25Okapi` implementation uses `k1=1.5, b=0.75`, which is a solid baseline.

#### Implementation

In Python, the go-to library is **`rank_bm25`**. Here's a minimal setup:

```python
from rank_bm25 import BM25Okapi

# 1. Chunk your corpus (same chunks you embedded for semantic search)
chunks = chunk_by_section(text)

# 2. Tokenize each chunk — rank_bm25 expects lists of tokens, not strings
tokenized_chunks = [chunk.lower().split() for chunk in chunks]

# 3. Build the index
bm25 = BM25Okapi(tokenized_chunks)

# 4. At query time, tokenize the query the same way
query = "What happened with INC-2023-Q4-011?"
tokenized_query = query.lower().split()

# 5. Get scores for every chunk, or just pull the top-N
top_chunks = bm25.get_top_n(tokenized_query, chunks, n=3)

for chunk in top_chunks:
    print(chunk[:200], "\n----\n")
```

Run this on a corpus where the cybersecurity section contains `INC-2023-Q4-011` and semantic search was picking up the finance section by mistake, and BM25 will correctly rank the cybersecurity section first — because only that section contains the rare, highly-weighted identifier.

> 💡 **Use the same preprocessing on both sides.** If you lowercase your chunks before indexing, lowercase the query too. If you strip punctuation from chunks, strip it from the query. BM25 operates on exact token matches, so any mismatch in preprocessing silently hurts recall.

> ⚠️ **`rank_bm25` doesn't scale to massive corpora.** It's fine for prototypes and up to maybe a few hundred thousand chunks, but past that point it gets slow. For larger corpora, look at **BM25S** (a much faster drop-in replacement — `pip install bm25s`), **Elasticsearch** (battle-tested for billions of documents), or the built-in BM25 support in databases like **OpenSearch**, **Postgres + `pg_search`**, or **Weaviate** (which does hybrid search natively).

#### Merging the two result lists

Running semantic search and BM25 separately gets you two ranked lists of chunks. The question is: how do you combine them into a single ranking?

The standard answer is **Reciprocal Rank Fusion (RRF)**. RRF is simple and works well:

```
RRF_score(doc) = Σ over each ranker r: 1 / (k + rank_r(doc))
```

Where `k` is a smoothing constant (usually 60) and `rank_r(doc)` is the document's position in ranker `r`'s list. Chunks that rank well in *both* retrievers float to the top; chunks that rank well in only one still make it in but don't dominate.

The beauty of RRF is that it doesn't need either ranker to produce comparable scores — semantic similarity scores (0–1 range) and BM25 scores (unbounded) live in different universes, but RRF only looks at ranks, not raw values.

Many production systems bake this in: **Weaviate's hybrid search** and **Elasticsearch's hybrid queries** both use RRF out of the box. For hand-rolled pipelines, a simple RRF implementation is maybe 20 lines of Python.

#### When to reach for hybrid search

- **Always, if your queries might include IDs, error codes, version strings, or rare proper nouns.** Semantic-only will miss these predictably.
- **Usually, if you're querying technical documentation.** Function names, config keys, and API endpoints are where BM25 shines.
- **Sometimes not, if your queries are always natural-language paraphrases of concepts** — a wellness chatbot, a cooking assistant, a general Q&A system over broad knowledge. Here semantic alone often does fine and hybrid adds complexity for little gain.
- **Anthropic's own guidance lands on hybrid as the baseline** for serious RAG, and the Contextual Retrieval results (covered next) measured hybrid retrieval with both Contextual Embeddings *and* Contextual BM25 — because both sides benefit from context enrichment.

---

### Building a Hybrid Retriever

The previous section introduced RRF and noted that hybrid search is the baseline — this section walks through actually building it. The idea: wrap your semantic index and your BM25 index in a unifying class that forwards every query to both and merges the results with RRF.

#### A shared interface for any search method

The trick that makes this clean is giving every index the **same API**. If `VectorIndex` and `BM25Index` both expose `add_document()` and `search()`, you can swap them in and out of a coordinator without the coordinator caring about the internals.

In Python, you can enforce this with a `Protocol`:

```python
from typing import Protocol, Dict, Any, List, Tuple

class SearchIndex(Protocol):
    def add_document(self, document: Dict[str, Any]) -> None: ...
    def search(self, query_text: str, k: int = 1) -> List[Tuple[Dict[str, Any], float]]: ...
```

Any class that implements both methods can be passed to the retriever. `VectorIndex`, `BM25Index`, a graph-based index, a keyword lookup — they're all interchangeable from the retriever's perspective.

#### A worked RRF example

Before looking at the code, it helps to see RRF score an actual case. Suppose we search for *"What happened with INC-2023-Q4-011?"* and our two indexes return these rankings:

| Rank | VectorIndex returns | BM25Index returns |
|---|---|---|
| 1 | Section 2 | Section 6 |
| 2 | Section 7 | Section 2 |
| 3 | Section 6 | Section 7 |

Applying `RRF_score(d) = Σ 1 / (k + rank_i(d))` with `k = 1` (used here for clearer arithmetic — production usually uses `k = 60`):

| Section | VectorIndex rank | BM25 rank | RRF score |
|---|---|---|---|
| **Section 2** | 1 | 2 | `1/(1+1) + 1/(1+2)` = **0.833** |
| **Section 6** | 3 | 1 | `1/(1+3) + 1/(1+1)` = **0.750** |
| **Section 7** | 2 | 3 | `1/(1+2) + 1/(1+3)` = **0.583** |

The merged ranking is: **Section 2 → Section 6 → Section 7**.

This makes intuitive sense. Section 2 ranked strongly in both indexes, so it floats to the top. Section 6 was BM25's top pick but only third for the vector index — it still makes second overall because one strong ranking is enough to matter. Section 7 was middling in both, so it lands last.

> 💡 **Why `k` smooths the ranks.** RRF uses `1 / (k + rank)` rather than `1 / rank` because `rank = 1` would otherwise dominate everything. With `k = 60`, the scores for ranks 1, 2, 3 become 0.0164, 0.0161, 0.0159 — much closer together, meaning many good rankings can outweigh one great one. With `k = 1`, rank 1 scores 0.5 while rank 2 scores 0.333 — rank 1 dominates more. The larger `k`, the more democratic the fusion.

#### The `Retriever` class

Here's a clean, runnable implementation:

```python
from typing import Protocol, Dict, Any, List, Tuple

class SearchIndex(Protocol):
    def add_document(self, document: Dict[str, Any]) -> None: ...
    def search(self, query_text: str, k: int = 1) -> List[Tuple[Dict[str, Any], float]]: ...

class Retriever:
    def __init__(self, *indexes: SearchIndex):
        if not indexes:
            raise ValueError("At least one index must be provided")
        self._indexes = list(indexes)

    def add_document(self, document: Dict[str, Any]) -> None:
        """Add a document to every wrapped index."""
        for index in self._indexes:
            index.add_document(document)

    def search(self, query_text: str, k: int = 5, k_rrf: int = 60) -> List[Tuple[Dict[str, Any], float]]:
        """Query every index and merge results with Reciprocal Rank Fusion."""
        # Run all indexes — each returns a ranked list of (doc, score) tuples
        all_results = [index.search(query_text, k=k) for index in self._indexes]

        # Accumulate RRF scores across all indexes
        # Key each document by something stable — content string works if docs are hashable by content
        rrf_scores: Dict[str, float] = {}
        doc_lookup: Dict[str, Dict[str, Any]] = {}

        for results in all_results:
            for rank, (doc, _score) in enumerate(results, start=1):
                doc_key = doc["content"]  # use content as the merge key
                rrf_scores[doc_key] = rrf_scores.get(doc_key, 0.0) + 1.0 / (k_rrf + rank)
                doc_lookup[doc_key] = doc

        # Sort by RRF score, return top-k
        ranked = sorted(rrf_scores.items(), key=lambda item: item[1], reverse=True)
        return [(doc_lookup[key], score) for key, score in ranked[:k]]
```

Usage looks like this:

```python
# Build each index separately
vector_index = VectorIndex(...)
bm25_index = BM25Index(...)

# Wrap them in a single retriever
retriever = Retriever(vector_index, bm25_index)

# Populate once — goes to both indexes automatically
for chunk in chunks:
    retriever.add_document({"content": chunk})

# Query — gets the merged, RRF-ranked result
top_chunks = retriever.search("What happened with INC-2023-Q4-011?", k=3)
for doc, score in top_chunks:
    print(f"{score:.3f}  {doc['content'][:100]}")
```

#### What this buys you in practice

Continuing the earlier example: with semantic search alone, querying *"what happened with INC-2023-Q4-011?"* returned the cybersecurity section (correct) plus a financial analysis section that didn't actually mention the incident (wrong). With the hybrid retriever:

- **Section 10: Cybersecurity Analysis — Incident Response Report** (top match)
- **Section 2: Software Engineering — Project Phoenix Stability Enhancements** (second)
- **Section 5: Legal Developments** (third, but genuinely relevant)

BM25 pulled the sections that literally contain `INC-2023-Q4-011` up to the top; semantic search provided the conceptual context. The financial analysis section, which neither mentions the incident nor is semantically close to the specific query, drops off the list entirely.

#### Extensibility

The `SearchIndex` protocol is the whole point of the architecture: you can add new search methods without touching the `Retriever`. Want a keyword index for exact phrase matching? A graph-based index that walks entity relationships? A domain-specialised index (code search, legal citations, medical terminology)? Implement `add_document()` and `search()` and pass the new class to the `Retriever` constructor:

```python
retriever = Retriever(
    vector_index,
    bm25_index,
    graph_index,      # new — entity relationship walks
    code_index,       # new — AST-aware code search
)
```

No changes to the `Retriever`, no changes to the query code. The RRF merge handles arbitrarily many indexes — the scores just accumulate across however many rankings each document appears in.

> 💡 **This is the same pattern as the tool-use agentic loop.** Wrap a bunch of capabilities behind a consistent interface, let a coordinator orchestrate them. For tools, the coordinator is the loop in `run_conversation`; for retrieval, it's the `Retriever.search()` method. Same shape, different layer.

---

### Contextual Retrieval: Anthropic's Improvement on Standard RAG

Here's a problem standard RAG has that the notes only hint at: **chunks lose context when separated from the document they came from.**

Imagine a chunk from an SEC filing that reads:

> *"The company's revenue grew by 3% over the previous quarter."*

On its own, that chunk is nearly useless to a search system. Which company? Which quarter? You can embed that sentence and you can BM25-index it, but if the query is *"What was ACME Corp's Q2 2023 revenue growth?"*, your retrieval is likely to miss this chunk entirely because the chunk doesn't mention "ACME" or "Q2 2023" — that information lives in the document title, headers, or surrounding paragraphs.

**Contextual Retrieval** is Anthropic's solution: before embedding and indexing, **prepend a short, chunk-specific context note** to each chunk that explains where it fits in the broader document. The chunk above becomes:

> *"This chunk is from an SEC filing on ACME Corp's performance in Q2 2023; the previous quarter's revenue was $314 million. The company's revenue grew by 3% over the previous quarter."*

Now the chunk carries its own context. It embeds better, it BM25-matches better, and retrieval accuracy climbs significantly.

### How to generate the contextual notes

You obviously can't write 50,000 of these by hand. You use Claude to generate them. Anthropic's suggested prompt:

```
<document>
{{WHOLE_DOCUMENT}}
</document>

Here is the chunk we want to situate within the whole document:
<chunk>
{{CHUNK_CONTENT}}
</chunk>

Please give a short succinct context to situate this chunk within the overall
document for the purposes of improving search retrieval of the chunk.
Answer only with the succinct context and nothing else.
```

Run this prompt once per chunk. Typical output is 50–100 tokens. Prepend it to the chunk before you embed or BM25-index it.

### The cost

Left naive, this would be expensive — one API call per chunk, each call including the full document. **Prompt caching makes it cheap.** Cache the document once, then reference the cached version for each chunk's context-generation call. Anthropic's own numbers: **~$1.02 per million document tokens** to generate contextualized chunks this way. For most knowledge bases, that's a one-time cost of a few dollars to a few hundred dollars.

### The results

From Anthropic's own testing across codebases, fiction, ArXiv papers, and science papers:

- **Contextual Embeddings alone:** 35% reduction in top-20 retrieval failure rate (5.7% → 3.7%).
- **Contextual Embeddings + Contextual BM25:** 49% reduction (5.7% → 2.9%).

Those are meaningful numbers — if you're running RAG in production and haven't added contextual retrieval, you're leaving a lot of accuracy on the table.

---

### Reranking: The Final Layer

Initial retrieval often returns more chunks than you want to send to Claude — sometimes hundreds, with varying relevance. **Reranking** is a filtering step that uses a dedicated model to score each chunk's relevance to the specific query, then passes only the top-scoring chunks through.

The pattern:

1. **Initial retrieval** returns a wide net — e.g., top 150 chunks from the embedding/BM25 fusion.
2. **Pass those chunks + the user's query** to a reranking model (Cohere and Voyage both make rerankers).
3. **The reranker scores each chunk** for relevance to *this specific query*.
4. **Keep only the top-K** (e.g., top 20) and pass those to Claude.

Adding reranking on top of Contextual Retrieval pushes the retrieval failure rate down further: **67% reduction overall** (5.7% → 1.9%) in Anthropic's testing.

The trade-off is latency and cost — the reranker is another API call that scores all the candidates in parallel but still adds a step. For most production systems the accuracy win is worth it; for low-latency chat it might not be.

---

### When to Use What

A rough decision tree for knowledge-augmented Claude applications:

| Situation | Approach |
|---|---|
| Corpus fits in context (~500 pages or under) | Just include it all + prompt caching |
| Corpus is too large to fit | Standard RAG (embeddings + BM25 hybrid) |
| Standard RAG is missing relevant chunks | Add **Contextual Retrieval** |
| Still returning too many irrelevant chunks | Add **reranking** as a final filter |
| You need *live web* info, not your own docs | Use the **web search tool** instead |
| Claude should decide what to retrieve when | **Agentic search** (next section) |

> 💡 **Don't reach for RAG by default.** It's a real engineering effort — chunking strategy, embedding infrastructure, a vector store, evaluation. If your corpus fits in the context window, just include it. If it doesn't fit, start with standard RAG, measure your retrieval accuracy, and layer on Contextual Retrieval and reranking if the accuracy isn't good enough.

### Running evals

One habit worth adopting from the start: **evaluate retrieval accuracy, not just generation quality**. It's easy to look at Claude's final answer and judge the whole system by that, but retrieval failures and generation failures look very similar from the outside. A proper eval measures "for a given query, did the pipeline retrieve the chunks that actually contain the answer?" — independent of what Claude does with them afterwards. Without that separation, you won't know which part of the pipeline to fix when answers are wrong.

---

### Agentic Search (Coming Up)

Everything above is a **pipeline**: chunks, embeddings, retrieval, reranking, all orchestrated by your code. The user asks a question, your code retrieves, Claude generates. One pass, deterministic, fast.

**Agentic search** is a different shape. Instead of your pipeline deciding what to retrieve, you expose retrieval *as a tool* — a search function Claude can call — and let Claude decide when and what to search for during the conversation. Claude might search once, read the results, realise it needs to search again with a refined query, read *those* results, and only then answer. Same agentic loop as the Reminder Agent earlier in this document, just with search as the tool.

This approach is more flexible and often more accurate on complex questions — Claude can adapt its retrieval strategy mid-conversation — but it's also more expensive (multiple LLM calls per answer) and less predictable.

Full section coming when the notes land.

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

## Fine-Grained Tool Streaming

*Based on current official Anthropic documentation rather than course notes — this feature has moved from beta to GA and the details are worth getting right.*

By default, when Claude calls a tool with streaming enabled, the tool's input parameters are **buffered and validated as JSON before being sent** to your application in chunks. For small tool inputs this is invisible. For tools that take large string or array parameters — writing a long file, generating a big block of code, producing a multi-page document — it means waiting until the whole parameter is built before you see anything.

**Fine-grained tool streaming** changes that: tool input parameters stream out character-by-character as Claude generates them, without buffering and without JSON validation. You can start displaying, logging, or even processing the output the moment it starts arriving.

### Why use it

The latency win is significant for large-parameter tools. Without fine-grained streaming, a request to write a long poem to a file might show no tool-input activity for 15 seconds while Claude assembles the full `lines_of_text` array, then stream it out in one go. With fine-grained streaming, the same request starts emitting lines almost immediately (3-second first-chunk times are typical). Chunk sizes also tend to be longer and break at more natural boundaries instead of mid-word.

Good fits for fine-grained streaming:

- **File-writing tools** — display or write to disk as Claude produces the content.
- **Code generation** — render code in the UI as it's being written.
- **Long-form content tools** — articles, emails, documents where the bulk of the response is one large string parameter.
- **Any latency-sensitive UX** where buffering kills the experience.

### How to enable it

**On current-generation models** (Claude Opus 4.7, Opus 4.6, Sonnet 4.6, Haiku 4.5), fine-grained tool streaming is **generally available** and requires no beta header or special configuration — just set `stream=True` in your request.

```python
from anthropic import Anthropic

client = Anthropic()

tools = [{
    "name": "make_file",
    "description": "Write text to a file",
    "input_schema": {
        "type": "object",
        "properties": {
            "filename": {"type": "string"},
            "lines_of_text": {
                "type": "array",
                "items": {"type": "string"},
            },
        },
        "required": ["filename", "lines_of_text"],
    },
}]

with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=8192,
    tools=tools,
    messages=[{"role": "user", "content": "Write a long poem and save it to poem.txt."}],
) as stream:
    for event in stream:
        if event.type == "content_block_delta" and event.delta.type == "input_json_delta":
            print(event.delta.partial_json, end="", flush=True)
```

**On older models** (Sonnet 4.5 and earlier), the feature is still gated behind a beta header:

```python
response = client.beta.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=8192,
    tools=tools,
    messages=[...],
    stream=True,
    betas=["fine-grained-tool-streaming-2025-05-14"],
)
```

> ⚠️ **Don't mix these up.** Sending the beta header to Sonnet 4.6 or newer is unnecessary and may cause warnings or compatibility issues with OAuth-authenticated endpoints (e.g. Claude Code-style auth). The migration guide explicitly says to *remove* the header when you move to Sonnet 4.6 or later.

### The events you'll see

A streaming tool use call emits `content_block_start`, a series of `content_block_delta` events carrying the incremental parameter content, and a final `content_block_stop`. The important delta type is **`input_json_delta`**:

```python
# Pseudo-event sequence for make_file(filename="poem.txt", lines_of_text=[...])

content_block_start  →  {"type": "tool_use", "id": "toolu_...", "name": "make_file", "input": {}}
content_block_delta  →  input_json_delta: '{"filename"'
content_block_delta  →  input_json_delta: ': "poem.txt"'
content_block_delta  →  input_json_delta: ', "lines_of_text": ['
content_block_delta  →  input_json_delta: '"Roses are red,"'
content_block_delta  →  input_json_delta: ', "Violets are blue,"'
# ... many more deltas ...
content_block_stop
```

Note that the `content_block_start` event always arrives with `input: {}` (an empty object) as a placeholder. The real input arrives piece by piece via the `input_json_delta` events, which you concatenate to reconstruct the full JSON.

### The trade-off: you may get invalid JSON

This is the important caveat. Without buffering and validation, **there's no guarantee the streamed parameters will concatenate to valid JSON**. Two things can cause problems:

- **Mid-stream `max_tokens` cutoff.** If Claude hits your token cap partway through a parameter, the stream ends with an incomplete string, a dangling array, or a missing closing brace.
- **Model-generated malformed JSON.** Rare, but possible — the usual safety net of JSON validation is turned off.

Your application needs to handle this gracefully. When the stream ends, try to parse the accumulated JSON; if it fails, you have options:

- **Retry** with a higher `max_tokens` if you suspect truncation.
- **Pass the invalid JSON back to Claude** wrapped in a diagnostic object so it can recover. Anthropic suggests a pattern like:

```json
{
  "invalid_json_returned_by_model": "{\"filename\": \"poem.txt\", \"lines_of_text\": [\"Roses are red\","
}
```

That wrapper preserves the malformed payload as data rather than trying to send invalid JSON directly back into the conversation, which would fail.

### When *not* to use it

- **Small-parameter tools.** If all your tool inputs are short strings, enums, or small objects, buffering completes in milliseconds — you gain no meaningful latency and give up JSON validation for nothing.
- **Tools where input correctness is critical.** If the downstream consumer of your tool can't handle a partial or malformed input gracefully (e.g. a database write with no error recovery), the safety of validated JSON is worth more than the latency win.
- **Non-streaming workflows.** Fine-grained streaming only applies when `stream=True`. In the standard request-response flow, it does nothing.

---

## Official Documentation

- **Tool use overview** — https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview
- **How tool use works** — https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works
- **Implement tool use** — https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use
- **Handling stop reasons** — https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons
- **Anthropic-schema tools** (bash, text_editor, computer, memory) — https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview
- **Text editor tool** — https://docs.claude.com/en/docs/agents-and-tools/tool-use/text-editor-tool
- **Web search tool** — https://docs.claude.com/en/docs/agents-and-tools/tool-use/web-search-tool
- **Contextual Retrieval** (Anthropic engineering blog) — https://www.anthropic.com/engineering/contextual-retrieval
- **Contextual embeddings cookbook** — https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide
- **Voyage AI embeddings documentation** — https://docs.voyageai.com/docs/embeddings
- **Fine-grained tool streaming** — https://docs.claude.com/en/docs/agents-and-tools/tool-use/fine-grained-tool-streaming
- **Streaming Messages** — https://platform.claude.com/docs/en/build-with-claude/streaming
- **Advanced tool use** (tool search, programmatic tool calling) — https://www.anthropic.com/engineering/advanced-tool-use
