# 🦜 LangChain Starterpack

> **🏢 AI Phoenix** — Internal Reference Documentation
> Prepared by the AI Phoenix team · 12 June 2026

*A practical overview of LangChain — the open-source LLM application framework — with a focus on using it with Claude. Note: LangChain is a third-party framework, not an Anthropic product. Verify details against the official docs at https://docs.langchain.com.*

---

## Table of Contents

- [🦜 LangChain Starterpack](#-langchain-starterpack)
  - [Table of Contents](#table-of-contents)
  - [🧭 What is LangChain?](#-what-is-langchain)
  - [🧩 Core Concepts](#-core-concepts)
  - [🎯 Use Cases](#-use-cases)
  - [⚖️ The LangChain Ecosystem: Framework vs. Platform](#️-the-langchain-ecosystem-framework-vs-platform)
  - [🔑 How the API Key Actually Works](#-how-the-api-key-actually-works)
  - [💰 Pricing: The Three Cost Layers](#-pricing-the-three-cost-layers)
  - [📜 Open Source \& Licensing](#-open-source--licensing)
  - [🐍 Using LangChain with Claude](#-using-langchain-with-claude)
  - [🤝 LangChain vs. CrewAI](#-langchain-vs-crewai)
  - [💡 Cost Optimization Tips](#-cost-optimization-tips)
  - [⚠️ Common Pitfalls](#️-common-pitfalls)
  - [🧠 The Main Idea](#-the-main-idea)

---

## 🧭 What is LangChain?

LangChain is an open-source framework for building applications on top of large language models. Where the raw Anthropic SDK gives you one well-made door into Claude, LangChain gives you a standard set of building blocks — chat models, prompts, tools, output parsers, agents — that snap together the same way regardless of which model provider sits underneath. Swap `ChatAnthropic` for another provider's chat model and the rest of your pipeline keeps working.

It ships in two first-class languages — **Python** (`langchain`) and **JavaScript/TypeScript** (`langchain` on npm) — which makes it unusual among agent frameworks, most of which are Python-only. It is one of the most widely used LLM frameworks in existence (well over 100k GitHub stars), and version **1.0** (released October 2025) was a major consolidation: the agent story now centres on a single `create_agent` entry point built on the LangGraph runtime, and most of the older chain classes were moved out of the core package.

> The key insight (the same one as for CrewAI): the framework contains **no intelligence of its own**. LangChain is plumbing — it formats prompts, routes messages, parses outputs, and loops over tool calls. Every "thought" is an API call to an actual LLM, like Claude, made with *your* key and billed per token by Anthropic.

---

## 🧩 Core Concepts

The building blocks you will work with constantly:

| Concept | What it is |
|---|---|
| **Chat model** | A provider wrapper (e.g. `ChatAnthropic`) with a uniform `.invoke()` / `.stream()` / `.batch()` interface |
| **Messages** | `SystemMessage`, `HumanMessage`, `AIMessage`, `ToolMessage` — the standard conversation format |
| **Runnables / LCEL** | Composable pipelines using the pipe operator: `prompt \| model \| parser` |
| **Tools** | Plain functions decorated with `@tool`, with schemas auto-generated from type hints |
| **Structured output** | `model.with_structured_output(PydanticModel)` — validated, typed responses |
| **Agent** | `create_agent(model, tools, ...)` — a ready-made tool-calling loop on the LangGraph runtime |
| **LangGraph** | The lower-level graph engine underneath agents — explicit state, branching, persistence |

A typical mental model: use the **chat model directly** for single calls, **LCEL chains** for fixed pipelines, **`create_agent`** when the model should decide which tools to call, and drop down to **LangGraph** only when you need custom control flow (branching, human-in-the-loop, durable state).

---

## 🎯 Use Cases

LangChain earns its keep where an application combines several LLM-adjacent moving parts:

- **Tool-calling agents** — assistants that decide when to search, query a database, or call your own functions
- **RAG (retrieval-augmented generation)** — document loaders, text splitters, vector stores, and retrievers are all standard components
- **Structured extraction pipelines** — schema-validated output chained into downstream code
- **Provider-flexible products** — apps that must support Claude *and* other models behind one interface
- **Stateful conversational apps** — multi-turn memory via LangGraph checkpointers

💡 **The honest rule of thumb:** for a single straightforward call to Claude, the plain Anthropic SDK is simpler, more transparent, and one less dependency (see `../Anthropic/anthropic_sdk_template.py`). LangChain earns its abstraction when you genuinely need composition — tools + retrieval + memory + parsing — or provider portability.

---

## ⚖️ The LangChain Ecosystem: Framework vs. Platform

As with CrewAI, the name covers both free software and paid products, and most pricing confusion comes from mixing them up.

**The framework** — `langchain`, `langchain-core`, the provider packages (`langchain-anthropic`), and `langgraph` — is free, open-source, and runs entirely inside your own application. `pip install langchain langchain-anthropic` gets you everything. No account with LangChain (the company) is ever required.

**LangSmith** is the company's commercial platform: observability/tracing, prompt management, evaluation, and managed agent deployment (the LangGraph Platform). It is genuinely useful for debugging complex chains, but it is optional, and the framework never requires it.

| | Open-source framework | LangSmith platform |
|---|---|---|
| What it is | Python/JS libraries | Hosted tracing, evals, deployment |
| Where code runs | Your machine / your server | Their cloud (or self-hosted enterprise) |
| Who you pay | Only your LLM provider, per token | LangSmith subscription **+** LLM provider per token |
| API key needed | Your `ANTHROPIC_API_KEY` | A `LANGSMITH_API_KEY` *in addition to* your LLM key |
| Account required | None | Yes |

For local development in VS Code, you are entirely in the left column: one key in your `.env`, one bill from Anthropic.

---

## 🔑 How the API Key Actually Works

Nothing is built or hosted on LangChain's servers when you use the framework. The flow is:

```
Your app (running locally, Python or Node)
  └── LangChain library (prompt formatting, routing, loops — also local)
        └── langchain-anthropic calls Anthropic's API with YOUR key
              └── Claude generates the response / tool calls
              └── response returns to LangChain
        └── LangChain parses it, runs your tools, loops as needed
```

`ChatAnthropic` is a thin wrapper over the official `anthropic` SDK — the same `client.messages.create()` mechanism underneath. Set `ANTHROPIC_API_KEY` in your environment (e.g. in a `.env` file) and the wrapper picks it up automatically.

⚠️ One genuine privacy gotcha: if the LangSmith tracing environment variables (`LANGSMITH_TRACING=true` + `LANGSMITH_API_KEY`) are set, your prompts and responses are sent to LangSmith's cloud for tracing. That is opt-in, but it travels with the environment — check your `.env` before assuming everything stays local.

---

## 💰 Pricing: The Three Cost Layers

| Layer | What it costs | Do you need it? |
|---|---|---|
| **1. The framework** | Free, open source (`pip install langchain`) | Yes — this is the plumbing |
| **2. LangSmith** | Free Developer tier (1 seat, limited traces), Plus ~$39/seat/month, Enterprise custom | Optional — tracing, evals, managed deployment |
| **3. LLM API tokens** | Pay-per-token to Anthropic (or another provider) | Yes — **this is your real expense** |

Agents and RAG pipelines are token-hungry: every retrieved document, every tool result, and every loop iteration is re-sent as input tokens. Budget for layer 3, not layer 1.

> ⚠️ LangSmith pricing tiers shift over time and some details only show after account creation. If you ever consider the platform, check https://www.langchain.com/pricing directly.

---

## 📜 Open Source & Licensing

The framework — `langchain`, `langchain-core`, `langgraph`, and the provider packages — is **MIT licensed**. In practice this means:

- Commercial use, modification, and redistribution are all fine, with no obligation to LangChain Inc.
- You can read exactly what prompts the framework assembles and sends to Claude — useful for debugging and for understanding token spend.
- If the company disappeared tomorrow, your code keeps working; you would only lose the optional LangSmith platform.

The business model is **open core**: the framework is MIT, while LangSmith (tracing, evals, prompt hub, managed deployment) is proprietary and paid. The docs occasionally blur this line — if a documented feature asks you to log in or set a `LANGSMITH_API_KEY`, you have wandered onto the platform side.

---

## 🐍 Using LangChain with Claude

Install the core library plus the Anthropic provider package, and put your key in the environment:

```bash
pip install langchain langchain-anthropic
```

```python
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_agent
from langchain_core.tools import tool

# The model — a thin wrapper over the official Anthropic SDK.
# Reads ANTHROPIC_API_KEY from the environment.
model = ChatAnthropic(model="claude-sonnet-4-6", max_tokens=4096)

# A simple direct call:
response = model.invoke("Explain RAG in one paragraph.")
print(response.content)

# A tool the agent can call:
@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    return f"It is sunny and 22°C in {city}."

# LangChain 1.0 agent — one entry point, built on LangGraph:
agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="You are a concise, helpful assistant.",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's the weather in Cape Town?"}]}
)
print(result["messages"][-1].content)
```

The JavaScript equivalent (`npm install langchain @langchain/core @langchain/anthropic`) mirrors this almost line for line — see `./langchain_sdk_template.mjs`. Runnable reference templates for both languages live alongside this guide:

- `./langchain_sdk_template.py` — Python: invoke, streaming, LCEL chains, structured output, tool calling, agents, memory, batch/async, RAG sketch
- `./langchain_sdk_template.mjs` — JavaScript: the same set for Node

Claude model strings are the bare Anthropic IDs (no provider prefix needed on `ChatAnthropic`; use `"anthropic:claude-sonnet-4-6"` only with the provider-agnostic `init_chat_model` / agent string shorthand):

| Model | When to use it |
|---|---|
| `claude-opus-4-8` | Deepest reasoning — planning, synthesis, hard problems |
| `claude-sonnet-4-6` | Best all-rounder — the sensible default |
| `claude-haiku-4-5` | Fastest and cheapest — high-volume, simple steps |

⚠️ Note for newer Opus models: `claude-opus-4-8` (and 4.7) reject the `temperature`/`top_p`/`top_k` sampling parameters entirely — leave them unset if you want to be able to swap models freely.

---

## 🤝 LangChain vs. CrewAI

Both are free, MIT-licensed orchestration layers over your Claude API key, so the choice is about shape, not cost (see `../CrewAi/CrewAI-Starterpack.md`):

| | LangChain | CrewAI |
|---|---|---|
| Mental model | Building blocks you compose (chains, tools, graphs) | A team of role-playing agents (role/goal/backstory) |
| Best at | RAG, structured pipelines, custom agents, provider portability | Quickly standing up multi-agent role workflows |
| Languages | Python **and** JavaScript | Python only |
| Multi-agent | Via LangGraph (explicit, more code, more control) | Built-in (`Crew`, sequential/hierarchical) |
| Lock-in feel | Lower-level, more flexible, steeper learning curve | Higher-level, faster start, more opinionated |

A reasonable heuristic: reach for CrewAI when the job naturally reads as "a researcher hands off to a writer"; reach for LangChain when the job reads as "a pipeline with retrieval, tools, and validated output".

---

## 💡 Cost Optimization Tips

- **Mix models by step.** Use `claude-haiku-4-5` for cheap classification/extraction steps in a chain and reserve `claude-sonnet-4-6` or `claude-opus-4-8` for the reasoning step. Every chain link can take a different model instance.
- **Trim what you retrieve.** In RAG, `k=4` small chunks usually beats `k=10` large ones — retrieved text is billed as input tokens on every call.
- **Cap agent loops.** Tool-calling agents re-send the whole conversation each iteration. Keep tool results short, and keep the tool set small and well-described.
- **Use `.batch()` for bulk work.** It parallelises calls client-side; for very large offline jobs, consider Anthropic's Batches API directly (50% discount) instead of looping LangChain.
- **Turn on tracing when debugging spend.** LangSmith's free tier (or even just `verbose` logging) shows the exact prompts being assembled — the fastest way to spot bloat.

---

## ⚠️ Common Pitfalls

- **Old tutorials teach a dead API.** `LLMChain`, `initialize_agent`, `AgentExecutor`, and `ConversationChain` dominate pre-2025 tutorials and are gone from LangChain 1.0 core (legacy bits live in `langchain-classic`). If a snippet uses them, it is out of date — the modern answers are LCEL pipes and `create_agent`.
- **Version churn.** LangChain has had several breaking reorganisations (0.1 → 0.2 → 0.3 → 1.0). Pin versions in `requirements.txt` / `package.json`, and point coding assistants at https://docs.langchain.com rather than letting them rely on memory.
- **Anthropic has no embeddings API.** For RAG you need a separate embeddings provider — Anthropic recommends Voyage AI (`pip install langchain-voyageai`, needs its own `VOYAGE_API_KEY`). Don't assume your Anthropic key covers embeddings.
- **Abstraction overhead.** Five layers of runnables around one API call makes debugging harder, not easier. If your "chain" is one prompt and one model, use the Anthropic SDK directly.
- **Accidental cloud tracing.** `LANGSMITH_TRACING=true` in a shared `.env` silently ships prompts and outputs to LangSmith's cloud. Know what your environment sets.
- **Underestimating token spend.** The framework is free; the tokens are not. Agents, retries, and fat retrieval contexts multiply API calls compared with a single well-crafted prompt.

---

## 🧠 The Main Idea

LangChain is a free, open-source toolkit that turns your Claude API access into composable applications — chains, tools, agents, and RAG — in Python or JavaScript. The framework runs on your machine, the intelligence comes from Anthropic's API billed per token, and the optional paid layer (LangSmith) only matters if you want hosted tracing, evals, or deployment. Your full local stack is: **open-source LangChain (free) + Anthropic API (pay per token) + your own code.**

---

*Last updated 12 June 2026. Cross-check fast-moving details (version syntax, LangSmith pricing) against https://docs.langchain.com and https://www.langchain.com.*
