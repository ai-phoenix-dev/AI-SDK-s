# Claude Agents and Workflows Starterpack

*A practical reference for building multi-step systems with Claude. Built from course notes and fact-checked against Anthropic's official documentation.*

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [Workflows vs. Agents](#workflows-vs-agents)
- [The Building Block: Augmented LLMs](#the-building-block-augmented-llms)
- [Workflow Pattern 1 — Prompt Chaining](#workflow-pattern-1--prompt-chaining)
- [Workflow Pattern 2 — Routing](#workflow-pattern-2--routing)
- [Workflow Pattern 3 — Parallelization](#workflow-pattern-3--parallelization)
- [Workflow Pattern 4 — Orchestrator-Workers](#workflow-pattern-4--orchestrator-workers)
- [Workflow Pattern 5 — Evaluator-Optimizer](#workflow-pattern-5--evaluator-optimizer)
- [Autonomous Agents](#autonomous-agents)
- [Choosing the Right Approach](#choosing-the-right-approach)
- [Practical Example: Image to CAD Workflow](#practical-example-image-to-cad-workflow)
- [Implementation Tips](#implementation-tips)
- [Source Documentation](#source-documentation)

---

## Why This Matters

Most Claude applications start as a single prompt and a single response. That works surprisingly well — and Anthropic's consistent advice is to stay there as long as it does. But some tasks genuinely require multiple steps, multiple perspectives, or iterative refinement. When you hit that wall, you need a strategy for orchestrating multiple Claude calls into a coherent system.

Anthropic categorises these strategies into two buckets: **workflows** (predetermined sequences of steps) and **agents** (goal-directed systems where Claude decides the steps). Both are built from the same primitive — an LLM call with tools, retrieval, and memory — but they differ in who controls the flow: your code, or Claude.

The key insight from Anthropic's guidance is to resist reaching for complexity too early. Start with a single optimised prompt. Add retrieval or tools if needed. Only escalate to multi-step workflows or agents when simpler approaches demonstrably fall short.

---

## Workflows vs. Agents

The distinction is about control and predictability.

**Workflows** are a series of Claude calls orchestrated by your code through a predetermined sequence of steps. You know in advance what the steps are, what order they run in, and how data flows between them. Your application code controls the logic — Claude handles the intelligence within each step, but the overall structure is fixed.

**Agents** give Claude a goal and a set of tools, then let Claude decide how to achieve the goal. The model controls the flow: it plans what to do, picks which tools to call, interprets the results, and decides whether to continue or stop. You provide the objective and the capabilities; Claude provides the strategy.

The decision comes down to how well you understand the task ahead of time:

| | Workflows | Agents |
|---|---|---|
| **Control** | Your code orchestrates every step | Claude decides the steps |
| **Predictability** | High — same input, same flow | Lower — the path may vary per input |
| **Best for** | Well-defined tasks with clear steps | Open-ended tasks where the path isn't known upfront |
| **Tradeoff** | Less flexible, more reliable | More flexible, harder to debug |
| **Example** | Process an image → describe it → model it → grade the result | "Research this topic and write a report using whatever sources you find" |

Use workflows when you can picture the exact flow Claude should follow, or when your application's UX constrains users to a specific set of tasks. Use agents when you cannot predict the exact steps needed, or when the task requires dynamic decision-making based on intermediate results.

---

## The Building Block: Augmented LLMs

Every workflow and every agent is composed of the same fundamental unit: a single Claude call enhanced with capabilities beyond basic text generation. Anthropic refers to this as the **augmented LLM** — a model that can actively use retrieval, tools, and memory rather than just generating text from a static prompt.

In practice, an augmented LLM call means Claude can generate its own search queries, select appropriate tools from those you provide, determine what information to retain across calls, and take actions in external systems. The Model Context Protocol (MCP) standardises how these augmentations connect, so a single integration pattern works across a growing ecosystem of tools and data sources.

Before building a multi-step system, make sure you have optimised this building block. A well-crafted single call with good retrieval and appropriate tools often outperforms a hastily built multi-step pipeline, at lower latency and cost.

---

## Workflow Pattern 1 — Prompt Chaining

Prompt chaining decomposes a task into a fixed sequence of steps, where each Claude call processes the output of the previous one. Your code manages the handoff between steps — deciding when to move forward, what data to pass along, and optionally inserting programmatic checks (called "gates") between steps.

### When to use it

Prompt chaining fits tasks that decompose cleanly into subtasks where each step is simpler than the whole. The goal is to trade latency for accuracy: each individual Claude call handles an easier job, producing more reliable results than a single call trying to do everything at once.

### Examples

- Generating a document outline, validating it meets certain criteria, then writing the full document from the approved outline.
- Producing marketing copy in one language, then translating it as a separate step.
- Extracting structured data from a document, then performing analysis on that extracted data.
- An automated social media pipeline: find trending topics → select the most interesting one → research it → write a short-form video script → generate the video with an AI avatar → post. Only some steps use Claude; the rest are conventional code. That mix of LLM and non-LLM steps between each stage is one of chaining's strengths.

### The long-prompt problem

Chaining becomes especially valuable when you hit a pattern that trips up many developers: the **long prompt with many constraints**. Suppose you ask Claude to write a technical article and specify that it should avoid mentioning it was written by an AI, not use emojis, skip clichéd language, and maintain a professional tone. Even with all of these constraints clearly stated, Claude may still violate one or two of them — the more constraints you stack into a single prompt, the more likely some will be dropped.

This is not a bug — it is a known limitation of how LLMs handle competing requirements. When Claude is simultaneously generating content *and* tracking a long list of stylistic constraints, some constraints lose priority. The harder the generation task, the more likely the constraints are to slip.

**The chaining fix:** split generation from revision. Step one asks Claude to produce the content, accepting that the output may not perfectly follow every rule. Step two feeds that draft back to Claude with a focused revision prompt that does nothing except enforce the constraints.

```python
from anthropic import Anthropic

client = Anthropic()

# Step 1: Generate the content (constraints stated but may not all be followed)
draft_response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=4096,
    messages=[{
        "role": "user",
        "content": f"""Write a technical article about {topic}.

Requirements:
- Do not mention that this was written by an AI
- Do not use emojis
- Avoid clichéd or overly casual language
- Write in a professional, technical tone"""
    }],
)
draft = draft_response.content[0].text

# Step 2: Revise with focused constraint enforcement
revised_response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=4096,
    messages=[{
        "role": "user",
        "content": f"""Revise the article below. Follow these steps:

1. Identify any place where the text reveals the author is an AI and remove it.
2. Find and remove all emojis.
3. Locate any clichéd or overly casual phrasing and replace it with language
   a technical writer would use.
4. Return the revised article in full.

Article:
{draft}"""
    }],
)
final_article = revised_response.content[0].text
```

This works because the revision call has one job: find and fix violations. It is not also trying to produce coherent prose from scratch. Each Claude call does one thing well instead of two things adequately.

> 💡 **The generate-then-revise pattern is one of the most practical uses of chaining.** Whenever you find yourself adding more and more constraints to a prompt and Claude keeps missing some of them, stop fighting the single prompt and split into two steps. It almost always produces better results.

### Implementation sketch: outline → gate → write

A more structured example with an explicit gate between steps:

```python
from anthropic import Anthropic

client = Anthropic()

# Step 1: Generate an outline
outline_response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{
        "role": "user",
        "content": f"Create a detailed outline for a blog post about {topic}. Return only the outline."
    }],
)
outline = outline_response.content[0].text

# Gate: programmatic check
if outline.count("##") < 3:
    raise ValueError("Outline has fewer than 3 sections — regenerate.")

# Step 2: Write the full post from the outline
post_response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=4096,
    messages=[{
        "role": "user",
        "content": f"Write a complete blog post following this outline exactly:\n\n{outline}"
    }],
)
final_post = post_response.content[0].text
```

The gate between steps is the key design element. It can be a simple programmatic check (as above), a call to another model, or a human review step. Gates prevent errors from cascading through the chain.

---

## Workflow Pattern 2 — Routing

Routing classifies an incoming request and directs it to a specialised handler. An initial Claude call (or a traditional classifier) examines the input and decides which downstream path to take. Each path can have its own prompt, model, and tool configuration optimised for that specific category of work.

### When to use it

Routing works well when your system handles multiple distinct categories of input that benefit from different treatment. Without routing, optimising your prompt for one category can hurt performance on others. With routing, each category gets a prompt tailored to its needs.

### Examples

- Sending simple customer questions to Claude Haiku for speed and cost savings, while routing complex technical issues to Claude Sonnet or Opus for depth.
- Directing coding questions, writing tasks, and data analysis requests to different system prompts and tool configurations.
- Triaging support tickets by urgency or department before processing them.

### Implementation sketch

```python
from anthropic import Anthropic

client = Anthropic()

def classify_query(query: str) -> str:
    """Route the query to the appropriate handler."""
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",  # Fast, cheap classifier
        max_tokens=50,
        messages=[{
            "role": "user",
            "content": f"""Classify this query into exactly one category:
- simple_factual
- technical_coding
- creative_writing
- data_analysis

Query: {query}

Respond with only the category name."""
        }],
    )
    return response.content[0].text.strip()

def handle_query(query: str) -> str:
    category = classify_query(query)

    # Each category gets its own model and prompt
    configs = {
        "simple_factual": {
            "model": "claude-haiku-4-5-20251001",
            "system": "Answer factual questions concisely and accurately.",
        },
        "technical_coding": {
            "model": "claude-sonnet-4-6",
            "system": "You are an expert programmer. Provide working code with explanations.",
        },
        "creative_writing": {
            "model": "claude-sonnet-4-6",
            "system": "You are a skilled writer. Focus on craft, voice, and engagement.",
        },
        "data_analysis": {
            "model": "claude-sonnet-4-6",
            "system": "You are a data analyst. Be precise with numbers and methodology.",
        },
    }
    config = configs.get(category, configs["simple_factual"])

    response = client.messages.create(
        model=config["model"],
        max_tokens=2048,
        system=config["system"],
        messages=[{"role": "user", "content": query}],
    )
    return response.content[0].text
```

The classification step can also be a traditional ML model or a rule-based system — it does not have to be an LLM call. Use whichever approach gives reliable categorisation for your use case.

### Concrete example: content-genre routing

The implementation sketch above routes by model and system prompt — a lightweight configuration change per category. But routing becomes even more powerful when each category gets a fundamentally different **prompt template** with its own creative direction, structure, and constraints.

Consider a social media tool that generates video scripts. A user enters a topic like "Python functions" or "surfing in Muizenberg," and the system needs to produce very different scripts depending on the content genre. An educational topic needs clear explanations and definitions; an entertainment topic needs energy, visuals, and cultural relevance. A generic prompt cannot do both well.

The approach: define specialised prompt templates for each genre, then use a classification call to pick the right one.

```python
from anthropic import Anthropic

client = Anthropic()

# Each genre gets a rich, specialised prompt template
GENRE_TEMPLATES = {
    "educational": (
        "Develop a clear, engaging script that transforms complex information into "
        "digestible insights. Use relatable examples and thought-provoking questions. "
        "Structure: hook → concept explanation → concrete example → takeaway."
    ),
    "entertainment": (
        "Write a high-energy script with culturally relevant references and trendy "
        "language. Focus on visual appeal and pacing. "
        "Structure: attention-grabbing opening → escalating moments → memorable closer."
    ),
    "comedy": (
        "Write a sharp script built on unexpected observations and clever timing. "
        "Use misdirection and relatable setups. "
        "Structure: setup → twist → callback."
    ),
    "storytelling": (
        "Write an immersive script using vivid sensory details and emotional connection. "
        "Draw the viewer into a narrative arc. "
        "Structure: scene-setting → tension → resolution → reflection."
    ),
}

def classify_genre(topic: str) -> str:
    """Ask Claude to pick the best genre for this topic."""
    genres = "\n".join(f"- {g}" for g in GENRE_TEMPLATES)
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=20,
        messages=[{
            "role": "user",
            "content": f"Categorise this video topic into exactly one genre.\n\n"
                       f"Topic: {topic}\n\nGenres:\n{genres}\n\n"
                       f"Respond with only the genre name, lowercase.",
        }],
    )
    genre = response.content[0].text.strip().lower()
    return genre if genre in GENRE_TEMPLATES else "educational"

def generate_script(topic: str) -> str:
    genre = classify_genre(topic)
    template = GENRE_TEMPLATES[genre]

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        messages=[{
            "role": "user",
            "content": f"Write a 60-second video script about: {topic}\n\n"
                       f"Style direction: {template}",
        }],
    )
    return response.content[0].text
```

The key design point: each genre template encodes a different creative philosophy — not just a tone shift, but a different structure, different techniques, and different success criteria. This is what makes routing more than just prompt-variable substitution. The input goes to **one** specialised pipeline, and that pipeline can be optimised independently without affecting the others.

---

## Workflow Pattern 3 — Parallelization

Parallelization runs multiple Claude calls simultaneously rather than sequentially. This shows up in two main forms:

- **Sectioning** — breaking a task into independent subtasks that run in parallel. For example, processing each page of a document separately, or analysing different aspects of a dataset concurrently.
- **Voting** — running the same task multiple times to get diverse outputs, then aggregating the results for higher confidence. Useful when you need reliability on a critical decision.

### When to use it

Parallelization fits when subtasks are genuinely independent (sectioning) or when you need higher confidence than a single call provides (voting). It trades compute cost for speed (sectioning) or accuracy (voting).

### Examples

- Running OCR and text extraction on each page of a multi-page document simultaneously.
- Having three separate Claude calls review a piece of code, then flagging issues that at least two reviewers agree on.
- Analysing a business decision from customer, employee, and investor perspectives in parallel.

### Implementation sketch

```python
import asyncio
from anthropic import AsyncAnthropic

client = AsyncAnthropic()

async def analyse_perspective(perspective: str, context: str) -> str:
    response = await client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"Analyse the following business decision from the perspective "
                       f"of {perspective}:\n\n{context}"
        }],
    )
    return response.content[0].text

async def parallel_analysis(context: str) -> dict:
    perspectives = ["customers", "employees", "investors", "suppliers"]
    tasks = [analyse_perspective(p, context) for p in perspectives]
    results = await asyncio.gather(*tasks)
    return dict(zip(perspectives, results))
```

For complex tasks with multiple dimensions, Anthropic notes that LLMs generally perform better when each dimension is handled by a separate call with focused attention, rather than asking a single call to juggle everything at once.

### Concrete example: material designer

To see why parallelization beats a single complex prompt, consider a material recommendation app. Users upload an image of a manufactured part and the system recommends the best material (metal, polymer, ceramic, composite, elastomer, or wood).

**Attempt 1 — single simple prompt.** You send the image to Claude with "which material is best for this part?" This might produce a reasonable answer, but without specific evaluation criteria for each material type the results are unreliable. Claude is guessing at what factors matter.

**Attempt 2 — single detailed prompt.** You add comprehensive criteria for every material into one massive prompt: tensile strength thresholds for metals, UV resistance for polymers, thermal shock tolerance for ceramics, and so on. Now Claude has the information, but it has to juggle six sets of specialised criteria simultaneously. In practice this leads to shallow analysis — Claude skims each material rather than deeply evaluating any of them.

**Attempt 3 — parallelization.** Send the same image to Claude six times simultaneously, each with a focused prompt containing the evaluation criteria for one material only. Claude gives each material its full attention. Then feed all six analyses into a final aggregation call that compares the results and makes a recommendation.

```python
import asyncio
from anthropic import AsyncAnthropic

client = AsyncAnthropic()

MATERIAL_CRITERIA = {
    "metal": "Evaluate suitability for metal fabrication. Consider: tensile strength, ...",
    "polymer": "Evaluate suitability for polymer moulding. Consider: UV resistance, ...",
    "ceramic": "Evaluate suitability for ceramic forming. Consider: thermal shock, ...",
    "composite": "Evaluate suitability for composite layup. Consider: fibre orientation, ...",
    "elastomer": "Evaluate suitability for elastomer casting. Consider: Shore hardness, ...",
    "wood": "Evaluate suitability for wood machining. Consider: grain direction, ...",
}

async def evaluate_material(image_data: str, material: str, criteria: str) -> str:
    response = await client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": [
                {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": image_data}},
                {"type": "text", "text": f"You are a {material} specialist.\n\n{criteria}\n\nRate suitability 1-10 and explain."},
            ],
        }],
    )
    return response.content[0].text

async def recommend_material(image_data: str) -> str:
    # Run all evaluations in parallel
    tasks = [
        evaluate_material(image_data, mat, crit)
        for mat, crit in MATERIAL_CRITERIA.items()
    ]
    analyses = await asyncio.gather(*tasks)
    combined = "\n\n".join(
        f"### {mat}\n{analysis}"
        for mat, analysis in zip(MATERIAL_CRITERIA.keys(), analyses)
    )

    # Aggregation step
    final = await client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"Based on these specialist analyses, recommend the best material "
                       f"and explain why.\n\n{combined}",
        }],
    )
    return final.content[0].text
```

This example highlights the three core benefits of parallelization: **focused attention** (each call is a specialist), **easier optimisation** (refine the metal criteria without touching the polymer prompt), and **scalability** (adding a new material is just another entry in the dictionary — no existing prompts change).

---

## Workflow Pattern 4 — Orchestrator-Workers

The orchestrator-workers pattern uses a central Claude call (the orchestrator) to dynamically break down a task, delegate subtasks to worker calls, and synthesise the results. Unlike parallelization where the subtasks are predefined, here the orchestrator decides what work needs to happen based on the specific input.

### When to use it

This pattern suits complex tasks where you cannot predict the subtasks in advance. The number and nature of subtasks depend on the input — a coding task might need changes to three files or thirty, and the orchestrator figures that out at runtime.

### Examples

- A coding assistant that analyses a feature request, determines which files need modification, delegates each file change to a worker, and integrates the results.
- A research task that searches multiple sources, where the orchestrator decides which sources to check and how to combine findings based on what each search returns.

### How it differs from parallelization

The key difference is flexibility. In parallelization, you define the subtasks upfront (analyse from perspective A, B, C, D). In orchestrator-workers, the orchestrator examines the input and dynamically decides what subtasks are needed. The shape of the work is determined at runtime, not design time.

> 💡 Anthropic's own Research feature uses a multi-agent orchestrator-worker architecture. A lead researcher agent decomposes queries into subtasks, creates specialised sub-agents for each research thread, and synthesises their findings — deciding dynamically whether more research is needed based on what comes back.

---

## Workflow Pattern 5 — Evaluator-Optimizer

The evaluator-optimizer pattern sets up a feedback loop between two roles: a **producer** that generates output and an **evaluator** that critiques it. If the evaluator is not satisfied, its feedback goes back to the producer for another attempt. The cycle repeats until the evaluator accepts the output or a maximum iteration count is reached.

### When to use it

This pattern works when you have clear evaluation criteria and when iterative refinement provides measurable value. The two signs of a good fit: first, Claude's responses can demonstrably improve when given articulate feedback; second, Claude (or another model) can provide that feedback reliably.

### Examples

- Generating code, then having a separate call review it for bugs, style, and correctness — feeding issues back for fixes.
- Literary translation where a first pass captures the meaning but a reviewer catches nuances, idioms, and tone issues.
- Complex search tasks where an evaluator decides whether the gathered information is sufficient or whether further searches are needed.

### Implementation sketch

```python
from anthropic import Anthropic

client = Anthropic()

def produce(task: str, feedback: str = "") -> str:
    """Generate or revise output based on the task and any prior feedback."""
    prompt = f"Task: {task}"
    if feedback:
        prompt += f"\n\nPrevious feedback to address:\n{feedback}"

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text

def evaluate(task: str, output: str) -> tuple[bool, str]:
    """Evaluate the output. Returns (accepted, feedback)."""
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"""Evaluate this output against the original task.

Task: {task}

Output:
{output}

Respond in this exact format:
ACCEPTED: true/false
FEEDBACK: <specific issues to fix, or "none" if accepted>"""
        }],
    )
    result = response.content[0].text
    accepted = "ACCEPTED: true" in result.lower()
    feedback = result.split("FEEDBACK:")[-1].strip() if not accepted else ""
    return accepted, feedback

def evaluator_optimizer_loop(task: str, max_iterations: int = 3) -> str:
    """Run the produce → evaluate → refine loop."""
    output = produce(task)
    for i in range(max_iterations):
        accepted, feedback = evaluate(task, output)
        if accepted:
            print(f"Accepted after {i + 1} evaluation(s).")
            return output
        print(f"Iteration {i + 1}: revising based on feedback.")
        output = produce(task, feedback)
    print("Max iterations reached — returning best effort.")
    return output
```

> ⚠️ **Set a maximum iteration count.** Without one, a harsh evaluator and a struggling producer can loop indefinitely. Three to five iterations is a sensible default for most tasks.

---

## Autonomous Agents

When none of the structured workflow patterns fit — when the task is genuinely open-ended and the steps cannot be predetermined — you move into agent territory. An autonomous agent operates in a loop: it receives a goal, plans an approach, takes an action (usually a tool call), observes the result, and decides what to do next. This continues until the agent determines the goal is met or it runs out of budget.

You have already been building agents if you have used Claude's tool use with the agentic loop described in the Tool Use Starterpack. Every time you gave Claude a set of tools and let it decide which to call — checking `stop_reason == "tool_use"` and looping until `stop_reason == "end_turn"` — that was an agent.

### The agent loop

```
Goal → Plan → Act (tool call) → Observe (tool result) → Re-plan → Act → ... → Done
```

The agent has latitude at every step. It can call tools in any order, call the same tool multiple times, skip tools it deems unnecessary, and change its plan based on what it learns. This flexibility is the agent's strength and its risk — it can find creative solutions, but it can also go off track.

### When to use agents

Agents are the right choice when:

- The task is open-ended and the number of steps is unknown.
- The system needs to adapt its approach based on intermediate results.
- You are building a system that handles a wide variety of unpredictable requests.

### When to be cautious

Agents trade predictability for flexibility. Each step compounds potential errors — a wrong tool call early on can send the agent down a dead-end path. For production systems, Anthropic recommends:

- Keep the available tool set small and well-documented. More tools means more opportunities for the agent to pick the wrong one.
- Set hard limits on iterations and cost. An agent without guardrails can burn through tokens fast.
- Add human-in-the-loop checkpoints for high-stakes actions.
- Prefer structured workflows when the task is well-understood. Don't use an agent where a workflow would do.

### Environment inspection: the observe-before-act principle

A crucial and often overlooked aspect of agent design is that Claude operates without inherent awareness of its environment. Every action the agent takes — clicking a button, writing to a file, calling an API — changes the state of the world, and Claude has no way to know what happened unless you provide observation tools alongside action tools.

This is most visible in computer use. When Claude clicks a button on a web page, that click could navigate to a new page, open a dropdown, trigger an error modal, or do nothing at all. Without receiving a screenshot after the action, Claude is blind to the outcome. This is why the computer use loop feeds a screenshot back to Claude after every interaction — not as a convenience, but as a fundamental requirement for the agent to function.

The same principle applies everywhere:

**Read before writing.** Before modifying a file, Claude needs to read its current contents. This seems obvious, but it is a pattern you must enforce in your agent's system prompt and tool design. An agent that edits a Python file without first reading it risks overwriting existing code, duplicating imports, or breaking structure it did not know about.

**Verify after acting.** After generating output — a video, a document, a deployment — the agent should have tools to inspect the result before declaring the task complete. For a video generation agent, this might mean running speech-to-text on the audio track to verify dialogue placement, or extracting frames at intervals to check visual elements.

**Surface results, not just success codes.** When an agent calls an API, returning `200 OK` is not enough information. Feed the response body (or a meaningful summary of it) back to Claude so it can assess whether the action actually achieved what it intended.

You can enforce this pattern through system prompts:

```
You are a video production agent. After every generation step:
1. Use the bash tool to run whisper on the audio track and verify dialogue timestamps.
2. Use FFmpeg to extract a screenshot every 5 seconds and visually inspect the output.
3. Compare the generated content against the original requirements before proceeding.
```

Without environment inspection, an agent is a blind executor of commands — it fires actions into the void and hopes for the best. With it, the agent can track progress, detect errors, adjust its approach, and verify quality before considering a task complete. The difference between a fragile demo agent and a reliable production agent almost always comes down to how well it can observe the consequences of its own actions.

---

## Choosing the Right Approach

Anthropic's guidance follows a clear escalation path: start simple and add complexity only when it demonstrably improves results.

```
Single optimised prompt
        ↓ not sufficient?
Single prompt + retrieval / tools
        ↓ not sufficient?
Structured workflow (chaining, routing, parallelization, etc.)
        ↓ not sufficient?
Autonomous agent
```

| Approach | Latency | Cost | Predictability | Flexibility |
|---|---|---|---|---|
| Single prompt | Lowest | Lowest | Highest | Lowest |
| Prompt + tools/retrieval | Low | Low | High | Medium |
| Workflow | Medium | Medium | High | Medium |
| Agent | Highest | Highest | Lowest | Highest |

The common mistake is jumping straight to agents because they feel more powerful. In most cases, a well-designed workflow with the right pattern (chaining, routing, parallelization, orchestrator-workers, or evaluator-optimizer) provides better reliability at lower cost. Reserve agents for tasks where you genuinely cannot predict the steps.

---

## Practical Example: Image to CAD Workflow

To make the patterns concrete, here is a real-world workflow example from the Anthropic course material. Imagine building a web application where users drag and drop an image of a metal part, and you produce a STEP file (an industry-standard 3D model format) from it.

Since you know exactly what needs to happen when a user supplies an image, and you can write it as a predetermined series of steps, this is a workflow — not an agent.

### The steps

1. **Describe** — feed the image to Claude, asking it to describe the physical object (dimensions, shapes, features).
2. **Model** — based on the description, ask Claude to generate CadQuery code that models the object as a 3D part.
3. **Render** — execute the CadQuery code to produce a visual rendering of the model.
4. **Grade** — ask Claude to compare the rendering against the original image. If there are discrepancies, provide specific feedback.
5. **Iterate** — if the grader found issues, feed the feedback back to step 2 and regenerate. Repeat until the grader accepts the output or the iteration limit is reached.

### Which patterns are at work

This workflow combines **prompt chaining** (steps 1 → 2 → 3 are a fixed sequence) with the **evaluator-optimizer** pattern (the grading loop in steps 4 → 5 → 2). The chain handles the predictable parts; the evaluation loop handles the part where quality might vary.

This is the general principle: workflow patterns are composable. A real system often combines two or three patterns rather than using just one.

---

## Implementation Tips

**Start with one pattern.** Don't build a system that combines routing, parallelization, and evaluator-optimizer on day one. Get one pattern working reliably, then add complexity if needed.

**Use gates between steps.** In prompt chaining, programmatic checks between steps catch errors early and prevent bad output from cascading. Even a simple length check or format validation saves debugging time.

**Make the evaluator strict but fair.** In evaluator-optimizer loops, an evaluator that is too lenient defeats the purpose, but one that is too strict causes endless loops. Test your evaluator independently before wiring it into the loop.

**Log everything.** Multi-step systems are harder to debug than single calls. Log the input and output of every Claude call, every tool call, and every routing decision. When something goes wrong — and it will — you need the full trace.

**Set cost and iteration budgets.** Agents and evaluator-optimizer loops can run up costs quickly. Always set a maximum number of iterations and a token budget. Fail gracefully when limits are hit rather than silently burning through API credits.

**Prefer workflows when possible.** If you can describe the steps in advance, use a workflow. Workflows are easier to test, easier to debug, and more predictable in production. Agents should be your last resort, not your first instinct.

**Give agents observation tools, not just action tools.** For every tool that changes state (write a file, call an API, click a button), provide a corresponding tool that lets Claude see the result (read the file, inspect the response, take a screenshot). An agent that cannot observe the consequences of its actions will drift silently off course. See [Environment inspection](#environment-inspection-the-observe-before-act-principle) in the Autonomous Agents section for details.

---

## Source Documentation

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — Anthropic's foundational blog post on workflow patterns and agent design (December 2024)
- [Building Effective AI Agents: Architecture Patterns](https://resources.anthropic.com/building-effective-ai-agents) — Anthropic's expanded guide with production case studies from Coinbase, Intercom, and Thomson Reuters
- [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) — engineering deep-dive on the orchestrator-worker architecture behind Claude's Research feature
- [Claude tool use documentation](https://docs.anthropic.com/en/docs/build-with-claude/tool-use) — the agentic loop that underpins all agent behaviour
- [Anthropic cookbook — agent patterns](https://github.com/anthropics/anthropic-cookbook) — working code examples for all five workflow patterns

---

*More sections to be added as notes come in.*
