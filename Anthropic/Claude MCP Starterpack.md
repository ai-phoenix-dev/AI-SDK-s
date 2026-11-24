# Claude MCP Starterpack

Practical notes on the Model Context Protocol (MCP) — what it is, how it works, and how to build MCP servers and clients. Fact-checked against the official MCP specification and Anthropic documentation.

## Table of Contents

- [What MCP Is](#what-mcp-is)
- [The Problem MCP Solves](#the-problem-mcp-solves)
- [Architecture: Hosts, Clients, and Servers](#architecture-hosts-clients-and-servers)
- [Protocol Layers: Data and Transport](#protocol-layers-data-and-transport)
- [The Three Server Primitives](#the-three-server-primitives)
  - [Tools: Model-Controlled](#tools-model-controlled)
  - [Resources: App-Controlled](#resources-app-controlled)
  - [Prompts: User-Controlled](#prompts-user-controlled)
  - [Choosing the Right Primitive](#choosing-the-right-primitive)
- [Client Primitives](#client-primitives)
- [Messages and the Lifecycle](#messages-and-the-lifecycle)
  - [Message Types](#message-types)
  - [The Specification and Schema](#the-specification-and-schema)
  - [The Lifecycle: Two Protocol Eras](#the-lifecycle-two-protocol-eras)
  - [Example JSON-RPC Messages](#example-json-rpc-messages)
- [Building an MCP Server (Python SDK)](#building-an-mcp-server-python-sdk)
  - [Setting Up the Server](#setting-up-the-server)
  - [Defining Tools](#defining-tools)
  - [Defining Resources](#defining-resources)
  - [Defining Prompts](#defining-prompts)
- [Testing with the MCP Inspector](#testing-with-the-mcp-inspector)
- [Building an MCP Client](#building-an-mcp-client)
  - [Client Architecture](#client-architecture)
  - [Listing and Calling Tools](#listing-and-calling-tools)
  - [Reading Resources](#reading-resources)
  - [Listing and Getting Prompts](#listing-and-getting-prompts)
- [End-to-End Flow Example](#end-to-end-flow-example)
- [Advanced Topics](#advanced-topics)
  - [Sampling](#sampling)
  - [Roots](#roots)
  - [Notifications: Logging and Progress](#notifications-logging-and-progress)
  - [Transports: Stdio](#transports-stdio)
  - [Transports: Streamable HTTP](#transports-streamable-http)
- [Common Questions](#common-questions)

---

## What MCP Is

MCP (Model Context Protocol) is an **open-source standard** for connecting AI applications to external systems. It's a communication layer that provides Claude (and other AI assistants like ChatGPT) with context and tools without requiring you to write custom integration code for every external service you want to use.

> 💡 **Mental model:** MCP is like a USB-C port for AI applications. Just as USB-C provides a standardized way to connect electronic devices to different kinds of peripherals, MCP provides a standardized way to connect AI applications to external data sources, tools, and workflows.

MCP lets an AI app connect to:

- **Data sources** — local files, databases, document stores
- **Tools** — search engines, calculators, APIs
- **Workflows** — specialized prompts and multi-step procedures

MCP is broadly supported — Claude (Desktop, Code, API connectors), ChatGPT, Visual Studio Code, Cursor, and many other clients all speak MCP, so servers you build work across the ecosystem.

---

## The Problem MCP Solves

Imagine you're building a chat interface where users can ask Claude about their GitHub data. A user asks *"What open pull requests are there across all my repositories?"* To answer, Claude needs tools to access GitHub's API.

GitHub has **massive** functionality — repositories, pull requests, issues, projects, actions, webhooks, and tons more. Without MCP, you'd need to:

1. Write a tool schema for every GitHub operation you want to support
2. Implement the actual API calls behind each tool
3. Handle authentication, error cases, rate limiting
4. Maintain all that code as GitHub's API evolves

That's an enormous amount of boilerplate for every external service you want Claude to interact with. And you'd repeat that work for every service — Slack, Google Drive, Jira, Linear, etc.

**MCP shifts this burden** by moving tool definitions and execution from your application to dedicated MCP servers. Instead of you authoring all those GitHub tools, an MCP Server for GitHub handles it. Your application connects to the MCP server and instantly has access to everything it exposes.

> 💡 **Who writes MCP servers?** Anyone can. Service providers often maintain official MCP implementations — e.g., Anthropic, GitHub, Sentry, and many others publish first-party MCP servers for their platforms. The community also maintains thousands of third-party servers.

---

## Architecture: Hosts, Clients, and Servers

MCP follows a client-server architecture with **three distinct participants**. Getting the terminology right matters because the docs use these words precisely.

| Participant | What it is |
|---|---|
| **MCP Host** | The AI application itself (e.g., Claude Desktop, Claude Code, VS Code, Cursor) |
| **MCP Client** | A connection manager created by the host — one client per connected MCP server |
| **MCP Server** | A program that provides context, tools, and prompts to clients |

> ⚠️ **Common confusion:** "MCP Client" doesn't mean the user's app. The host **creates** multiple MCP clients internally — one for each MCP server connection. So a single Claude Desktop instance connected to three MCP servers is running three MCP clients simultaneously.

Example: VS Code is acting as an MCP host. When it connects to the Sentry MCP server, the VS Code runtime creates an MCP client that maintains the Sentry connection. When VS Code also connects to a local filesystem MCP server, it creates a second MCP client for that connection. Both clients run inside the same host.

**Local vs remote servers:**

- **Local servers** typically use the stdio transport and run on the same machine as the host. Each local server usually serves a single client.
- **Remote servers** use Streamable HTTP and run on separate infrastructure. A remote server typically serves many clients.

---

## Protocol Layers: Data and Transport

MCP is **transport agnostic** — the same protocol works over different communication channels. The spec defines two layers:

### Data layer

The data layer defines **what gets exchanged**. It's built on **JSON-RPC 2.0** and handles:

- **Lifecycle management** — connection initialization, capability negotiation, termination
- **Server features** — tools, resources, prompts (the three server primitives)
- **Client features** — sampling, elicitation, roots, logging (see [Client Primitives](#client-primitives))
- **Utility features** — notifications, progress tracking

### Transport layer

The transport layer defines **how messages get exchanged**. MCP supports exactly two transport mechanisms:

| Transport | How it works | When to use |
|---|---|---|
| **Stdio** | Standard input/output between local processes on the same machine | Local servers — optimal performance, no network overhead |
| **Streamable HTTP** | HTTP POST for client→server messages, optional Server-Sent Events for streaming | Remote servers — supports bearer tokens, API keys, and OAuth (recommended) |

> 💡 The key insight: transport is abstracted from protocol. The same JSON-RPC 2.0 messages flow over either transport. You can switch between stdio and HTTP without changing your tool definitions.

---

## The Three Server Primitives

Servers can expose three types of things to clients. Each primitive is **controlled by a different part of the application stack** — this is the single most important mental model for designing MCP servers.

### Tools: Model-Controlled

**Claude decides when to call tools.** The model sees the tool schemas during a conversation and autonomously decides to invoke them when they'd help answer a question or complete a task.

- Good for: giving Claude new capabilities it uses autonomously
- Example: *"Calculate the square root of 3 using JavaScript"* — Claude sees a `run_javascript` tool and decides to use it

### Resources: App-Controlled

**Your application code decides when to fetch resource data.** Resources are data sources — similar to GET request handlers in an HTTP server — that your app can read and inject into the conversation context.

- Good for: populating UI elements or adding context to prompts
- Examples:
  - Fetching a list of documents to populate an autocomplete dropdown when the user types `@`
  - Retrieving a document's contents and injecting them into Claude's context before the user's question

> 💡 Think of the "Add from Google Drive" feature in Claude's interface — the app code determines which documents to show and handles injecting their content into the chat. That's resources in action.

### Prompts: User-Controlled

**Users trigger prompts through UI actions** — button clicks, menu selections, slash commands. Prompts are pre-built, high-quality instruction templates that a server author has crafted and tested.

- Good for: specialized workflows users can invoke on demand
- Example: A `/format` slash command that runs a thoroughly-tested markdown reformatting prompt, rather than forcing the user to write prompt instructions themselves

The workflow buttons below Claude's chat input are a good real-world example — each button triggers a prompt that's been carefully engineered for that task.

### Choosing the Right Primitive

| Need | Use |
|---|---|
| Give Claude new capabilities it can invoke autonomously | **Tools** |
| Get data into your app for UI display or context injection | **Resources** |
| Create predefined workflows users can trigger | **Prompts** |

Each serves a different part of the stack: **tools serve the model, resources serve your app, prompts serve your users.**

---

## Client Primitives

It's not just servers exposing things to clients — the protocol works both ways. Servers can request things from clients too:

| Client primitive | What it does |
|---|---|
| **Sampling** | Server requests an LLM completion from the client's AI app. Lets server authors access a language model without bundling an LLM SDK. Method: `sampling/createMessage`. ⚠️ Deprecated as of spec `2026-07-28` — see [Sampling](#sampling). |
| **Elicitation** | Server requests additional information from the user (e.g., confirmation before a destructive action). Method: `elicitation/create`. |
| **Roots** | Server asks the client which directories it should work within. Method: `roots/list`. ⚠️ Deprecated as of spec `2026-07-28` — see [Roots](#roots). |
| **Logging** | Server sends log messages to the client for debugging and monitoring. ⚠️ Deprecated as of spec `2026-07-28` — log to `stderr` for stdio servers, or use OpenTelemetry. |

> ⚠️ **Spec `2026-07-28` deprecated three of these** — Sampling, Roots, and Logging (SEP-2577). Deprecated features stay in the spec for at least twelve months (earliest removal: the first revision on or after 28 July 2027), but new implementations should not adopt them. Elicitation is unaffected.

There's also one cross-cutting experimental primitive worth knowing about:

- **Tasks (experimental)** — durable execution wrappers for deferred result retrieval on long-running operations like expensive computations, workflow automation, and batch processing.

---

## Messages and the Lifecycle

All MCP communication happens through **JSON-RPC 2.0 messages**. Each message type has a specific job: calling a tool, listing resources, reporting progress. For example, when Claude needs a tool, the client sends a **Call Tool Request** (`tools/call`); the server runs the tool and replies with a **Call Tool Result**.

### Message Types

MCP messages fall into two categories:

| Category | Behaviour | Examples |
|---|---|---|
| **Request → Result** | Always paired: send a request, get a result (or an error) back, matched by `id` | `tools/call` → Call Tool Result · `prompts/list` → List Prompts Result · `resources/read` → Read Resource Result · `initialize` → Initialize Result (pre-2026 only) |
| **Notification** | One-way, no `id`, no response expected — they report that something happened | `notifications/progress` (long-running work) · `notifications/message` (log messages) · `notifications/tools/list_changed` (tool set changed) · `notifications/resources/updated` (a resource was modified) |

The spec also organises messages by **who sends them**:

- **Client messages** — requests the client sends to the server (like `tools/call`), plus client notifications (like `notifications/cancelled`).
- **Server messages** — notifications the server sends (progress, logs, list-changed), plus — in older protocol versions — requests the server sends *to the client* (`sampling/createMessage`, `elicitation/create`, `roots/list`).

That last point is the course's key insight: **MCP is bidirectional** — servers can initiate communication too. It matters most when choosing a transport, because Streamable HTTP constrains which messages can flow in which direction. The current spec has formalised that constraint (see below).

### The Specification and Schema

The authoritative list of message types lives in the **specification repository**, [`modelcontextprotocol/modelcontextprotocol`](https://github.com/modelcontextprotocol/modelcontextprotocol), separate from the SDK repositories (Python, TypeScript, etc.) under the same [GitHub organisation](https://github.com/modelcontextprotocol).

- The schema is written in **TypeScript** — not because it runs as TypeScript, but because TypeScript is a clear way to describe data structures. A **JSON Schema** version is generated from it for wider compatibility.
- Each protocol version has its own folder: `schema/<version>/schema.ts` and `schema/<version>/schema.json` (e.g. `schema/2026-07-28/schema.ts`).
- The rendered reference is at `modelcontextprotocol.io/specification/<version>/schema`.

> 💡 When an SDK's behaviour surprises you, check `schema.ts` for the version you're targeting. It's the ground truth for every field name and message shape.

### The Lifecycle: Two Protocol Eras

The protocol changed shape in **`2026-07-28`**. The course (and the Python SDK examples in this guide) teach the earlier, stateful model; the current spec is stateless. You'll meet both in the wild.

**Pre-2026 (`2025-11-25` and earlier) — stateful sessions:**

1. **Initialize** — client sends `initialize` with its capabilities and protocol version; the server responds with its own capabilities. Each side declares what it supports and both respect those boundaries.
2. **Ready notification** — client sends `notifications/initialized`.
3. **Discovery** — client calls `tools/list`, `resources/list`, `prompts/list`.
4. **Interaction** — client calls `tools/call`, `resources/read`, `prompts/get` as needed. The server may send its own requests back mid-call (sampling, elicitation, roots).
5. **Notifications** — at any time the server may push notifications such as `notifications/tools/list_changed`; clients typically respond by re-calling `tools/list`.

If the two sides can't agree a protocol version during initialisation, the connection terminates.

**`2026-07-28` (current) — stateless requests:**

| What changed | Pre-2026 | `2026-07-28` |
|---|---|---|
| **Handshake** | `initialize` + `notifications/initialized` | **Removed.** Every request carries `_meta` with `io.modelcontextprotocol/protocolVersion` and `io.modelcontextprotocol/clientCapabilities`; the server accepts or rejects each request independently. Servers must implement `server/discover`, which clients may call first. |
| **Server → client requests** | Server sends `sampling/createMessage`, `elicitation/create`, `roots/list` as its own requests | **No longer allowed.** The server returns an `InputRequiredResult` to a `tools/call`, `prompts/get`, or `resources/read`; the client fulfils the input requests and **retries** the original call with `inputResponses` (the *multi round-trip request* pattern, MRTR). |
| **Sessions (HTTP)** | `Mcp-Session-Id` header, standalone GET SSE stream, resumable streams | **Removed.** Each request is its own POST; the server replies with JSON or an SSE stream for that request. |
| **List-changed / resource updates** | Pushed any time; `resources/subscribe` | Delivered on a long-lived `subscriptions/listen` stream the client opts into. |
| **Progress / logs** | Any time | Only on the response stream of the request they relate to. Logging itself is deprecated. |
| **Version mismatch** | Connection terminates | Error `-32022` (`UnsupportedProtocolVersionError`) listing the supported versions. |

> ⚠️ **What this means for the course's "bidirectional" point.** Conceptually it still holds — servers still *ask* clients for things. But on the current spec, the server can't open that conversation on its own: it can only ask by **answering** a client request with "I need input first". That removes the transport problem the course warns about, because no transport ever has to carry an unsolicited server request.

### Example JSON-RPC Messages

Tool discovery request:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/list"
}
```

Tool execution request (pre-2026 shape):

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "weather_current",
    "arguments": {
      "location": "Cape Town",
      "units": "metric"
    }
  }
}
```

The same request on `2026-07-28` carries its version and capabilities with it:

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "weather_current",
    "arguments": { "location": "Cape Town", "units": "metric" },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": { "elicitation": {} }
    }
  }
}
```

Tool list changed notification (no `id`, no response expected):

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/tools/list_changed"
}
```

> 💡 You won't usually write this JSON by hand — the SDKs handle the wire format. But knowing the message types (`tools/list`, `tools/call`, `resources/read`, `prompts/get`, `notifications/*`) and which era a server speaks makes debugging and reading the spec far easier.

---

## Building an MCP Server (Python SDK)

The official Python SDK makes server creation straightforward. Instead of writing JSON schemas by hand, you use decorators and Python type hints, and the SDK generates the proper MCP-compatible schemas automatically.

### Setting Up the Server

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")
```

That's the entire server initialization. For illustration, assume our server manages an in-memory document store:

```python
docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures",
    "outlook.pdf": "This document presents the projected future performance of the system",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment"
}
```

### Defining Tools

Tools use the `@mcp.tool` decorator. Type hints and `Field` descriptions become the tool's input schema automatically:

```python
from pydantic import Field

@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]


@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the document's content with a new string."
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, including whitespace."),
    new_str: str = Field(description="The new text to insert in place of the old text.")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
```

Benefits of the decorator-based SDK approach:

- No manual JSON schema writing
- Type hints give automatic validation
- `Field` descriptions help Claude understand each parameter
- Python exceptions integrate naturally as error responses
- Tool registration happens automatically

### Defining Resources

Resources use `@mcp.resource`. They come in two flavors:

**Direct resources** have static URIs that never change — good for parameterless data:

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())
```

**Templated resources** include parameters in the URI. The SDK parses the parameters from the URI and passes them as keyword arguments:

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]
```

The `mime_type` parameter tells clients how to interpret the data:

| MIME type | Use for |
|---|---|
| `application/json` | Structured data (lists, objects) |
| `text/plain` | Plain text documents |
| `application/pdf` | Binary PDFs |

The SDK serializes return values automatically — you return Python objects, the SDK handles JSON encoding.

### Defining Prompts

Prompts use `@mcp.prompt`. The function returns a list of messages that will be sent directly to Claude:

```python
from mcp.server.fastmcp.prompts import base

@mcp.prompt(
    name="format",
    description="Rewrites the contents of the document in Markdown format."
)
def format_document(
    doc_id: str = Field(description="Id of the document to format")
) -> list[base.Message]:
    prompt = f"""
Your goal is to reformat a document to be written with markdown syntax.

The id of the document you need to reformat is:
<document_id>
{doc_id}
</document_id>

Add in headers, bullet points, tables, etc as necessary. Feel free to add in structure.
Use the 'edit_document' tool to edit the document.
"""
    return [base.UserMessage(prompt)]
```

You can return multiple messages (user and assistant) to create more complex conversation flows — useful for few-shot prompt templates.

> 💡 **Why prompts beat free-form user instructions:** Users can already ask Claude to reformat documents directly. But as the MCP server author, you can spend time crafting, testing, and evaluating a prompt that works consistently across edge cases. Users benefit from your prompt engineering expertise without having to become prompt engineers themselves.

---

## Testing with the MCP Inspector

The Python SDK ships with a browser-based inspector that lets you test your server without connecting a full client. Run it with:

```bash
mcp dev mcp_server.py
```

This starts a development server and opens a local URL (typically `http://127.0.0.1:6274`). The inspector UI includes:

- A **Connect** button to initialize the server
- Navigation tabs for **Tools, Resources, Prompts** (and other MCP features)
- Testing panels for each primitive with live input fields and result displays

**Typical workflow:**

1. Click **Connect** — status flips from "Disconnected" to "Connected"
2. Go to Tools → click **List Tools** → select a tool → fill in inputs → **Run Tool**
3. Check the success status and returned data
4. Test multiple tools in sequence — the inspector maintains server state between calls, so edits persist across calls

For templated resources, you'll need to provide parameter values. The inspector shows the exact response structure your client will receive, including the MIME type and serialized data.

> 💡 The inspector is the fastest development loop for MCP work — faster than writing standalone test scripts, faster than connecting a full host app. Iterate on tool implementations, test edge cases, verify state management, and debug issues in real-time.

---

## Building an MCP Client

In real-world projects, you typically build **either** a server **or** a client, not both. Servers expose capabilities; clients consume them. Most developers building apps that integrate with Claude won't need to build clients at all — Claude Desktop, Claude Code, and other hosts already have MCP clients built in.

That said, understanding how clients work clarifies the full protocol picture.

### Client Architecture

A Python MCP client typically has two parts:

- **A custom wrapper class** — handles connection lifecycle and resource cleanup
- **A `ClientSession`** from the MCP SDK — the actual server connection

The session requires careful resource management (proper cleanup of stdio pipes or HTTP connections), so wrapping it in your own class that handles cleanup automatically is idiomatic.

### Listing and Calling Tools

Two core functions handle tool interaction:

```python
from mcp import types

async def list_tools(self) -> list[types.Tool]:
    result = await self.session().list_tools()
    return result.tools

async def call_tool(
    self, tool_name: str, tool_input: dict
) -> types.CallToolResult | None:
    return await self.session().call_tool(tool_name, tool_input)
```

`list_tools` returns the full catalog of tools the server exposes — this is what you'd send to Claude alongside the user's question so Claude knows what's available. `call_tool` executes a specific tool with the arguments Claude requested.

### Reading Resources

```python
import json
from typing import Any
from pydantic import AnyUrl

async def read_resource(self, uri: str) -> Any:
    result = await self.session().read_resource(AnyUrl(uri))
    resource = result.contents[0]

    if isinstance(resource, types.TextResourceContents):
        if resource.mimeType == "application/json":
            return json.loads(resource.text)
    return resource.text
```

The response contains a `contents` list (typically a single resource). MIME-type-aware handling lets you automatically parse JSON while passing plain text through unchanged.

**Typical UX flow:** user types `@` → client calls `list_docs` resource to populate autocomplete → user selects a document → client calls templated `fetch_doc/{doc_id}` resource → client injects the content directly into the prompt before sending to Claude. No tool call required — the resource content becomes part of the initial context.

### Listing and Getting Prompts

```python
async def list_prompts(self) -> list[types.Prompt]:
    result = await self.session().list_prompts()
    return result.prompts

async def get_prompt(self, prompt_name: str, args: dict[str, str]):
    result = await self.session().get_prompt(prompt_name, args)
    return result.messages
```

`get_prompt` is where variable interpolation happens. When the user triggers a `/format` slash command, the client calls `get_prompt("format", {"doc_id": "plan.md"})`, and the server-side prompt function interpolates `doc_id` into its template and returns the ready-to-send messages.

---

## End-to-End Flow Example

Here's what happens when a user asks Claude *"What repositories do I have?"* in a system using MCP:

1. **User query** — user submits question to the host app
2. **Tool discovery** — host needs to know what tools are available
3. **`tools/list` exchange** — host's MCP client sends `tools/list` to the MCP server, receives the tool catalog
4. **Claude request** — host sends user's query + available tools to Claude
5. **Tool use decision** — Claude decides to call `get_repos`
6. **Tool execution request** — host asks the MCP client to run `get_repos`
7. **External API call** — MCP client sends `tools/call` to the MCP server, which calls GitHub's API
8. **Results flow back** — GitHub responds with repo data; it flows back through the MCP server as a `tools/call` response
9. **Tool result to Claude** — host sends the tool result back to Claude
10. **Final response** — Claude formulates an answer using the repository data
11. **User gets answer** — host delivers the response

Many steps, but each component has a clear responsibility. The MCP client abstracts away server communication, the MCP server abstracts away GitHub's API details, and your host app just orchestrates the flow.

---

## Advanced Topics

### Sampling

**Sampling** lets a server use a language model like Claude *through* a connected MCP client. Instead of calling Claude directly, the server asks the client to make the call on its behalf. This shifts the responsibility — and the cost — of text generation from the server to the client.

Normally, requests flow **client → server** (the client calls the server's tools). Sampling reverses that direction for one specific purpose: the **server** sends a request to the **client**, asking it to run an LLM completion.

> 💡 **The library analogy:** you run a research library (the server). A visitor (the client) asks for a report. Your librarians gather the books and notes, but writing the summary needs an expensive professional writer (Claude). You could hire the writer yourself — salary, contract, paperwork, even for visitors you'll never see again. Or you hand the research pile to the visitor and say *"You already know a great writer — could you ask them to summarise this for me?"* They bring the summary back and you finish the report. You still do your part (gathering the research); the visitor arranges and pays for the writing.

> ⚠️ **Deprecated in the current spec.** Sampling is deprecated as of MCP protocol version `2026-07-28` ([SEP-2577](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2577)). It stays in the specification for at least twelve months, but the spec now says new implementations **should not** adopt it, and existing ones **should** migrate to calling LLM provider APIs directly. Learn it for the concept and for working with existing servers — but don't build new servers around it.

#### The problem sampling solves

Imagine an MCP server with a research tool that fetches articles from Wikipedia. Once it has the data, it needs to summarise it into a coherent report. Two options:

| Option | What it involves |
|---|---|
| **Give the server direct access to Claude** | The server needs its own API key, handles authentication, manages costs, and implements all the Claude integration code. Works, but adds significant complexity. |
| **Use sampling** | The server builds a prompt and asks the client *"Could you call Claude for me?"* The client — which already has a connection to Claude — makes the call and returns the result. |

#### How it works

1. Server completes its own work (e.g. fetching Wikipedia articles)
2. Server builds a prompt asking for text generation
3. Server sends a `sampling/createMessage` request to the client
4. Client (ideally after user approval) calls Claude with that prompt
5. Client returns the generated text to the server
6. Server uses the generated text in its tool response

**What changes for the server:**

| | Direct LLM access | Sampling |
|---|---|---|
| API key on server | Required | Not needed |
| Who pays for tokens | Server owner | Client |
| LLM integration code | On server | On client |
| Server complexity | Higher | Lower |

This makes sampling a natural fit for public servers. You don't want a public server running up AI costs for every user.

#### Walkthrough: a complete sampling example

A minimal working pair: a server with a `summarize` tool that uses sampling, and a client that launches it over stdio, handles the sampling request with Claude, and calls the tool.

**`server.py`** — inside the tool, `ctx.session.create_message` asks the client for a generation instead of calling an LLM directly:

```python
from mcp.server.fastmcp import FastMCP, Context
from mcp.types import SamplingMessage, TextContent

mcp = FastMCP(name="Demo Server")


@mcp.tool()
async def summarize(text_to_summarize: str, ctx: Context):
    prompt = f"""
        Please summarise the following text:
        {text_to_summarize}
    """

    result = await ctx.session.create_message(
        messages=[
            SamplingMessage(
                role="user", content=TextContent(type="text", text=prompt)
            )
        ],
        max_tokens=4000,
        system_prompt="You are a helpful research assistant.",
    )

    if result.content.type == "text":
        return result.content.text
    raise ValueError("Sampling failed")


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

**`client.py`** — the `sampling_callback` receives the server's request, converts the MCP messages to Anthropic format, calls Claude, and returns a `CreateMessageResult`:

```python
import asyncio

from anthropic import AsyncAnthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.shared.context import RequestContext
from mcp.types import (
    CreateMessageRequestParams,
    CreateMessageResult,
    SamplingMessage,
    TextContent,
)

anthropic_client = AsyncAnthropic()
MODEL = "claude-sonnet-4-6"

server_params = StdioServerParameters(
    command="uv",
    args=["run", "server.py"],
)


async def chat(
    input_messages: list[SamplingMessage],
    max_tokens: int,
    system: str | None = None,
) -> str:
    # Convert MCP SamplingMessages to Anthropic message dicts (text only)
    messages = [
        {"role": msg.role, "content": msg.content.text}
        for msg in input_messages
        if msg.content.type == "text"
    ]
    extra = {"system": system} if system else {}

    response = await anthropic_client.messages.create(
        model=MODEL,
        messages=messages,
        max_tokens=max_tokens,
        **extra,
    )
    return "".join(block.text for block in response.content if block.type == "text")


async def sampling_callback(
    context: RequestContext, params: CreateMessageRequestParams
) -> CreateMessageResult:
    # Honour the server's requested limits and system prompt
    text = await chat(params.messages, params.maxTokens, params.systemPrompt)

    return CreateMessageResult(
        role="assistant",
        model=MODEL,
        content=TextContent(type="text", text=text),
    )


async def run():
    async with stdio_client(server_params) as (read, write):
        # Passing sampling_callback declares the sampling capability to the server
        async with ClientSession(
            read, write, sampling_callback=sampling_callback
        ) as session:
            await session.initialize()

            result = await session.call_tool(
                name="summarize",
                arguments={"text_to_summarize": "lots of text"},
            )
            print(result.content)


if __name__ == "__main__":
    asyncio.run(run())
```

Run it with `uv run client.py` (with `ANTHROPIC_API_KEY` set). The client launches the server as a subprocess, so you don't start `server.py` yourself.

**What happens when it runs:**

1. `call_tool("summarize", ...)` sends `tools/call` to the server
2. The server's tool builds a prompt and calls `create_message`, which sends `sampling/createMessage` back to the client
3. The client's `sampling_callback` fires, calls Claude, and returns the summary
4. `create_message` resolves on the server, which returns the text as the tool result
5. The client prints the tool result

> ⚠️ **Fixes compared with the course version:**
> - **Model:** the course uses `claude-sonnet-4-0` (an alias for the older Sonnet 4). Use a current model such as `claude-sonnet-4-6`.
> - **Dropped server parameters:** the course's `chat()` ignores `params.systemPrompt` and `params.maxTokens`, so the server's system prompt never reaches Claude and the token limit is always 4000. The spec says the client **must** respect `maxTokens`. The version above passes both through.
> - **Import path:** the course imports `RequestContext` from `mcp.client.session`. That only works because the module happens to import it; the canonical location is `mcp.shared.context`.
> - **Simplified conversion:** the course's separate user/assistant branches and `hasattr` checks are redundant once you filter on `content.type == "text"`. Note that this text-only conversion silently drops image or audio content.

#### Both sides must opt in

Sampling is a **design choice made by whoever builds the server** — usually to avoid holding API keys and paying for AI usage. It only happens if the server's developer writes a `create_message` call inside a tool.

- **Custom-built servers** (Python or TypeScript SDK) are where you'll typically see it — e.g. a Wikipedia research tool where the author wants control over the summarisation prompt.
- **Pre-built servers** (GitHub, Slack, databases, file systems) mostly just fetch or act on data. They only use sampling if their developers built it in.

Even then, it only works if the client supports it too:

| Side | Requirement |
|---|---|
| **Server** | Sends sampling requests (`create_message`) |
| **Client** | Declares the `sampling` capability (in the Python SDK, by passing `sampling_callback`) |

If the client hasn't declared the capability, the server must not send the request. A well-designed server checks first and falls back gracefully:

```python
from mcp.types import ClientCapabilities, SamplingCapability

@mcp.tool()
async def summarize(text_to_summarize: str, ctx: Context):
    if not ctx.session.check_client_capability(
        ClientCapabilities(sampling=SamplingCapability())
    ):
        # Fallback: return the raw text and let the host's model summarise it
        return text_to_summarize
    ...
```

⚠️ **Client support varies widely.** Many popular MCP clients never implemented sampling. Now that the feature is deprecated, support is unlikely to grow, so check the documentation of the client you plan to use.

> 💡 **App-store analogy:** MCP servers are like apps. You can build your own or install someone else's, but a feature like *"ask the user's AI for help"* only exists if the app's creator built it in **and** your phone allows it.

#### What the spec adds beyond the course

The course covers the basic flow. The specification fills in a few details worth knowing:

| Detail | What it means |
|---|---|
| **Client picks the model** | The server can't name a model outright. It sends `modelPreferences` — advisory `hints` (substrings like `"claude-sonnet"`) plus `costPriority`, `speedPriority`, and `intelligencePriority` (0–1). The client makes the final choice and may map hints to another provider. |
| **Human in the loop** | Clients **should** let the user review and edit the prompt before sending, and review the response before it goes back to the server. Users must be able to deny a request. |
| **Client can override** | The client **must** respect `maxTokens`, but **may** modify or ignore `systemPrompt`, `temperature`, `stopSequences`, and `metadata`. |
| **Tools in sampling** | A server can pass `tools` and `toolChoice` (`auto` / `required` / `none`) so the client's LLM can run a tool loop inside a sampling request. Requires the client to declare `sampling.tools`. |
| **`includeContext`** | Values `thisServer` / `allServers` are deprecated — omit the field (defaults to `none`). |

> 💡 **When to use it (on older protocol versions):** sampling is most valuable for publicly accessible servers, where you don't want random users generating unlimited text at your expense. Each client pays for its own AI usage while still benefiting from your server's functionality. For new servers on the current spec, call the provider API directly and handle cost through your own auth and rate limits.

### Roots

**Roots** tell an MCP server which files and folders on the user's machine it should work within. The client supplies a list of directories (as `file://` URIs), and the server uses them to find files and to scope its operations.

> ⚠️ **Deprecated in the current spec.** Like Sampling, Roots is deprecated as of protocol version `2026-07-28` ([SEP-2577](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2577)). It stays in the spec for at least twelve months, but new implementations **should not** adopt it. The recommended migration is to pass directories or files through **tool parameters, resource URIs, or server configuration** instead.

#### The problem roots solve

Imagine a server with a video conversion tool that takes a file path and converts an MP4 to MOV. A user asks Claude to *"convert biking.mp4 to mov format"*, and Claude calls the tool with just the filename. But Claude has no way of searching your whole file system to find where that file lives. The user knows it's in their Movies folder; Claude doesn't.

You could require users to always type full paths, but nobody wants to do that. Roots give Claude a starting point instead.

#### Roots in action

1. User asks to convert a video file
2. Claude calls a `list_roots` tool to see which directories it can access
3. Claude calls a `read_dir` tool on those directories to find the file
4. Once found, Claude calls the conversion tool with the full path

The user just says *"convert biking.mp4"*; the path-finding happens automatically.

The full course demo is in [`MCP Examples/roots`](./MCP%20Examples/roots/). It's a CLI chat app whose server exposes `list_roots`, `read_dir`, and an ffmpeg-backed `convert_video`, with the roots passed on the command line: `uv run main.py <root1> [root2] ...`. That copy includes a fix for a path-traversal bug in the course's `is_path_allowed()`. The course compared paths without resolving them, which is exactly the pitfall described under *Resolve before comparing* below.

> 💡 **Two different "list roots".** The course's `list_roots` and `read_dir` are ordinary **tools the server author writes** so Claude can see the roots. Under the hood, the server gets the roots from the client via the protocol method `roots/list` (server → client — the same reversed direction as sampling). Claude never calls `roots/list` directly.

#### Boundaries — and what roots *don't* do

Roots also scope access. If you only grant your Desktop folder, a well-behaved server won't touch Documents or Downloads, and a request for a file outside the roots returns an error Claude can explain to the user.

⚠️ **Roots are not a security boundary.** The course frames roots as a permission system, but the spec is explicit: roots are *"informational guidance rather than an access-control mechanism. The protocol does not enforce that servers stay within roots."* Servers **should** respect root boundaries, but nothing forces them to. A malicious or buggy server can read anything the process can. Real isolation comes from OS permissions, sandboxing, or only installing servers you trust.

| Side | What the spec requires |
|---|---|
| **Client** | **Must** only expose roots with appropriate permissions, validate root URIs against path traversal, and declare the `roots` capability. **Should** ask the user's consent before exposing roots. |
| **Server** | **Should** check for the `roots` capability before using it, respect root boundaries, and validate every path against the provided roots. |

#### Enforcing roots on the server

The SDK doesn't enforce root restrictions for you, so you implement the check yourself. The usual pattern is an `is_path_allowed()` helper that you call in every tool that touches files, **before** doing the file operation:

```python
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import url2pathname

from mcp.server.fastmcp import Context


def root_to_path(uri) -> Path:
    # file:///C:/Users/... or file:///home/... -> resolved local path
    return Path(url2pathname(urlparse(str(uri)).path)).resolve()


async def is_path_allowed(requested_path: str, ctx: Context) -> bool:
    result = await ctx.session.list_roots()  # sends roots/list to the client
    target = Path(requested_path).resolve()  # collapses ../ and follows symlinks
    return any(target.is_relative_to(root_to_path(r.uri)) for r in result.roots)


@mcp.tool()
async def convert_video(input_path: str, format: str, ctx: Context):
    if not await is_path_allowed(input_path, ctx):
        raise ValueError(f"{input_path} is outside the directories this server can access")
    ...
```

> 💡 **Resolve before comparing.** A plain string `startswith` check is a classic path-traversal bug — `/Users/me/Desktop/../Documents/secret.txt` starts with the Desktop root but isn't inside it. `Path.resolve()` collapses `..` and follows symlinks first, so the comparison is against the real location.

On the client side, you supply roots with a callback, much like sampling:

```python
from pydantic import FileUrl
from mcp.shared.context import RequestContext
from mcp.types import ListRootsResult, Root


async def list_roots_callback(context: RequestContext) -> ListRootsResult:
    return ListRootsResult(roots=[
        Root(uri=FileUrl("file:///Users/me/Movies"), name="Movies"),
        Root(uri=FileUrl("file:///Users/me/Desktop"), name="Desktop"),
    ])

async with ClientSession(read, write, list_roots_callback=list_roots_callback) as session:
    await session.initialize()
```

#### Key benefits

- **User-friendly** — users don't need to type full file paths
- **Focused search** — Claude only looks in approved directories, so file discovery is faster
- **Guardrails** — a cooperating server avoids accidental access to files outside the approved areas
- **Flexible delivery** — expose roots to Claude through tools, or inject them directly into prompts

> 💡 **On the current spec:** get the same effect without roots by taking a base directory in the server's configuration (e.g. a command-line argument or environment variable) or as a tool parameter, and validating paths against it with the same `resolve()` + `is_relative_to()` check.

### Notifications: Logging and Progress

A tool that takes a while — converting a video, crawling a site, running a long query — would otherwise leave the user staring at nothing until the result arrives. **Notifications** let the server send updates to the client *while the tool is still running*. They're one-way JSON-RPC messages: no response expected.

The course demo covers two kinds:

| Notification | Server sends | Client receives | Use for |
|---|---|---|---|
| **Logging** | `notifications/message` | `logging_callback` on the `ClientSession` | Status text and debug output (`info`, `debug`, `warning`, `error`) |
| **Progress** | `notifications/progress` | `progress_callback` on the individual `call_tool` | A progress bar — `progress` out of `total` |

> ⚠️ **Logging is deprecated in the current spec** (`2026-07-28`, SEP-2577), alongside Sampling and Roots. The migration path is to log to `stderr` for stdio servers and use OpenTelemetry for observability. **Progress notifications are not deprecated.** For user-facing status on new servers, prefer progress (which can carry a `message`) over log messages.

#### Walkthrough: logging and progress demo

The full runnable project is in [`MCP Examples/notifications`](./MCP%20Examples/notifications/).

**`server.py`** — the `Context` object gives every tool `ctx.info()` (and `debug`/`warning`/`error`) for log messages and `ctx.report_progress()` for progress:

```python
from mcp.server.fastmcp import FastMCP, Context
import asyncio

mcp = FastMCP(name="Demo Server")


@mcp.tool()
async def add(a: int, b: int, ctx: Context) -> int:
    await ctx.info("Preparing to add...")
    await ctx.report_progress(20, 100)

    await asyncio.sleep(2)  # simulate slow work

    await ctx.info("OK, adding...")
    await ctx.report_progress(80, 100)

    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

**`client.py`** — the logging callback is registered once on the session; the progress callback is passed per tool call:

```python
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import LoggingMessageNotificationParams

server_params = StdioServerParameters(
    command="uv",
    args=["run", "server.py"],
)


async def logging_callback(params: LoggingMessageNotificationParams):
    print(params.data)


async def print_progress_callback(
    progress: float, total: float | None, message: str | None
):
    if total is not None:
        percentage = (progress / total) * 100
        print(f"Progress: {progress}/{total} ({percentage:.1f}%)")
    else:
        print(f"Progress: {progress}")


async def run():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(
            read, write, logging_callback=logging_callback
        ) as session:
            await session.initialize()

            await session.call_tool(
                name="add",
                arguments={"a": 1, "b": 3},
                progress_callback=print_progress_callback,
            )


if __name__ == "__main__":
    asyncio.run(run())
```

**Setup** — the course project is a `uv` project depending on `mcp[cli]>=1.9.3`:

```bash
uv sync
uv run client.py
```

Expected output, with a two-second pause in the middle:

```
Preparing to add...
Progress: 20.0/100.0 (20.0%)
OK, adding...
Progress: 80.0/100.0 (80.0%)
```

#### How it fits together

- **Progress is opt-in per request.** Passing `progress_callback` makes the client SDK attach a `progressToken` to that `tools/call`. The server's `report_progress()` sends updates tagged with that token, so the client knows which call they belong to. Without a token, `report_progress()` silently does nothing.
- **Logging is session-wide.** `ctx.info()` sends `notifications/message` regardless of which call triggered it. The client can also call `session.set_logging_level("warning")` to tell the server to drop anything less severe.
- **`total` is optional.** Use it when you know how much work there is (pages crawled out of 50); omit it for open-ended work, and the client shows a running count instead of a percentage. Progress values must increase with each update.
- **What the client does with them is up to the client.** The demo prints to the terminal; a real host might drive a progress bar or show a status line under the tool call.

> ⚠️ **Never `print()` from a stdio server.** On the stdio transport, `stdout` *is* the JSON-RPC channel — a stray `print()` corrupts the message stream and breaks the connection. Send user-facing updates through `ctx.info()` / `ctx.report_progress()`, and write debug output to `stderr`.

> 💡 **Tidy-up:** the course's `pyproject.toml` also lists `aioconsole`, which neither file uses — you can drop it.

### Transports: Stdio

MCP messages are just JSON — the **transport** is whatever channel carries them. In principle that could be HTTP, WebSockets, or (as the course jokes) JSON written on a postcard. In practice the spec defines exactly **two standard transports**, stdio and Streamable HTTP (see [Transport layer](#transport-layer)); anything else, such as WebSockets, is a *custom* transport, which the spec allows as long as it preserves the JSON-RPC message format.

**Stdio** is the transport you'll use most while developing. The client launches the MCP server as a **subprocess** and talks to it over the process's standard streams:

| Stream | Direction | Carries |
|---|---|---|
| **stdin** | Client → server | Every message the client sends |
| **stdout** | Server → client | Every message the server sends — and *nothing else* |
| **stderr** | Server → anywhere | Free-form logs; clients may capture or ignore them |

- Messages are **newline-delimited JSON-RPC** — one message per line, with no embedded newlines inside a message.
- Client and server **must run on the same machine**. For anything remote, use Streamable HTTP.
- This is why `mcp.run(transport="stdio")` appears in every demo in this guide, and why the clients start the server with `StdioServerParameters(command="uv", args=["run", "server.py"])`.

> ⚠️ **stdout is the protocol channel.** Anything else the server writes there — a stray `print()`, a library banner — corrupts the message stream. Log to stderr instead.

#### Talking to a server from your terminal

Because a stdio server just reads stdin and writes stdout, you can test it without writing a client: run it and paste JSON messages in, one per line. Using the [notifications demo](./MCP%20Examples/notifications/) server:

```bash
uv run server.py
```

Then paste these four lines, one at a time:

```json
{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "terminal", "version": "1.0"}}}
{"jsonrpc": "2.0", "method": "notifications/initialized"}
{"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
{"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "add", "arguments": {"a": 1, "b": 3}}}
```

The server answers `initialize` with its capabilities and the agreed protocol version, sends nothing back for the notification, returns the tool list, and finally returns the `add` result.

> 💡 **Match the protocol version to the SDK.** The notifications demo locks `mcp` 1.9.3, which predates `2025-06-18` — hence `2025-03-26` above. If you send a version the server doesn't support, it replies with the version it *does* support, and a real client would disconnect if it can't use that one.

#### The connection sequence (pre-2026)

On protocol versions up to `2025-11-25`, every connection must open with a three-message handshake before anything else is allowed:

1. **Initialize request** — client → server, with its protocol version and capabilities
2. **Initialize result** — server → client, with its capabilities
3. **Initialized notification** — client → server, no response expected

Only then can the client send `tools/list`, `tools/call`, `prompts/list`, and so on.

#### Four communication scenarios

The course frames every transport around four patterns. On stdio they map onto just two streams:

| Scenario | On stdio |
|---|---|
| Client → server **request** | Client writes to stdin |
| Server → client **response** | Server writes to stdout |
| Server → client **request** | Server writes to stdout |
| Client → server **response** | Client writes to stdin |

Either side can start a conversation at any time, which makes stdio the **ideal baseline**: full two-way communication with no constraints. Other transports — notably HTTP, where the server can't always reach the client — are measured against it.

> ⚠️ **Spec `2026-07-28` changes two things here.** The `initialize` handshake is **removed** — every request now carries its own protocol version and capabilities in `_meta`. And the third and fourth scenarios no longer exist on *any* transport: servers can't send requests to clients, so they ask for input by returning an `InputRequiredResult` instead (see [The Lifecycle: Two Protocol Eras](#the-lifecycle-two-protocol-eras)). The terminal session above uses the pre-2026 handshake, which the course's SDK version speaks.

### Transports: Streamable HTTP

**Streamable HTTP** lets clients connect to **remotely hosted** servers. Unlike stdio, client and server don't share a machine — which is what makes public MCP servers possible.

The catch: a server that works perfectly over stdio locally can **break when deployed over HTTP**, and the usual culprit is two configuration settings.

#### The HTTP communication problem

Plain HTTP is lopsided:

| Direction | Easy? | Why |
|---|---|---|
| Client → server request | ✅ | The server has a known URL |
| Server → client response | ✅ | It's the reply to that request |
| Server → client request | ❌ | The client has no URL the server can call |
| Client → server response (to a server request) | ❌ | There's no open request to attach it to |

Compare that with stdio's [four scenarios](#four-communication-scenarios), where all four are trivial. The messages that suffer are the ones the server *starts*:

- **Server-initiated requests** — `sampling/createMessage` (Create Message), `roots/list` (List Roots), `elicitation/create`
- **Server notifications mid-request** — progress and logging

> 💡 The course also lists the **initialized** and **cancelled** notifications here. Those are sent *client → server*, which plain HTTP handles fine: the client POSTs them and the server answers `202 Accepted`. The real constraint is on traffic flowing the other way.

#### How Streamable HTTP works around it (pre-2026)

On protocol versions up to `2025-11-25`, Streamable HTTP works around HTTP with **Server-Sent Events (SSE)**: an HTTP response the server keeps open and streams messages down, one event at a time. Every client message is a POST to a single endpoint (e.g. `/mcp`); the trick is in what comes back.

**1. Initialisation and the session ID**

1. Client POSTs an **Initialize Request**.
2. Server replies with the **Initialize Result** plus an **`Mcp-Session-Id`** response header.
3. Client POSTs the **Initialized Notification**, carrying that session ID (server answers `202 Accepted`).

From here on, the client **must** include `Mcp-Session-Id` on every request. It's how the server ties separate HTTP requests back to one client: in particular, when the client later POSTs its *response* to a server request, the session ID tells the server which conversation it belongs to.

**2. The primary SSE connection (GET)**

The client then sends a `GET` to the same endpoint. The server answers with a long-lived SSE stream and **leaves it open indefinitely**. Because the client has no URL the server can call, this open response *is* the server's channel to the client: it can push requests and notifications down it at any time.

**3. A tool-specific SSE connection per call (POST)**

When the client POSTs a `tools/call`, the server can reply with a **second SSE stream scoped to that call**. It carries messages about the call and the final **tool result**, then **closes automatically** once the result is sent.

```
Client                                     Server
  │── POST initialize ──────────────────────▶│
  │◀─ InitializeResult + Mcp-Session-Id ─────│
  │── POST notifications/initialized ───────▶│  (202 Accepted)
  │── GET  (SSE) ───────────────────────────▶│  primary stream, stays open
  │◀═ server requests / notifications ═══════│  …at any time
  │── POST tools/call ──────────────────────▶│  tool-specific stream
  │◀═ logging … tool result ═════════════════│  closes after the result
```

**Message routing in the course's demo:**

| Connection | Lifetime | Carried (as observed in the course) |
|---|---|---|
| **Primary SSE** (GET) | Open indefinitely | Server-initiated requests (sampling, roots), **progress notifications** |
| **Tool-specific SSE** (POST response) | Closes after the result | **Logging messages**, the **tool result** |

> 💡 **Routing is an SDK choice, not a spec rule.** The spec lets the server send requests and notifications that *relate to* a call on that call's POST stream, and use the GET stream for everything else. Which one a message actually takes depends on whether the SDK tags it with the originating request. That's why the course sees progress arrive on the primary stream: its SDK version didn't link progress to the tool call. Don't build anything that depends on the split, and in spec `2026-07-28` progress *must* travel on the request's own stream.

**Why this matters for debugging:** if logs show up but progress doesn't (or the other way round), check which stream each message is on. A proxy that buffers or drops the long-lived GET stream silently kills everything routed through it, while tool calls keep working.

#### The two settings that break things

The Python SDK's `FastMCP` exposes two flags. Both default to `False`:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo Server", stateless_http=True, json_response=True)

if __name__ == "__main__":
    mcp.run(transport="streamable-http")  # serves http://localhost:8000/mcp
```

**Why you'd need `stateless_http`: horizontal scaling**

A popular server soon outgrows a single instance, and the usual fix is **horizontal scaling**: several identical instances behind a **load balancer**. That clashes with the pre-2026 connection model, where each client holds **two** connections:

- a **GET SSE** stream, where the server sends its requests (e.g. sampling) to the client, and
- **POST** requests for tool calls and their results.

The load balancer may send these to **different instances**. Suppose a tool call lands on instance A and the tool needs Claude through sampling. Instance A has to send the sampling request down the GET stream, but that stream lives on instance B. And when the client POSTs back the sampling result, it might land on instance C. Now the instances have to coordinate with each other, which is hard.

`stateless_http=True` removes the problem by removing the state:

| With `stateless_http=True` | Consequence |
|---|---|
| **No session IDs** | The server can't tell clients apart or track them between requests |
| **No GET SSE stream** | No server → client requests, so **no sampling** (and no roots or elicitation) |
| **No subscriptions** | Can't notify clients about resource or list changes |
| **No progress reports**\* | Long operations go silent |
| ✅ **No initialisation needed** | Clients can call tools straight away and skip the handshake, so every instance can serve any request |

\* *Strictly, progress tied to a request can still stream back on that POST's own SSE response if `json_response` is off and the SDK routes it there (see [routing](#how-streamable-http-works-around-it-pre-2026)). The course's SDK sent progress over the GET stream, so in its demo progress disappears.*

> 💡 **Alternatives to going stateless (pre-2026):** configure the load balancer for **sticky sessions** keyed on the `Mcp-Session-Id` header, so all of a client's traffic reaches the same instance. Or share session messages between instances through a message bus such as Redis. Both keep full functionality, at the cost of extra infrastructure.

**What `json_response=True` does**

It's simpler: it **turns off streaming for POST responses**. Instead of a series of SSE messages while the tool runs, the client gets only the final result as plain JSON. So there are **no intermediate progress messages, no log statements during execution, only the tool result.**

**Summary:**

| Setting | What it does | What breaks | Why you'd be forced to set it |
|---|---|---|---|
| `stateless_http=True` | No sessions: every request is handled independently, with no `Mcp-Session-Id` | Server → client requests (sampling, roots, elicitation), subscriptions, the GET stream | **Load-balanced** or **serverless** deployments, where consecutive requests may hit different instances |
| `json_response=True` | Replies are a single `application/json` body instead of an SSE stream | Anything sent *during* a request: **progress bars vanish, logging stops**, mid-call server requests fail | Proxies, gateways, or platforms that **buffer or don't support SSE** |

**When to use each:**

| Use `stateless_http=True` when… | Use `json_response=True` when… |
|---|---|
| You need horizontal scaling behind a load balancer | You don't need streaming responses |
| You don't need server → client communication | You prefer simple, non-streaming HTTP responses |
| Your tools don't need sampling | You're integrating with systems that expect plain JSON |
| You want to minimise connection overhead | Something between client and server breaks SSE |

Connect a Python client to it with:

```python
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async with streamablehttp_client("http://localhost:8000/mcp") as (read, write, _):
    async with ClientSession(read, write) as session:
        await session.initialize()
```

> ⚠️ **Test with your production settings.** If your server relies on sampling, roots, progress, or logging, develop with the same `stateless_http` / `json_response` values you'll deploy with — otherwise stdio will hide the breakage until go-live.

**Designing for the constraints:**

- Pick the transport per deployment: stdio for local tools, Streamable HTTP for remote or public servers.
- Make server-initiated features **optional** — check client capabilities and fall back (as in the [sampling fallback](#both-sides-must-opt-in)), rather than failing the whole tool.
- Accept reduced functionality knowingly when the hosting benefits (scale, public access) outweigh it.

#### What spec `2026-07-28` changes

The current spec rebuilt Streamable HTTP around these exact problems — in effect, **stateless is now the only mode**:

- **Sessions, `Mcp-Session-Id`, and the standalone GET stream are removed.** Every request is a self-contained POST carrying its own version and capabilities, so any instance behind a load balancer can serve it. The main reason to need `stateless_http=True` no longer costs anything.
- **Servers never send requests to clients**, so the "client response has nowhere to go" problem disappears: servers ask for input by returning an `InputRequiredResult`, and the client **retries** the original call with the answers.
- **Progress and logs** travel only on the SSE response stream of the request they belong to. That means a plain-JSON response (the `json_response=True` situation) still can't carry progress — that limitation is HTTP's, not MCP's.
- **List-changed and resource-update notifications** move to a client-opened `subscriptions/listen` stream.

See [The Lifecycle: Two Protocol Eras](#the-lifecycle-two-protocol-eras) for the full comparison.

---

## Common Questions

**Isn't MCP just the same as tool use?**

No — they're complementary but distinct. Tool use (function calling) is about *how Claude calls tools*. MCP is about *where tool definitions come from and who implements them*. With tool use alone, you write the tool schemas and execution logic yourself. With MCP, someone else has done that work — you consume pre-built tools from an MCP server.

**How is MCP different from calling APIs directly?**

Calling APIs directly means writing tool schemas and implementation code yourself for every service. MCP provides both — the schemas and the functions are already defined in the server. Your job is integration, not implementation.

**Can a single app use multiple MCP servers?**

Yes — in fact, that's the common case. The host creates one MCP client per server connection. VS Code might simultaneously connect to a filesystem server, a Sentry server, a GitHub server, and a Postgres server, with four active MCP clients running inside the host.

**Do I need to build both a client and a server?**

Usually no. Most apps that integrate with Claude are host apps (or use existing host apps like Claude Desktop), which already have MCP clients built in. You typically just build a server that exposes your service's functionality. Build a client only if you're building a new host app.

**Which SDK should I use?**

The official MCP project maintains SDKs in multiple languages (Python, TypeScript, and others). The Python SDK's `FastMCP` class is the most popular starting point for server development — decorator-based, minimal boilerplate. See the official SDK documentation at `modelcontextprotocol.io/docs/sdk` for current language support.

---
