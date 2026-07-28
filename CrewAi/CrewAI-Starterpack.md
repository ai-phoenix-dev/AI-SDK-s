# 🤖 CrewAI Starterpack

> **🏢 AI Phoenix** — Internal Reference Documentation
> Prepared by the AI Phoenix team · June 2026

*A practical overview of CrewAI — the open-source multi-agent framework — with a focus on using it with Claude. Note: CrewAI is a third-party framework, not an Anthropic product. Verify details against the official docs at https://docs.crewai.com.*

---

## Table of Contents

- [🤖 CrewAI Starterpack](#-crewai-starterpack)
  - [Table of Contents](#table-of-contents)
  - [🧭 What is CrewAI?](#-what-is-crewai)
  - [🧩 Core Concepts](#-core-concepts)
  - [🎯 Use Cases](#-use-cases)
  - [⚖️ The Two CrewAIs: Framework vs. Platform](#️-the-two-crewais-framework-vs-platform)
  - [🔑 How the API Key Actually Works](#-how-the-api-key-actually-works)
  - [💰 Pricing: The Three Cost Layers](#-pricing-the-three-cost-layers)
  - [📜 Open Source \& Licensing](#-open-source--licensing)
  - [🐍 Using CrewAI with Claude](#-using-crewai-with-claude)
  - [💡 Cost Optimization Tips](#-cost-optimization-tips)
  - [⚠️ Common Pitfalls](#️-common-pitfalls)
  - [🧠 The Main Idea](#-the-main-idea)

---

## 🧭 What is CrewAI?

CrewAI is an open-source Python framework for orchestrating multiple AI agents that work together as a team — a "crew." Instead of one model handling everything in a single prompt, you define several agents, each with a role, a goal, and a backstory that shapes its behavior, then assign them tasks. The framework handles how they collaborate: sequentially handing work down a chain, or hierarchically with a manager agent delegating to workers.

It is Python-native, MIT-licensed, and standalone — notably *not* built on LangChain, which keeps it relatively lightweight. It is one of the most popular agent frameworks on GitHub (roughly 48–52k stars as of early 2026).

> The key insight: the framework contains **no intelligence of its own**. It is a sophisticated loop manager that builds prompts from your agent definitions and sends them to an actual LLM — like Claude — using *your* API key. The "agent" is really a prompt template plus a loop; the brain is rented per token.

---

## 🧩 Core Concepts

The four building blocks you will work with constantly:

| Concept | What it is |
|---|---|
| **Agent** | A worker with a `role`, `goal`, `backstory`, and an assigned LLM + tools |
| **Task** | A unit of work with a `description` and `expected_output`, assigned to an agent |
| **Crew** | The container bundling agents + tasks, with a `process` (sequential or hierarchical) |
| **Flow** | Newer, event-driven orchestration for precise, conditional control between steps |

When a crew runs, CrewAI assembles a prompt for each agent — roughly *"You are a Market Researcher. Your goal is X. Your backstory is Y. Your current task is Z."* — sends it to the LLM, routes the response to the next task or agent, and repeats until the work is done.

---

## 🎯 Use Cases

CrewAI shines where a job naturally decomposes into specialist roles working in sequence or in parallel:

- **Research pipelines** — researcher → analyst → writer chains
- **Content production** — drafting, editing, and fact-checking as separate agents
- **Report generation** — gathering data, synthesizing, and formatting as distinct steps
- **Lead enrichment and market analysis** — multi-step data gathering and evaluation
- **Code review chains** — one agent writes, another critiques

It is a strong fit for technical teams comfortable with Python who are building custom multi-agent systems, and for research groups experimenting with collaborative agents. It is a poor fit for non-technical teams wanting no-code solutions.

💡 **The honest rule of thumb:** for a single straightforward task, one well-prompted Claude call is simpler, faster, and cheaper. CrewAI earns its complexity only when you genuinely need multiple specialized steps with different roles.

---

## ⚖️ The Two CrewAIs: Framework vs. Platform

The name "CrewAI" covers two different things, and most confusion (especially around pricing and API keys) comes from mixing them up.

**The framework** is a free, open-source Python library that runs entirely inside your own application, on your own machine or server. `pip install crewai` gets you the complete orchestration engine. No account, sign-up, or license key with CrewAI is ever required. There is no CrewAI server in the loop.

**The platform** (CrewAI AMP / Enterprise) is an optional, paid, managed cloud product. There you *can* deploy a crew to CrewAI's infrastructure and trigger it from other applications via a hosted API endpoint, with executions counted against your plan. It adds hosting, monitoring dashboards, scheduling, and a no-code builder — aimed at teams who want infrastructure without managing servers.

| | Open-source framework | CrewAI cloud platform |
|---|---|---|
| Where the code runs | Your machine / your server | CrewAI's infrastructure |
| Who you pay | Only your LLM provider, per token | CrewAI subscription **+** LLM provider per token |
| API key needed | Your `ANTHROPIC_API_KEY` | Still your own LLM key — tokens are never bundled |
| How you trigger it | `crew.kickoff()` in your code | Their hosted API endpoint |
| Account required | None | Yes |

For local development in VS Code, you are entirely in the left column: one key in your `.env`, one bill from Anthropic, no CrewAI account required.

---

## 🔑 How the API Key Actually Works

Your agents are **not** built or hosted on CrewAI's platform when you use the framework. The flow is:

```
Your Python app (running locally)
  └── CrewAI library (orchestration logic — also local)
        └── calls Anthropic's API with YOUR key
              └── Claude generates the agent's "thoughts" and outputs
              └── response returns to CrewAI
        └── CrewAI routes it to the next task/agent, repeats
```

Every time an agent needs to "think" — to research, write, or decide whether to delegate — CrewAI calls an actual LLM with your key. Under the hood this is the same `client.messages.create()` mechanism as direct Anthropic API usage; CrewAI just wraps it (via LiteLLM) so you don't write those calls by hand.

⚠️ Even on CrewAI's paid cloud platform you still bring your own LLM API key. CrewAI never sells you Claude tokens — their fee is purely for orchestration infrastructure.

---

## 💰 Pricing: The Three Cost Layers

Sources disagree on "CrewAI pricing" because they describe different layers. There are three:

| Layer | What it costs | Do you need it? |
|---|---|---|
| **1. The framework** | Free, open source (`pip install crewai`) | Yes — this is the engine |
| **2. The managed cloud platform** | Free tier (~50 executions/month), Professional ~$25/month (~100 executions), Enterprise custom (estimated $60k–$120k/year) | Optional — only for hosted deployment, monitoring, no-code builder |
| **3. LLM API tokens** | Pay-per-token to Anthropic (or another provider) | Yes — **this is your real expense** |

Multi-agent setups are token-hungry: every agent inherits context, and delegation multiplies API calls. Budget for layer 3, not layer 1.

> ⚠️ Some published reviews quote different entry prices (e.g. $99/month), partly because pricing has shifted over time and some tiers only show after account creation. If you ever consider the platform, check https://www.crewai.com directly.

---

## 📜 Open Source & Licensing

The core library is fully open source under the **MIT license** — about as permissive as licenses get. In practice this means:

- You can use it commercially, modify it, and ship products built on it without owing CrewAI anything or even telling them.
- Nothing in the library is crippled or trial-limited.
- You can inspect exactly what prompts it builds and sends to Claude — genuinely useful for debugging and understanding token spend.
- If the company disappeared tomorrow, your code keeps working; you would only lose the optional cloud platform.

The business model is **open core**: the framework is MIT, while the commercial layer (no-code builder, hosted deployment, monitoring dashboards, enterprise support) is proprietary and paid.

⚠️ One side effect of open core: the docs occasionally blur the line between "framework feature" and "platform feature." If a documented feature seems to require logging in somewhere, that's the tell you've wandered onto the platform side.

---

## 🐍 Using CrewAI with Claude

CrewAI routes LLM calls through LiteLLM, so you point agents at Claude with a provider-prefixed model string and your `ANTHROPIC_API_KEY` in the environment (e.g. in a `.env` file).

```bash
pip install crewai
```

```python
from crewai import Agent, Task, Crew, LLM

claude = LLM(
    model="anthropic/claude-sonnet-4-6",
    temperature=0.3,
    max_tokens=4096,
)

researcher = Agent(
    role="Market Researcher",
    goal="Find current data on renewable energy adoption in South Africa",
    backstory="An analyst specialising in African energy markets, based in Cape Town.",
    llm=claude,
    verbose=True,
)

writer = Agent(
    role="Report Writer",
    goal="Turn research findings into a concise executive brief",
    backstory="A technical writer who values clarity over jargon.",
    llm=claude,
)

research_task = Task(
    description="Research load-shedding trends and solar uptake in the Western Cape in 2025-2026.",
    expected_output="A bullet list of 5-8 key findings with figures.",
    agent=researcher,
)

writing_task = Task(
    description="Write a 300-word executive brief from the research findings.",
    expected_output="A polished brief in markdown.",
    agent=writer,
    context=[research_task],  # receives the researcher's output
)

crew = Crew(agents=[researcher, writer], tasks=[research_task, writing_task])
result = crew.kickoff()
print(result)
```

Each agent can use a different `LLM` instance, which is the basis of the main cost-optimization pattern below.

---

## 💡 Cost Optimization Tips

- **Mix models by role.** Use `claude-haiku-4-5-20251001` for high-volume worker agents and reserve `claude-sonnet-4-6` or `claude-opus-4-6` for the manager or synthesis agent.
- **Invest in task definitions, not backstories.** Clear, focused `description` and `expected_output` fields are the single most effective cost optimization — far more than elaborate agent personas.
- **Keep crews small.** Every additional agent multiplies context inheritance and API calls. Start with two agents and add only when a step genuinely needs a different specialist.
- **Watch `verbose=True` output.** It shows you the actual prompts and intermediate steps, which is the fastest way to spot wasted tokens.

---

## ⚠️ Common Pitfalls

- **Assuming agents are hosted by CrewAI.** With the framework, everything runs locally — there is no CrewAI server involved and no account needed.
- **Confusing platform pricing with framework cost.** The execution limits ($25/month tiers, etc.) apply only to the optional cloud platform, never to the library.
- **Underestimating token spend.** The framework is free; the tokens are not. Multi-agent chains can consume far more tokens than a single well-crafted prompt.
- **Version drift.** CrewAI moves fast and has had breaking changes between versions (the `LLM` class replaced older patterns; Flows were added relatively recently). Pin your version in `requirements.txt`, and point coding assistants at https://docs.crewai.com rather than letting them rely on memory.
- **Agents hallucinating instead of researching.** An agent without tools can only generate from the model's training data. Give research agents actual tools (web search, file readers) if you need real data.

---

## 🧠 The Main Idea

CrewAI is a free, open-source orchestration layer that turns your Claude API access into a team of role-playing agents. The framework runs on your machine, the intelligence comes from Anthropic's API billed per token, and the optional paid platform only matters if you want managed hosting. Your full local stack is: **open-source CrewAI (free) + Anthropic API (pay per token) + your own code.**

---

*Built from a Q&A session, June 2026. Cross-check fast-moving details (pricing, version syntax) against https://docs.crewai.com and https://www.crewai.com.*
