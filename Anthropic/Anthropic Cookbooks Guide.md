# Anthropic Cookbooks Guide

*A navigable guide to the official [Anthropic Claude Cookbooks](https://github.com/anthropics/claude-cookbooks) repository. Cross-referenced against the Starterpacks in this project so you can jump straight from a concept to runnable code.*

> 🔗 **Upstream repo:** https://github.com/anthropics/claude-cookbooks
> ⭐ 37.9k stars · 4.2k forks · MIT licensed · ~95% Jupyter notebooks, ~5% Python

---

## Table of Contents

- [What are the Claude Cookbooks?](#what-are-the-claude-cookbooks)
- [How to Use This Guide](#how-to-use-this-guide)
- [Top-Level Folders](#top-level-folders)
- [By Topic](#by-topic)
  - [Capabilities](#capabilities)
  - [Tool Use](#tool-use)
  - [Multimodal](#multimodal)
  - [Extended Thinking](#extended-thinking)
  - [Skills](#skills)
  - [Claude Agent SDK](#claude-agent-sdk)
  - [Managed Agents](#managed-agents)
  - [Agent Patterns](#agent-patterns)
  - [Coding](#coding)
  - [Fine-tuning](#fine-tuning)
  - [Observability](#observability)
  - [Tool Evaluation](#tool-evaluation)
  - [Third-Party Integrations](#third-party-integrations)
  - [Miscellaneous Recipes](#miscellaneous-recipes)
- [Cross-Reference: Cookbooks by Starterpack](#cross-reference-cookbooks-by-starterpack)
- [Getting Started Locally](#getting-started-locally)
- [Related Anthropic Resources](#related-anthropic-resources)

---

## What are the Claude Cookbooks?

The Claude Cookbooks are Anthropic's official collection of runnable Jupyter notebooks that demonstrate how to build with Claude. They cover the full surface area of the API — tool use, vision, extended thinking, RAG, agents, evaluations, fine-tuning — with code you can copy straight into your own projects.

In short: **the Starterpacks in this repo explain *how things work*; the cookbooks show you *how to actually run them*.** Reading a cookbook notebook after reading the matching Starterpack section is often the fastest path from understanding to a working prototype.

The repo is written primarily in Python, but the concepts translate to any language with an Anthropic SDK (TypeScript, Java, Go, Ruby, C#, PHP).

---

## How to Use This Guide

Two ways to navigate:

1. **By topic** — browse the folder structure below. Each folder description includes what's inside and when you'd reach for it.
2. **By Starterpack** — if you're reading a section in one of the Starterpacks and want the matching runnable code, jump to [Cross-Reference: Cookbooks by Starterpack](#cross-reference-cookbooks-by-starterpack).

> 💡 All links point to the `main` branch of the upstream repo. If a notebook has been moved or renamed since this guide was last updated, GitHub usually redirects — but if something 404s, search the repo root for the filename. Anthropic occasionally reorganises the cookbook structure as the repo grows.

---

## Top-Level Folders

A quick overview of what's at the top level of the repo:

| Folder | What's in it |
|---|---|
| [`anthropic_cookbook/`](https://github.com/anthropics/claude-cookbooks/tree/main/anthropic_cookbook) | Core foundational notebooks maintained by Anthropic. |
| [`capabilities/`](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities) | Main capability demos: classification, RAG, summarisation, contextual embeddings. |
| [`claude_agent_sdk/`](https://github.com/anthropics/claude-cookbooks/tree/main/claude_agent_sdk) | Examples using the Claude Agent SDK — build agents with less scaffolding. |
| [`coding/`](https://github.com/anthropics/claude-cookbooks/tree/main/coding) | Code-focused recipes — review, refactoring, debugging, test generation. |
| [`extended_thinking/`](https://github.com/anthropics/claude-cookbooks/tree/main/extended_thinking) | Using extended thinking mode for complex reasoning tasks. |
| [`finetuning/`](https://github.com/anthropics/claude-cookbooks/tree/main/finetuning) | Fine-tuning Claude on your own data. |
| [`managed_agents/`](https://github.com/anthropics/claude-cookbooks/tree/main/managed_agents) | Building with Claude Managed Agents — Anthropic's hosted agent infrastructure. |
| [`misc/`](https://github.com/anthropics/claude-cookbooks/tree/main/misc) | Grab bag: PDF upload, JSON mode, prompt caching, moderation filters, evals. |
| [`multimodal/`](https://github.com/anthropics/claude-cookbooks/tree/main/multimodal) | Vision examples — reading images, charts, forms, PDFs. |
| [`observability/`](https://github.com/anthropics/claude-cookbooks/tree/main/observability) | Logging, tracing, and monitoring Claude-powered applications. |
| [`patterns/agents/`](https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents) | Reference implementations of agent patterns (orchestrator-worker, evaluator-optimiser, etc.). |
| [`skills/`](https://github.com/anthropics/claude-cookbooks/tree/main/skills) | Skills authoring and usage examples. |
| [`third_party/`](https://github.com/anthropics/claude-cookbooks/tree/main/third_party) | Integrations with Pinecone, Voyage AI, Wikipedia, and other external services. |
| [`tool_evaluation/`](https://github.com/anthropics/claude-cookbooks/tree/main/tool_evaluation) | Evaluating and benchmarking tool-using agents. |
| [`tool_use/`](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use) | Tool use / function calling examples — customer service, calculator, SQL. |

---

## By Topic

### Capabilities

📁 [`capabilities/`](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities)

Core capability demos — the foundational "here's how Claude does X" notebooks.

- [**Classification**](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/classification) — Techniques for classifying text and data with Claude. Covers zero-shot, few-shot, and structured classification with JSON output.
- [**Retrieval Augmented Generation**](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/retrieval_augmented_generation) — The canonical RAG notebooks. Chunking, embedding, retrieval, and passing results back to Claude.
- [**Contextual Embeddings Guide**](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities) — The accompanying code for Anthropic's Contextual Retrieval blog post. Shows how to prepend chunk-specific context to improve retrieval accuracy.
- [**Summarisation**](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/summarization) — Long-document summarisation patterns, including map-reduce and hierarchical approaches.

> 🎯 **Pairs with:** [RAG and Agentic Search section](./Claude%20Tool%20Use%20Starterpack.md#rag-and-agentic-search) in the Tool Use Starterpack.

### Tool Use

📁 [`tool_use/`](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use)

Function calling and tool use examples.

- [**Customer Service Agent**](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/customer_service_agent.ipynb) — A full tool-using agent that handles customer queries with multiple backend tools.
- [**Calculator Tool**](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/calculator_tool.ipynb) — A classic "Claude + calculator" example showing why you offload deterministic operations to tools.
- [**SQL Queries**](https://github.com/anthropics/claude-cookbooks/blob/main/misc/how_to_make_sql_queries.ipynb) — Generating and executing SQL against a real database via tool use.

> 🎯 **Pairs with:** The entire [Claude Tool Use Starterpack](./Claude%20Tool%20Use%20Starterpack.md). The Customer Service Agent is a great next read after the Reminder Agent example.

### Multimodal

📁 [`multimodal/`](https://github.com/anthropics/claude-cookbooks/tree/main/multimodal)

Vision input — sending images and visual documents to Claude.

- [**Getting Started with Vision**](https://github.com/anthropics/claude-cookbooks/blob/main/multimodal/getting_started_with_vision.ipynb) — The basics of sending images to Claude.
- [**Best Practices for Vision**](https://github.com/anthropics/claude-cookbooks/blob/main/multimodal/best_practices_for_vision.ipynb) — Image resolution, multi-image prompts, prompt framing for vision tasks.
- [**Interpreting Charts and Graphs**](https://github.com/anthropics/claude-cookbooks/blob/main/multimodal/reading_charts_graphs_powerpoints.ipynb) — Reading data out of visualisations, slide decks, and PowerPoints.
- [**Extracting Content from Forms**](https://github.com/anthropics/claude-cookbooks/blob/main/multimodal/how_to_transcribe_text.ipynb) — OCR-style form and document transcription.
- [**Sub-agents with Haiku + Opus**](https://github.com/anthropics/claude-cookbooks/blob/main/multimodal/using_sub_agents.ipynb) — Using Haiku as a sub-agent to handle vision preprocessing before passing to Opus.

### Extended Thinking

📁 [`extended_thinking/`](https://github.com/anthropics/claude-cookbooks/tree/main/extended_thinking)

Using Claude's extended thinking mode, where the model generates visible reasoning before its final answer. Useful for complex problems where you want to inspect the thought process — math, multi-step planning, tricky edge cases.

### Skills

📁 [`skills/`](https://github.com/anthropics/claude-cookbooks/tree/main/skills)

Authoring and using skills — markdown-based capability packages that teach Claude how to do specific tasks.

> 🎯 **Pairs with:** [Claude Code Skills Starterpack](./Claude%20Code%20Skills%20Starterpack.md) for the conceptual foundation.

### Claude Agent SDK

📁 [`claude_agent_sdk/`](https://github.com/anthropics/claude-cookbooks/tree/main/claude_agent_sdk)

The Claude Agent SDK is a higher-level library that handles much of the agent-loop scaffolding for you. These notebooks show how to build agents with far less boilerplate than a hand-rolled tool loop.

> 🎯 **Pairs with:** [The Tool Runner section](./Claude%20Tool%20Use%20Starterpack.md#the-tool-runner-when-to-stop-writing-the-loop-yourself) in the Tool Use Starterpack, which covers when to stop writing the loop yourself.

### Managed Agents

📁 [`managed_agents/`](https://github.com/anthropics/claude-cookbooks/tree/main/managed_agents)

Claude Managed Agents is Anthropic's hosted agent infrastructure — you define an agent once, Anthropic handles the runtime (sessions, tool execution, persistence). These notebooks show how to build and deploy against it.

### Agent Patterns

📁 [`patterns/agents/`](https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents)

Reference implementations of common agent patterns. Good for learning the architectural shapes that actually work in production:

- **Orchestrator-worker** — one Claude instance delegates subtasks to other Claude instances.
- **Evaluator-optimiser** — one Claude writes, another critiques, iterating toward a better output.
- **Prompt chaining** — breaking a complex task into a sequence of focused prompts.
- **Routing** — classifying input and dispatching to specialised handlers.
- **Parallelisation** — fanning a task out across multiple Claude calls and aggregating results.

These are the canonical patterns from Anthropic's "Building Effective Agents" guidance, implemented in code.

### Coding

📁 [`coding/`](https://github.com/anthropics/claude-cookbooks/tree/main/coding)

Code-focused recipes — Claude as a coding assistant. Code review, refactoring help, debugging workflows, test generation.

### Fine-tuning

📁 [`finetuning/`](https://github.com/anthropics/claude-cookbooks/tree/main/finetuning)

Fine-tuning Claude on your own data. Data preparation, training workflows, and evaluation of fine-tuned models.

### Observability

📁 [`observability/`](https://github.com/anthropics/claude-cookbooks/tree/main/observability)

Production observability patterns — logging API calls, tracing agent runs, monitoring token usage and latency. Essential reading before shipping anything at scale.

### Tool Evaluation

📁 [`tool_evaluation/`](https://github.com/anthropics/claude-cookbooks/tree/main/tool_evaluation)

Evaluating how well a tool-using agent performs. Benchmarks, eval suites, and patterns for measuring tool selection accuracy and end-to-end task success.

### Third-Party Integrations

📁 [`third_party/`](https://github.com/anthropics/claude-cookbooks/tree/main/third_party)

Integrating Claude with external services and libraries.

- [**Vector databases (Pinecone)**](https://github.com/anthropics/claude-cookbooks/blob/main/third_party/Pinecone/rag_using_pinecone.ipynb) — Full RAG pipeline with Pinecone as the vector store.
- [**Wikipedia search**](https://github.com/anthropics/claude-cookbooks/blob/main/third_party/Wikipedia/wikipedia-search-cookbook.ipynb) — Using Wikipedia as a live knowledge source via tool use.
- [**Voyage AI embeddings**](https://github.com/anthropics/claude-cookbooks/blob/main/third_party/VoyageAI/how_to_create_embeddings.md) — Generating embeddings with Voyage (one of Anthropic's recommended embedding providers).

> 🎯 **Pairs with:** [RAG and Agentic Search section](./Claude%20Tool%20Use%20Starterpack.md#rag-and-agentic-search) — these show the actual vector database and embedding code that the Starterpack describes conceptually.

### Miscellaneous Recipes

📁 [`misc/`](https://github.com/anthropics/claude-cookbooks/tree/main/misc)

High-value standalone recipes that don't fit cleanly into the other folders:

- [**PDF upload and summarisation**](https://github.com/anthropics/claude-cookbooks/blob/main/misc/pdf_upload_summarization.ipynb) — Native PDF handling.
- [**Prompt caching**](https://github.com/anthropics/claude-cookbooks/blob/main/misc/prompt_caching.ipynb) — The full prompt caching recipe. Essential for cost-sensitive RAG workflows.
- [**JSON mode**](https://github.com/anthropics/claude-cookbooks/blob/main/misc/how_to_enable_json_mode.ipynb) — Reliable structured JSON output.
- [**Automated evaluations**](https://github.com/anthropics/claude-cookbooks/blob/main/misc/building_evals.ipynb) — Using Claude to evaluate Claude's own outputs. Foundational for any serious eval harness.
- [**Content moderation filter**](https://github.com/anthropics/claude-cookbooks/blob/main/misc/building_moderation_filter.ipynb) — Building a safety/moderation layer.
- [**Illustrated responses**](https://github.com/anthropics/claude-cookbooks/blob/main/misc/illustrated_responses.ipynb) — Combining Claude with Stable Diffusion for text + image output.
- [**Read web pages with Haiku**](https://github.com/anthropics/claude-cookbooks/blob/main/misc/read_web_pages_with_haiku.ipynb) — Fetching and processing live web content with Haiku as a cheap parser.

---

## Cross-Reference: Cookbooks by Starterpack

If you're reading one of the Starterpacks and want the matching runnable code, this table points you to it.

### [Claude API Starterpack](./Claude%20API%20Starterpack.md)

| Starterpack Section | Matching Cookbook |
|---|---|
| Introduction to the Claude API | [anthropic_cookbook/](https://github.com/anthropics/claude-cookbooks/tree/main/anthropic_cookbook) — foundational API notebooks |
| Model comparison | [Best Practices for Vision](https://github.com/anthropics/claude-cookbooks/blob/main/multimodal/best_practices_for_vision.ipynb) covers model choice for multimodal tasks |
| Prompt evaluation | [Automated evaluations](https://github.com/anthropics/claude-cookbooks/blob/main/misc/building_evals.ipynb) |
| Extended thinking | [`extended_thinking/`](https://github.com/anthropics/claude-cookbooks/tree/main/extended_thinking) |
| Structured output | [JSON mode](https://github.com/anthropics/claude-cookbooks/blob/main/misc/how_to_enable_json_mode.ipynb) |

### [Claude Tool Use Starterpack](./Claude%20Tool%20Use%20Starterpack.md)

| Starterpack Section | Matching Cookbook |
|---|---|
| The Agentic Loop | [Customer Service Agent](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/customer_service_agent.ipynb) |
| A Complete Runnable Example: A Reminder Agent | [Calculator Tool](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/calculator_tool.ipynb) — same multi-tool orchestration pattern |
| Web Search Tool | [Read web pages with Haiku](https://github.com/anthropics/claude-cookbooks/blob/main/misc/read_web_pages_with_haiku.ipynb) for manual web fetching; [Wikipedia search](https://github.com/anthropics/claude-cookbooks/blob/main/third_party/Wikipedia/wikipedia-search-cookbook.ipynb) for tool-based search |
| Text Editor Tool | [`coding/`](https://github.com/anthropics/claude-cookbooks/tree/main/coding) folder for code-editing recipes |
| The Tool Runner | [`claude_agent_sdk/`](https://github.com/anthropics/claude-cookbooks/tree/main/claude_agent_sdk) notebooks |
| RAG and Agentic Search | [Retrieval Augmented Generation](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/retrieval_augmented_generation), [Contextual Embeddings](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities), [Pinecone RAG](https://github.com/anthropics/claude-cookbooks/blob/main/third_party/Pinecone/rag_using_pinecone.ipynb), [Voyage embeddings](https://github.com/anthropics/claude-cookbooks/blob/main/third_party/VoyageAI/how_to_create_embeddings.md) |

### [Claude Code Skills Starterpack](./Claude%20Code%20Skills%20Starterpack.md)

| Starterpack Section | Matching Cookbook |
|---|---|
| The SKILL.md File, Creating a Skill | [`skills/`](https://github.com/anthropics/claude-cookbooks/tree/main/skills) |
| Skills and Sub-agents | [Sub-agents notebook](https://github.com/anthropics/claude-cookbooks/blob/main/multimodal/using_sub_agents.ipynb) |

### [Claude Cowork Starterpack](./Claude%20Cowork%20Starterpack.md)

Cowork is a product rather than an API surface, so there's less direct overlap with the cookbooks. The closest matches:

| Starterpack Section | Matching Cookbook |
|---|---|
| Skills (in Cowork) | [`skills/`](https://github.com/anthropics/claude-cookbooks/tree/main/skills) |
| Research and Analysis | [Retrieval Augmented Generation](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/retrieval_augmented_generation), [Summarisation](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/summarization) |

---

## Getting Started Locally

To run any of these notebooks on your own machine:

```bash
# Clone the repo
git clone https://github.com/anthropics/claude-cookbooks.git
cd claude-cookbooks

# Install dependencies (the repo uses uv by default)
uv sync

# Or with pip
pip install -r requirements-dev.txt

# Set your API key
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY

# Launch Jupyter
jupyter notebook
```

**Prerequisites:**

- Python 3.9+
- A Claude API key ([sign up at anthropic.com](https://www.anthropic.com))
- Jupyter (installed by the dependency step above)

> 💡 **For individual notebooks:** you don't actually need to clone the whole repo. Just open the notebook on GitHub, copy the code into a local `.ipynb` or `.py` file, and run it against your API key. The heavier notebooks (RAG with vector databases, fine-tuning) are the ones that benefit most from a full clone.

---

## Related Anthropic Resources

Beyond the cookbooks themselves, these are worth bookmarking:

- [**Anthropic Developer Documentation**](https://docs.claude.com) — the canonical API reference.
- [**Claude API Fundamentals course**](https://github.com/anthropics/courses/tree/master/anthropic_api_fundamentals) — Anthropic's recommended starting point if you're new to the API.
- [**Anthropic Courses repo**](https://github.com/anthropics/courses) — structured courses on prompt engineering, API fundamentals, and tool use.
- [**Prompt Engineering Guide**](https://docs.claude.com/claude/docs/guide-to-anthropics-prompt-engineering-resources) — Anthropic's curated prompt engineering resources.
- [**Anthropic on AWS**](https://github.com/aws-samples/anthropic-on-aws) — examples specifically for running Claude on AWS infrastructure.
- [**Engineering Blog**](https://www.anthropic.com/engineering) — where posts like Contextual Retrieval and Building Effective Agents live.
- [**Anthropic Discord**](https://www.anthropic.com/discord) — community help and discussion.
- [**Support docs**](https://support.anthropic.com) — for account, billing, and product questions.
