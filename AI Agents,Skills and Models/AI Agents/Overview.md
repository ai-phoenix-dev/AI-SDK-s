# AI Agents — Overview

| | |
|---|---|
| **Organisation** | AI Phoenix Ltd |
| **Author** | AI Phoenix Learning Team |
| **Last updated** | 3 June 2026 |
| **Status** | Active — expanding |

> This section is the knowledge base for AI agents: what they are, how they work, and how to build custom ones. See the [Glossary](../Glossary.md) for term definitions and [AI-Coding-Tools.md](../AI-Coding-Tools.md) for the tools that implement these agent patterns.

<!-- LICENSE: Apache License 2.0 — see /LICENSE -->
<!-- COPYRIGHT: Copyright 2026 AI Phoenix Ltd (Warrick Dixon) -->
<!--
  ATTRIBUTION: This file has been modified from source material.
  Section 2 "The Five Types of AI Agent" is derived from lecture notes
  in the IBM AI Developer Professional Certificate (Coursera), licensed
  under the Apache License, Version 2.0.
  Section 5 "Agentic AI Frameworks" is derived from the course reading
  "Agentic AI Frameworks" in the same certificate programme.
  Changes made: content restructured into Markdown with tables and
  code blocks; British English spelling applied; original code examples,
  comparison tables, and cross-references added by AI Phoenix Ltd;
  Section 1, 3, 4, and 6 are original work by AI Phoenix Ltd.
  See /NOTICE for full attribution details.
-->

---

## Table of Contents

1. [What Is an AI Agent?](#1-what-is-an-ai-agent)
2. [The Five Types of AI Agent](#2-the-five-types-of-ai-agent)
   - [Simple Reflex Agent](#21-simple-reflex-agent)
   - [Model-Based Reflex Agent](#22-model-based-reflex-agent)
   - [Goal-Based Agent](#23-goal-based-agent)
   - [Utility-Based Agent](#24-utility-based-agent)
   - [Learning Agent](#25-learning-agent)
3. [Quick Comparison](#3-quick-comparison)
4. [Multi-Agent Systems](#4-multi-agent-systems)
5. [Agentic AI Frameworks](#5-agentic-ai-frameworks)
   - [Why Frameworks Matter](#why-frameworks-matter)
   - [Core Responsibilities](#core-responsibilities)
   - [Orchestration-Based Frameworks](#orchestration-based-frameworks)
   - [Autonomous Agent Frameworks](#autonomous-agent-frameworks)
   - [Choosing a Framework](#choosing-a-framework)
6. [Planned Content](#6-planned-content)

---

## 1. What Is an AI Agent?

An AI agent is a system that perceives its environment, makes decisions, and takes actions to achieve a desired outcome. Agents are classified by their level of intelligence, their decision-making process, and how they interact with their surroundings.

Every agent shares the same basic feedback loop:

```
Environment → Sensors → Percepts → Internal Logic → Actuators → Action → Environment
```

| Component | Role |
|---|---|
| **Environment** | The external world the agent is embedded in and reacts to |
| **Sensors** | Mechanisms that observe the environment and produce percepts |
| **Percepts** | The perceived input data from the environment |
| **Internal logic** | The agent's reasoning — rules, model, goals, or learned policy |
| **Actuators** | Mechanisms that execute the agent's chosen action |
| **Action** | The output behaviour that affects the environment |

> 2025 is widely considered the year of the AI agent. New agentic workflows and models are released constantly — but understanding the five fundamental agent types is essential for evaluating what any given system can and cannot actually do.

---

## 2. The Five Types of AI Agent

### 2.1 Simple Reflex Agent

**Core idea: reacts**

The most basic type of AI agent. It follows predefined condition-action rules to respond to the current percept — and nothing else. It has no memory of past states.

**How it works:**

1. Sensors observe the environment and produce a percept.
2. The percept is matched against a set of **if-condition → then-action** rules.
3. The matching rule fires an action via the actuators.
4. That action affects the environment, producing the next percept.

**Classic example — thermostat:**

```
IF temperature < 18°C  →  turn on heating
IF temperature > 22°C  →  turn off heating
```

**Strengths:**
- Fast to execute
- Simple to implement and reason about
- Reliable in well-defined, stable environments

**Limitations:**
- No memory — cannot learn from past mistakes
- Cannot handle novel situations not covered by the predefined rules
- Fails in dynamic or unpredictable environments

---

### 2.2 Model-Based Reflex Agent

**Core idea: remembers**

An evolution of the simple reflex agent. It still uses condition-action rules, but also maintains an **internal model** — a state component that tracks how the world has changed over time and how the agent's own actions affect it.

**How it works:**

1. The agent updates its internal state based on:
   - New percepts from sensors
   - Knowledge of how the world evolves (*how the environment changes*)
   - Knowledge of its own actions (*what my actions do*)
2. Decision making uses this richer internal state rather than raw percepts alone.

**Classic example — robotic vacuum cleaner:**

```
Internal state remembers:
  - Which areas have been cleaned
  - Where obstacles are located
  - Current position

Rule: IF (current area is dirty AND not yet cleaned) → vacuum it

The agent infers the state of areas it cannot currently see.
```

**Strengths:**
- Handles partially observable environments
- Makes more informed decisions by tracking history

**Limitations:**
- Still reactive — does not plan ahead
- Internal model may diverge from reality over time

---

### 2.3 Goal-Based Agent

**Core idea: aims**

Builds on the model-based agent by replacing condition-action rules with **goals** — representations of the desired outcome the agent is trying to achieve. The agent simulates future states to find actions that move it towards its goal.

**How it works:**

1. The agent holds a goal (e.g., reach destination X).
2. Using its internal model, it predicts: *"If I do action A, what will the world look like?"*
3. It selects the action whose predicted outcome best advances the goal.

**Classic example — self-driving car:**

```
Goal: reach destination X

State:    "I am on Main Street"
Predict:  "If I turn left → I head towards the highway"
Ask:      "Does that advance me towards destination X?"
Action:   Turn left (if yes)
```

**Strengths:**
- Flexible — can adapt its route to reach the goal rather than following fixed rules
- Useful in robotics and simulations with clear objectives

**Limitations:**
- Any path that reaches the goal is treated equally — route quality is not considered
- Requires a well-defined goal; ambiguous objectives cause poor performance

---

### 2.4 Utility-Based Agent

**Core idea: evaluates**

Extends the goal-based agent by considering not just *whether* a goal is met, but *how desirable* different outcomes are. Each possible future state is assigned a **utility score** (a happiness or preference value), and the agent selects the action that maximises expected utility.

**How it works:**

1. The agent generates possible future states from available actions.
2. It estimates the **expected utility** of each future state — factoring in duration, cost, risk, resource usage, and other relevant dimensions.
3. It selects the action leading to the highest expected utility.

**Classic example — autonomous drone delivery:**

| Agent type | Goal | Decision |
|---|---|---|
| Goal-based | Deliver package to address X | Any route that gets there |
| Utility-based | Deliver quickly, safely, with minimum energy | Simulates multiple paths; picks the one maximising all three |

```
Utility function:
  U(path) = w1 × speed + w2 × safety_score + w3 × (1 / energy_cost)

Agent picks the path with the highest U(path) value.
```

**Strengths:**
- Makes nuanced trade-offs between competing objectives
- Produces better outcomes when multiple quality dimensions matter

**Limitations:**
- Requires an accurate utility function — poor design leads to poor choices
- Computationally more expensive than simpler agent types

---

### 2.5 Learning Agent

**Core idea: improves**

The most adaptable and powerful agent type. Rather than following hard-coded rules or a fixed utility function, a learning agent **learns from experience** — updating its behaviour based on feedback from the environment over time.

**How it works — four components:**

| Component | Role |
|---|---|
| **Performance element** | Selects actions using the current learned policy |
| **Critic** | Observes outcomes via sensors and compares them against a performance standard, producing a reward signal |
| **Learning element** | Updates the agent's knowledge (its mapping from states to actions) based on the reward from the critic |
| **Problem generator** | Suggests novel actions the agent hasn't yet explored, enabling discovery of better strategies |

**Classic example — AI chess bot:**

```
Performance element:  plays the game using current learned strategies
Critic:               observes the result — win or loss
Learning element:     adjusts strategy based on outcomes across thousands of games
Problem generator:    suggests unexplored opening moves or tactics
```

**Strengths:**
- Adapts to new, unseen situations
- Improves continuously with experience
- Powers modern reinforcement learning and LLM-based agents

**Limitations:**
- Slowest to reach competence — requires substantial data and compute
- Can learn undesirable behaviours if the reward signal is poorly designed
- Less predictable than rule-based agents

---

## 3. Quick Comparison

| Agent type | Core capability | Has memory? | Plans ahead? | Learns? | Example |
|---|---|---|---|---|---|
| **Simple reflex** | Reacts | No | No | No | Thermostat |
| **Model-based reflex** | Remembers | Yes (state) | No | No | Robotic vacuum |
| **Goal-based** | Aims | Yes | Yes (towards goal) | No | Self-driving car navigation |
| **Utility-based** | Evaluates | Yes | Yes (optimises) | No | Drone delivery routing |
| **Learning** | Improves | Yes | Yes | Yes | AI chess bot, LLM agents |

---

## 4. Multi-Agent Systems

In many real-world applications a single agent is insufficient. **Multi-agent systems (MAS)** deploy multiple agents operating in a shared environment, working cooperatively towards a common goal — each handling a specialised sub-task.

As agentic AI continues to evolve — particularly with learning agents making use of advances in generative AI — agents are becoming increasingly capable of handling complex, open-ended use cases. However, a **human in the loop** remains important for oversight, error correction, and handling edge cases that fall outside the agent's training distribution.

```python
# Conceptual multi-agent system
from agents import Agent, orchestrate

researcher  = Agent("research")    # retrieves and summarises context
coder       = Agent("code_gen")    # writes implementation from summary
reviewer    = Agent("review")      # validates code quality and security
deployer    = Agent("deploy")      # manages release pipeline

result = orchestrate(
    [researcher, coder, reviewer, deployer],
    task="Build and deploy a REST API endpoint for user authentication"
)
```

> See [`../AI-Development-Cheat-Sheet.md`](../AI-Development-Cheat-Sheet.md) for more multi-agent code examples.

---

## 5. Agentic AI Frameworks

Agentic AI systems go beyond simple text generation — they analyse context, make decisions, call tools, and adapt their behaviour based on outcomes. Supporting this requires more than a language model alone. Agentic frameworks provide the structure needed to manage decision-making, memory, and execution.

Without a framework, agent behaviour becomes difficult to control and scale. Frameworks define clear patterns for planning tasks, handling intermediate results, and responding to success or failure — making agent-based systems easier to build, test, and maintain.

### Why Frameworks Matter

AI agents differ from traditional AI systems because they are designed to **take action** rather than simply generate responses. An agent may analyse information, decide on a sequence of steps, call external tools, and adjust its approach based on results.

Frameworks address three core challenges:

| Challenge | How frameworks help |
|---|---|
| Planning | Define how goals are broken into discrete tasks and how reasoning steps are organised |
| Context management | Allow agents to retain relevant information across multiple interactions rather than treating each request in isolation |
| Tool integration | Standardise how tools (APIs, databases, files, external services) are registered, accessed, and monitored |

This consistency improves transparency and allows developers to trace and debug agent actions more effectively.

---

### Core Responsibilities

Every agentic framework — regardless of type — must address the following:

- **Goal decomposition** — breaking a high-level objective into executable sub-tasks
- **Reasoning organisation** — structuring the sequence of inference steps
- **Action selection** — choosing the appropriate tool or response at each step
- **Context retention** — maintaining relevant state across a multi-step interaction
- **Tool management** — registering, calling, and monitoring external tools reliably

---

### Orchestration-Based Frameworks

Orchestration-based frameworks take a structured approach — workflows and decision paths are explicitly defined by the developer, giving predictable, traceable behaviour.

#### LangChain

LangChain is widely used to connect language models with tools, memory, and retrieval systems. It allows developers to design agent workflows that gather relevant information, reason over inputs, and perform actions in a controlled sequence.

| Attribute | Detail |
|---|---|
| Primary strength | Connecting LLMs with tools, memory, and RAG pipelines |
| Common use case | Domain-specific agents working with private or proprietary data |
| Integration | Works with OpenAI, Anthropic, Google, Hugging Face, and vector databases |
| Best suited for | Predictable workflows requiring integration with existing systems |

```python
# LangChain agent with a tool — simplified example
from langchain.agents import initialize_agent, load_tools
from langchain.llms import OpenAI

llm = OpenAI(temperature=0)
tools = load_tools(["serpapi", "llm-math"], llm=llm)

agent = initialize_agent(tools, llm, agent="zero-shot-react-description")
agent.run("What is the square root of the current S&P 500 index value?")
# Agent: searches for S&P 500 value → passes to calculator → returns answer
```

#### N8N

N8N takes a **workflow automation** approach to agentic AI. Developers visually define triggers, actions, and integrations across services. When combined with language models, N8N supports agents that automate operational tasks.

| Attribute | Detail |
|---|---|
| Primary strength | Visual workflow builder with broad service integrations |
| Common use cases | Document summarisation, ticket routing, system coordination |
| Interface | Low-code / no-code canvas with API integration nodes |
| Best suited for | Operational automation workflows with clear trigger-action patterns |

---

### Autonomous Agent Frameworks

Autonomous frameworks emphasise independence — agents determine for themselves how to achieve a goal, with minimal upfront workflow definition.

#### Auto-GPT

Auto-GPT introduced **goal-driven autonomous agents** that decompose objectives into smaller tasks, execute them, and refine their approach based on outcomes — operating with minimal human input.

| Attribute | Detail |
|---|---|
| Primary strength | Goal decomposition and iterative self-correction |
| Architecture | Sets a goal → generates sub-tasks → executes → evaluates → repeats |
| Key lesson | Demonstrates autonomous capability but also the need for safeguards to manage unpredictable behaviour |
| Best suited for | Exploratory tasks where the solution path is not predefined |

```python
# Auto-GPT-style goal decomposition (conceptual)
agent = AutoAgent(goal="Research and summarise the top 5 open-source vector databases")

# Agent autonomously:
# 1. Searches the web for vector database options
# 2. Opens and reads documentation pages
# 3. Compares features across sources
# 4. Writes a structured summary
# 5. Evaluates its own output against the original goal
```

#### CrewAI

CrewAI focuses on **multi-agent collaboration**. Multiple agents are assigned specific roles — planner, researcher, validator — and work together to complete complex tasks.

| Attribute | Detail |
|---|---|
| Primary strength | Structured role-based multi-agent coordination |
| Architecture | Crew of specialised agents → each handles a sub-domain → outputs are passed between agents |
| Key benefit | Improves structure and control in multi-step problem solving compared to a single autonomous agent |
| Best suited for | Complex tasks requiring specialised expertise at different stages |

```python
from crewai import Agent, Task, Crew

researcher = Agent(
    role="Research Analyst",
    goal="Find accurate information about vector databases",
    backstory="Expert in AI infrastructure research"
)

writer = Agent(
    role="Technical Writer",
    goal="Produce a clear comparison document",
    backstory="Skilled at turning research into readable documentation"
)

task1 = Task(description="Research the top 5 open-source vector databases", agent=researcher)
task2 = Task(description="Write a comparison document from the research", agent=writer)

crew = Crew(agents=[researcher, writer], tasks=[task1, task2])
result = crew.kickoff()
```

---

### Choosing a Framework

| Requirement | Recommended approach |
|---|---|
| Predictable, auditable workflows | Orchestration-based (LangChain, N8N) |
| Exploratory or adaptive tasks | Autonomous (Auto-GPT) |
| Complex multi-step tasks needing specialised roles | Multi-agent collaboration (CrewAI) |
| Balance of control and flexibility | Combine both — orchestration for known steps, autonomous for open-ended sub-tasks |
| Integration with existing enterprise systems | N8N or LangChain |

> Many real-world solutions combine orchestration and autonomous approaches — using a structured outer workflow with autonomous inner agents for sub-tasks that require exploration or adaptation.

---

## 6. Planned Content

The following topics are queued for future expansion in this section:

- Agent architectures: ReAct, Plan-and-Execute, and multi-agent orchestration patterns
- Claude Code subagents — `.md` definition format, frontmatter fields, scoping
- Custom agent templates and examples
- Additional provider-specific frameworks: Anthropic Agents SDK, OpenAI Assistants, Google Gemini agents
- Agent evaluation and safety considerations
