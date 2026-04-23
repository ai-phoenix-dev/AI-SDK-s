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
- [The Message Lifecycle](#the-message-lifecycle)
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
- **Client features** — sampling, elicitation, logging (the three client primitives)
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
| **Sampling** | Server requests an LLM completion from the client's AI app. Lets server authors access a language model without bundling an LLM SDK. Method: `sampling/complete`. |
| **Elicitation** | Server requests additional information from the user (e.g., confirmation before a destructive action). Method: `elicitation/request`. |
| **Logging** | Server sends log messages to the client for debugging and monitoring. |

There's also one cross-cutting experimental primitive worth knowing about:

- **Tasks (experimental)** — durable execution wrappers for deferred result retrieval on long-running operations like expensive computations, workflow automation, and batch processing.

---

## The Message Lifecycle

MCP is a **stateful protocol**. A typical session follows this sequence:

1. **Initialize** — client sends `initialize` with its capabilities and protocol version. Server responds with its own capabilities. The exchange is capability-based — each side declares what it supports, and both sides respect those boundaries.
2. **Ready notification** — client sends `notifications/initialized` indicating it's ready.
3. **Discovery** — client calls `tools/list`, `resources/list`, `prompts/list` to find out what the server exposes.
4. **Interaction** — client calls `tools/call`, `resources/read`, `prompts/get` as needed.
5. **Notifications** — at any time, server may push updates via JSON-RPC notifications (no response expected). Common example: `notifications/tools/list_changed` when the set of available tools changes. Clients typically respond by re-calling `tools/list`.

The current protocol version is `2025-06-18`. Both sides must negotiate a compatible version during initialization; if they can't, the connection terminates.

**Example: a complete tools flow over JSON-RPC**

Tool discovery request:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/list"
}
```

Tool execution request:

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "weather_current",
    "arguments": {
      "location": "San Francisco",
      "units": "imperial"
    }
  }
}
```

Tool update notification (no response expected):

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/tools/list_changed"
}
```

> 💡 You won't usually write this JSON by hand — the SDKs handle the wire format. But understanding the primitives (`tools/list`, `tools/call`, `resources/read`, `prompts/get`, `notifications/*`) helps when debugging or reading spec documentation.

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
