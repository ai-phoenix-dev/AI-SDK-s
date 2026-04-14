# Claude API Starterpack

*A practical reference for working with the Claude API. Built from course notes and fact-checked against Anthropic's official documentation.*

---

## Introduction to the Claude API

The **Claude API** is Anthropic's programmatic interface for building applications powered by Claude. Instead of using Claude through the web app or desktop chat, you send requests to an HTTP endpoint and get back Claude's responses — the same intelligence, but wired into whatever you're building: a backend service, a mobile app, an internal tool, an automation script, an AI agent, or a product feature.

### What the API actually gives you

At its simplest, the Claude API is a single endpoint (`/v1/messages`) that takes a conversation and returns Claude's reply. But around that core, Anthropic provides a full developer platform:

- **Multiple model tiers** (Opus, Sonnet, Haiku) so you can match cost to task complexity.
- **Large context windows** — up to 1 million tokens on current-generation models, enough to feed in entire books, codebases, or document collections in a single request.
- **Tool use / function calling** so Claude can call your own functions, hit external APIs, or use Anthropic-provided server-side tools like web search and code execution.
- **Vision** — text and image input, with text output.
- **Extended thinking** — an optional mode where Claude generates visible internal reasoning before its final answer, useful for complex problems.
- **Prompt caching** — reuse expensive parts of a prompt across requests at a fraction of the cost (up to 90% savings on repeated input).
- **Batch API** — process large volumes asynchronously for a 50% discount when you don't need real-time responses.
- **MCP (Model Context Protocol) support** — connect Claude to external data sources and tools via a standardized open protocol.
- **SDKs** for Python, TypeScript, Java, Go, and other languages — so you don't have to handcraft HTTP requests.

### Where you can access it

The same Claude models are available through three main channels:

- **Claude API (direct)** — Anthropic's first-party API at `api.anthropic.com`, managed through the Claude Console.
- **AWS Bedrock** — Claude as a managed service inside AWS, for teams already living in that ecosystem.
- **Google Vertex AI** — Claude available inside Google Cloud's AI platform.

Third-party platforms (Bedrock, Vertex) have their own regional pricing and billing. The rest of this document focuses on the first-party Claude API.

### Who it's for

The Claude API is aimed at developers, product teams, and organizations building Claude-powered applications. If you want to use Claude yourself for day-to-day work, the web app, desktop app, and Cowork are the right entry points. If you want Claude embedded in *your* product, automation, or service — or you want programmatic control over how Claude is called — the API is the path.

### How billing works

The API is **usage-based**. You pay per token, priced separately for input (what you send Claude) and output (what Claude writes back). Output tokens cost roughly 5x input tokens across every current model. Your bill is the sum of every request you make, metered at the per-million-token rate of whichever model you called.

A few things that change effective per-token cost:

- **Prompt caching** — up to 90% off repeated input content (system prompts, long documents, conversation history).
- **Batch API** — 50% off when you can wait up to 24 hours for results.
- **Long-context pricing** — requests over 200K input tokens on supported 1M-context models may switch to long-context rates.
- **Fast mode** (Opus 4.6, research preview) — premium pricing (6x standard) for significantly faster output.

Pricing and available features change regularly, so always verify current rates on Anthropic's official [pricing page](https://www.anthropic.com/pricing) before making budget decisions.

---

## Claude Model Family

Claude models come in three capability tiers that trade off intelligence, speed, and cost. As of April 2026, the current-generation recommended models are **Claude Opus 4.6**, **Claude Sonnet 4.6**, and **Claude Haiku 4.5**.

All three support text and image input, text output, vision, multilingual capabilities, extended thinking, tool use, and prompt caching.

### Model comparison

| Attribute | Claude Opus 4.6 | Claude Sonnet 4.6 | Claude Haiku 4.5 |
|---|---|---|---|
| **Description** | Anthropic's flagship model and most intelligent broadly available Claude. Built for the hardest problems — complex reasoning, multi-step agent work, long-horizon planning, and tricky edge cases. | The balanced workhorse. Strong reasoning and coding at a fraction of Opus's cost, fast enough for real-time use, and Anthropic's recommended default for most production workloads. | The speed-and-efficiency tier. Fastest and cheapest current-generation model. Matches older Sonnet 4 on coding at a fraction of the cost. Ideal for high-volume, latency-sensitive workloads. |
| **Input cost (per 1M tokens)** | $5 | $3 | $1 |
| **Output cost (per 1M tokens)** | $25 | $15 | $5 |
| **Context window** | 1M tokens (standard rate) | 1M tokens (standard rate) | 200K tokens |
| **Max output** | 64K tokens (up to 300K via Batch API beta) | 128K tokens (up to 300K via Batch API beta) | 64K tokens |
| **Comparative latency** | Slowest of the three — trades speed for deeper reasoning | Fast — suitable for real-time interactive use | Fastest — dramatically quicker than Opus, noticeably quicker than Sonnet |
| **Extended thinking** | ✅ Supported (adaptive thinking available) | ✅ Supported (adaptive thinking available) | ✅ Supported |
| **Vision / image input** | ✅ | ✅ | ✅ |
| **Tool use** | ✅ | ✅ | ✅ |
| **Best used for** | Complex agentic workflows, deep research, multi-step reasoning, advanced coding across large codebases, hardest problems where quality matters more than speed or cost | Everyday production workloads, most coding tasks, agent building, content generation, document analysis, chat applications — the sensible default for almost everything | Classification, triage, summarization, simple generation, real-time chat, interactive tools, high-volume pipelines where speed and cost dominate |
| **Model ID (API string)** | `claude-opus-4-6` | `claude-sonnet-4-6` | `claude-haiku-4-5-20251001` |

### Pricing notes

- **Output is ~5× input across all tiers.** Output-heavy workloads (agents, content generation, long responses) will burn through budget faster than input-heavy ones (classification, extraction, summarization).
- **The price gap between tiers is much smaller than it used to be.** Opus 4.6 at $5/$25 is roughly 66% cheaper than the previous Opus 4.1 ($15/$75), and the Opus-to-Sonnet multiplier is now under 2× (it used to be 5×).
- **Haiku 4.5 is 5× cheaper than Sonnet 4.6** but significantly more capable than older Haiku generations — extended thinking support, 64K max output, and quality improvements across every task type.
- **Requests over 200K input tokens** on the 1M-context models may be billed at long-context rates. Check the official pricing page for current thresholds.

### A common routing pattern

Most production teams don't use one model for everything. A typical split is **70% Haiku / 20% Sonnet / 10% Opus**:

- **Haiku** for classification, triage, simple generation, formatting, and anything where a straightforward answer is enough.
- **Sonnet** as the default for the bulk of real work — coding, analysis, agent steps, content.
- **Opus** reserved for genuinely hard problems where the extra capability is worth the premium.

This kind of model routing can cut total API costs by more than half on typical workloads compared to sending every request to Sonnet or Opus.

> 💡 **Rule of thumb:** Start with Sonnet. Drop to Haiku for anything where Sonnet is overkill. Reach for Opus only when Sonnet isn't getting you quality you need.

---

## Making API Calls in Python

The easiest way to call the Claude API from Python is with Anthropic's official SDK. This section walks through the parameters you'll use most often, with simple working examples.

### Setup

Install the SDK:

```bash
pip install anthropic
```

Set your API key as an environment variable so you don't hardcode it:

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

You can get an API key from the [Claude Console](https://console.anthropic.com/).

### A minimal example

This is the smallest possible Claude API call in Python:

```python
from anthropic import Anthropic

client = Anthropic()  # picks up ANTHROPIC_API_KEY from environment

message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello, Claude. Tell me a fun fact about octopuses."}
    ],
)

print(message.content[0].text)
```

That's the whole thing: pick a model, set a max output length, send a list of messages, get a response back.

### The core parameters

Every call to `client.messages.create()` takes a few key parameters. Here's what each one does:

#### `model` (required)

The Claude model you want to call, as a string. Use the model ID from the comparison table above:

```python
model="claude-opus-4-6"        # most capable
model="claude-sonnet-4-6"      # balanced default
model="claude-haiku-4-5-20251001"  # fastest, cheapest
```

A good pattern is to define this once as a variable so you can swap models in one place:

```python
MODEL = "claude-sonnet-4-6"

message = client.messages.create(
    model=MODEL,
    ...
)
```

#### `max_tokens` (required)

The maximum number of tokens Claude is allowed to generate in its response. This is a **hard cap on output length**, not a target — Claude may stop earlier if its answer is naturally complete.

```python
max_tokens=1024   # short responses
max_tokens=4096   # medium-length responses
max_tokens=64000  # long-form generation (within model limits)
```

A few things to know:

- This **only limits output**, not input.
- Different models have different maximums (Sonnet 4.6 supports up to 128K output tokens, Opus and Haiku up to 64K).
- You're billed for actual tokens generated, not the cap. Setting `max_tokens=4096` doesn't cost more than setting `max_tokens=500` if Claude only writes 500 tokens.
- Set it generously enough that Claude isn't cut off mid-sentence, but low enough to act as a safety net against runaway responses.

#### `messages` (required)

The conversation history. This is a **list of message objects**, each with a `role` and `content`:

```python
messages=[
    {"role": "user", "content": "What's the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "And what's the population?"},
]
```

Key rules:

- Messages must **alternate between `user` and `assistant`** roles.
- The conversation should usually **start with a `user` message**.
- For a one-off question, you only need one user message.
- For a multi-turn conversation, include the full history every time — **the API is stateless**, so it doesn't remember previous calls. Whatever context you want Claude to have, you send in the `messages` list.

> **Important:** Each request is independent. If you want Claude to "remember" earlier turns, you must include them in `messages` on every subsequent request. This is why production chat apps maintain conversation history themselves.

#### `system` (optional)

The **system prompt** — instructions that tell Claude how to behave throughout the conversation. Think of it as the role, persona, rules, or context that applies to *every* turn, not just the latest message.

```python
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system="You are a helpful assistant that explains technical concepts in plain English. Keep responses under 100 words.",
    messages=[
        {"role": "user", "content": "What is a hash table?"}
    ],
)
```

Notice that `system` is a **top-level parameter**, not a message in the `messages` list. This is different from how some other APIs do it.

Good things to put in a system prompt:

- Claude's role or persona (*"You are a SQL expert helping a beginner learn."*)
- Tone and formatting rules (*"Always respond in bullet points."*)
- Constraints (*"Never recommend specific stocks."*)
- Background context (*"The user is on the Pro plan and has access to all features."*)
- Output format requirements (*"Respond only in valid JSON."*)

#### `temperature` (optional, default 1.0)

Controls how **random or deterministic** Claude's outputs are. Range: `0.0` to `1.0`.

- **`0.0`** — most deterministic. Same input tends to produce the same output. Good for: factual answers, classification, structured extraction, code that needs to be consistent.
- **`1.0`** — most varied. More creative and unpredictable. Good for: brainstorming, creative writing, generating diverse options.
- **In between** — somewhere on the spectrum. `0.3` is a common choice for "mostly consistent but not robotic."

```python
temperature=0.0   # facts, classification, extraction
temperature=0.7   # general use
temperature=1.0   # creative writing, brainstorming
```

**Temperature ranges in practice**

The full `0.0 – 1.0` range splits naturally into three working bands. Pick the band that matches the kind of output you want, then fine-tune from there.

| Range | Band | Best for |
|---|---|---|
| **0.0 – 0.3** | **Low** — *less creative, more consistent* | Factual responses, coding assistance, data extraction, content moderation |
| **0.4 – 0.7** | **Medium** — *balanced* | Summarization, educational content, problem-solving, creative writing with constraints |
| **0.8 – 1.0** | **High** — *more creative, more varied* | Brainstorming, creative writing, marketing content, joke generation |

**How to think about it:**

- **Low (0.0 – 0.3)** — Use when *being right* matters more than *being interesting*. If you ask the same question twice, you want roughly the same answer. Extracting fields from a document, classifying a support ticket, writing SQL, moderating content — all tasks where variation is a bug, not a feature.
- **Medium (0.4 – 0.7)** — The sweet spot for most general-purpose work. Answers feel natural and varied without going off the rails. Good default for chat interfaces, tutoring, summarization, and structured-but-not-rigid creative work (e.g. "write a product description following these rules").
- **High (0.8 – 1.0)** — Use when *variety* is the point. Brainstorming ten different taglines, drafting marketing copy, writing stories, generating jokes — tasks where you want each run to surprise you a little. Trade-off: higher chance of Claude going somewhere unexpected or off-topic.

> 💡 **If you don't know where to start**, use `0.7`. It's varied enough for interesting output but anchored enough to stay on-task. Move lower if answers feel inconsistent, higher if they feel repetitive or bland.

#### `stop_sequences` (optional)

A list of custom strings that, when Claude generates any one of them, cause it to **stop generating immediately** — even mid-sentence. It's an emergency brake you define yourself.

Normally Claude decides when to stop on its own: it finishes a thought, completes the task, and you get a response with `stop_reason: "end_turn"`. `stop_sequences` lets you override that by forcing Claude to stop at a specific marker you control.

```python
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    stop_sequences=["END", "###"],
    messages=[{"role": "user", "content": "Write a short poem, then write END."}],
)
```

As soon as Claude writes `"END"` or `"###"`, generation stops. The stop string itself is **not** included in the output — the response is whatever came before it.

**What happens in the response**

When a stop sequence triggers, two fields change:

- `response.stop_reason` becomes `"stop_sequence"` instead of `"end_turn"`.
- `response.stop_sequence` contains the exact string that matched — useful when you passed multiple, so you can tell which one fired.

```python
if response.stop_reason == "stop_sequence":
    print(f"Stopped because Claude generated: {response.stop_sequence}")
```

**When to actually use it**

It's a niche parameter — most prompts never need it — but it's useful in a few specific situations:

- **Structured output with clean boundaries.** If you're parsing Claude's response programmatically and want a guaranteed cutoff. Example: prompt Claude to wrap its answer in `<answer>...</answer>`, then set `stop_sequences=["</answer>"]` so generation halts the moment the closing tag appears.
- **Few-shot prompts with delimiters.** If your prompt has examples separated by `---`, setting that as a stop sequence keeps Claude from generating *more* examples after the one you asked for.
- **Code completion or fill-in-the-blank tasks** where you want output up to a specific marker and nothing further.
- **Preventing role continuation.** Historically, `stop_sequences=["\n\nHuman:"]` was used to stop Claude from simulating the next human turn. Less needed with the modern Messages API but still occasionally useful.
- **Safety guardrails.** Pair with `max_tokens` as a secondary way to catch runaway generation if you can predict a pattern that shouldn't appear.

**Gotchas**

- **The match must be exact.** `"END"` won't match `"end"`, `"END."`, or `"ENDING"`. It's case-sensitive and character-exact.
- **Claude isn't avoiding the sequence.** The model generates normally; the API just chops the output the moment a match appears. If Claude wasn't going to produce that string anyway, the parameter does nothing.
- **The stop string is excluded from the response.** Check `response.stop_sequence` if you need to know which one fired.
- **You can pass multiple** — any match triggers a stop.
- **It's not a content filter.** It only catches exact strings you specify. It won't prevent Claude from going off-topic or saying things you don't like in general.

> **Short version:** `stop_sequences` says *"the moment you write any of these exact strings, stop — I'll handle the rest."* Reach for it when you're parsing structured output or working with delimiters; skip it otherwise.

#### `stream` (optional, default `False`)

When set to `True`, the response is streamed back token-by-token via Server-Sent Events instead of arriving all at once. Great for chat UIs where you want users to see Claude "typing":

```python
stream = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Write a haiku about Cape Town."}],
    stream=True,
)

for event in stream:
    if event.type == "content_block_delta":
        print(event.delta.text, end="", flush=True)
```

### A complete example with everything

Here's a more realistic example that uses all the common parameters together:

```python
from anthropic import Anthropic

client = Anthropic()

MODEL = "claude-sonnet-4-6"

response = client.messages.create(
    model=MODEL,
    max_tokens=1024,
    temperature=0.7,
    system=(
        "You are a friendly travel guide who gives concise, "
        "practical recommendations. Always include one local food tip."
    ),
    messages=[
        {"role": "user", "content": "I'm visiting Cape Town for 3 days. What should I do?"},
        {"role": "assistant", "content": "Cape Town in 3 days is tight but doable! Day 1: Table Mountain (book the cable car early). Day 2: Cape Point and Boulders Beach for the penguins. Day 3: V&A Waterfront and a wine tour in Constantia. Local food tip: try a Gatsby — it's a massive submarine sandwich and a local institution."},
        {"role": "user", "content": "Where's the best Gatsby in the city?"},
    ],
)

print(response.content[0].text)
print(f"\n--- Usage ---")
print(f"Input tokens: {response.usage.input_tokens}")
print(f"Output tokens: {response.usage.output_tokens}")
print(f"Stop reason: {response.stop_reason}")
```

### Reading the response

The response object has a few useful properties:

- **`response.content`** — a list of content blocks (usually one text block). Get the actual text with `response.content[0].text`.
- **`response.usage.input_tokens`** — how many input tokens you were billed for.
- **`response.usage.output_tokens`** — how many output tokens you were billed for.
- **`response.stop_reason`** — why Claude stopped: `"end_turn"` (natural completion), `"max_tokens"` (hit your cap), `"stop_sequence"` (hit a stop sequence), or `"tool_use"` (Claude wants to call a tool).
- **`response.model`** — the actual model that handled the request (useful for logging).
- **`response.id`** — the unique request ID, useful for debugging with Anthropic support.

### Maintaining a conversation

Since the API is stateless, multi-turn conversations work by appending each new exchange to a running `messages` list:

```python
from anthropic import Anthropic

client = Anthropic()
conversation = []

def chat(user_message):
    conversation.append({"role": "user", "content": user_message})

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="You are a helpful assistant.",
        messages=conversation,
    )

    assistant_message = response.content[0].text
    conversation.append({"role": "assistant", "content": assistant_message})
    return assistant_message

# Use it like a back-and-forth chat
print(chat("What's the largest ocean?"))
print(chat("And the deepest point in it?"))
print(chat("How was that point first measured?"))
```

Each call sends the full history, and each Claude response gets appended so the next call has full context.

### Quick parameter reference

| Parameter | Required? | What it does |
|---|---|---|
| `model` | ✅ | Which Claude model to call |
| `max_tokens` | ✅ | Maximum output tokens (hard cap) |
| `messages` | ✅ | List of `{role, content}` conversation turns |
| `system` | Optional | System prompt — instructions that apply to the whole conversation |
| `temperature` | Optional | Output randomness, 0.0 (deterministic) to 1.0 (creative) |
| `stop_sequences` | Optional | Custom strings that cause Claude to stop generating |
| `stream` | Optional | If `True`, stream the response token-by-token |
| `tools` | Optional | List of tool definitions if you want Claude to call functions |
| `tool_choice` | Optional | How Claude should decide whether to use tools |
| `metadata` | Optional | Custom metadata (like a `user_id`) for logging and tracking |

---

## Prompt Evaluation Workflow

Prompt engineering often feels like guesswork — you tweak a prompt, eyeball a few outputs, decide it's "better," and move on. The problem is that *"better"* is doing a lot of work in that sentence. Without a way to measure, you're just trading one gut feel for another.

A **prompt evaluation workflow** fixes that by turning prompt quality into a number. You define a test set, run your prompt across it, score the results, then change the prompt and see if the score goes up. Same process every software engineer uses for refactoring: make a change, run the tests, check if things got better.

There are plenty of open-source and paid tools for this (Anthropic's own console has evaluation features, and projects like `promptfoo`, `braintrust`, and `langsmith` all help), but the core workflow is simple enough to understand and run yourself. It's five steps.

### Step 1 — Draft a prompt

Start with a baseline. This is the prompt you want to improve — doesn't need to be clever, just needs to exist so you have something to measure.

```python
prompt = f"""
Please answer the user's question:

{question}
"""
```

This is a template with a `{question}` placeholder. Every test case will get slotted into that placeholder before being sent to Claude.

### Step 2 — Create an eval dataset

Your evaluation dataset is a collection of **sample inputs** that represent the kinds of questions or requests your prompt will handle in production. Each entry will be interpolated into your prompt template.

For a minimal example:

```python
dataset = [
    "What's 2+2?",
    "How do I make oatmeal?",
    "How far away is the Moon?",
]
```

In real-world evaluations you'd have tens, hundreds, or even thousands of records. You can:

- **Write them by hand** — slow but gives you full control over what gets tested.
- **Generate them with Claude** — ask Claude to produce realistic examples of the kinds of inputs your system will see. Faster, but review the results to make sure they actually represent real usage.
- **Pull from real usage logs** — once your system is in production, anonymized real user queries make the best eval dataset because they're exactly the shape of input you need to handle well.

A good dataset covers the **variety** of inputs your prompt needs to handle — easy cases, edge cases, ambiguous cases, and adversarial cases. If every test is a softball, a high score doesn't mean much.

### Step 3 — Feed through Claude

Take each question from your dataset, merge it into your prompt template, and send the result to Claude.

```python
from anthropic import Anthropic

client = Anthropic()

def run_prompt(question):
    full_prompt = prompt.format(question=question)
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": full_prompt}],
    )
    return response.content[0].text

responses = [run_prompt(q) for q in dataset]
```

For our three-question example, Claude might return:

- *"2 + 2 = 4"* for the math question.
- A quick set of oatmeal cooking instructions for the second.
- *"The Moon is approximately 384,400 km from Earth."* for the third.

### Step 4 — Feed through a grader

The **grader** evaluates how good each response is. It looks at the original question and Claude's answer, and assigns a score — typically **1 to 10**, where 10 is a perfect answer and lower scores indicate room for improvement.

There are three main ways to grade:

- **Human grading** — a person reviews each response and scores it. Highest quality, but doesn't scale. Useful for small datasets or when the quality signal is subtle.
- **LLM-as-judge** — use Claude itself (or another model) to score the responses. You write a grading prompt describing what a good answer looks like, and let the model do the scoring. Scales well, reasonably consistent, and by far the most common approach for large evals.
- **Rule-based grading** — programmatic checks (does the answer contain the right number? is it under 100 words? does it match a regex?). Best for objective tasks where correctness is unambiguous.

Most real evaluation workflows use a mix — rule-based checks for things you can verify automatically, LLM-as-judge for nuanced quality, and occasional human spot-checks to keep the judge honest.

**For our example**, suppose the grader returns:

- Math question: **10** (perfect answer)
- Oatmeal question: **4** (too brief, missing steps)
- Moon question: **9** (accurate and clear)

Average the scores to get an **objective baseline**:

> (10 + 4 + 9) ÷ 3 = **7.66**

That 7.66 is your number to beat.

### Step 5 — Change the prompt and repeat

Now that you have a baseline, you can modify the prompt and run the whole workflow again to see if things improved. The point is that you're no longer guessing — you have a measurable before and after.

For example, you might add more specific guidance:

```python
prompt = f"""
Please answer the user's question:

{question}

Answer the question with ample detail.
"""
```

After re-running the same dataset through Claude and the same grader, you might get a new average of **8.7**. That's a real, measurable improvement — not a vibe.

If the score *didn't* improve (or got worse), you now have concrete evidence that your "better" prompt wasn't actually better. Revert and try something else.

### Why this workflow is worth the setup cost

The whole point is turning prompt engineering from a feel-based craft into something closer to test-driven development:

- **Compare different prompt versions numerically.** No more *"I think v3 is better than v2?"* — you know which one scored higher.
- **Catch regressions.** A change that improves one case might make three others worse. Without a full eval set, you'd never notice.
- **Iterate with confidence.** Run 10 prompt variations, keep the one with the highest score, then iterate from there.
- **Justify decisions.** When someone asks *"why did you go with this prompt?"*, you have numbers instead of opinions.
- **Know when to stop.** If three prompt changes in a row move the score by less than 0.1, you've probably hit diminishing returns.

### A simple evaluation loop in code

Putting it all together, here's a minimal working eval loop you can build on:

```python
from anthropic import Anthropic

client = Anthropic()

dataset = [
    "What's 2+2?",
    "How do I make oatmeal?",
    "How far away is the Moon?",
]

prompt_template = """
Please answer the user's question:

{question}

Answer the question with ample detail.
"""

def run_prompt(question):
    full_prompt = prompt_template.format(question=question)
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": full_prompt}],
    )
    return response.content[0].text

def grade_response(question, answer):
    grading_prompt = f"""
    Score the following answer to the question on a scale of 1-10,
    where 10 is a perfect, detailed, accurate answer and 1 is useless.
    Respond with ONLY the number, nothing else.

    Question: {question}
    Answer: {answer}
    """
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=10,
        messages=[{"role": "user", "content": grading_prompt}],
    )
    return int(response.content[0].text.strip())

# Run the eval
scores = []
for question in dataset:
    answer = run_prompt(question)
    score = grade_response(question, answer)
    print(f"Q: {question}\nScore: {score}\n")
    scores.append(score)

average = sum(scores) / len(scores)
print(f"Average score: {average:.2f}")
```

Run it once to get your baseline, change the prompt template, run it again, compare the averages. That's a working eval loop in about 40 lines.

> 💡 **Start small.** You don't need a fancy framework to begin — even 10 hand-written test cases and a simple LLM-as-judge grader will beat no evaluation at all. Build the habit first, scale up once you're sure it's pulling its weight.

---

## Prompt Engineering: Using XML Tags

When you're building prompts that include a lot of content — long documents, code, data, reference material, user info — Claude can sometimes struggle to work out which pieces of text belong together or what each section is supposed to represent. **XML tags** are a simple way to add structure and clarity to your prompts so the model can parse your intent cleanly.

Anthropic officially recommends XML tags as a prompting technique, and Claude is specifically trained to pay attention to them.

### Why structure matters

Imagine a prompt where you need Claude to analyze 20 pages of sales records. Without clear boundaries, Claude has to guess where your instructions end and the data begins. A 2-sentence instruction followed by 10,000 characters of CSV-ish text can blur into one undifferentiated mass from the model's point of view — and you end up getting an answer that's technically on-topic but not quite what you asked.

Wrapping the sales records in tags like `<sales_records>` and `</sales_records>` gives Claude clear delimiters. It knows exactly where the data starts, where it ends, and what the rest of the prompt is *about* the data rather than part of it.

### A practical example: code + documentation

Here's where the difference is dramatic. Suppose you want Claude to debug some code using provided API documentation.

**❌ Not great — everything jumbled together:**

```
Please debug this code. I'm getting a timeout error when calling the user endpoint. Here's the code: def fetch_user(user_id): response = requests.get(f"/users/{user_id}") return response.json() And here's the docs for the API: The /users/{id} endpoint returns user profile data. Timeouts default to 30 seconds. Pass timeout= to override. Rate limit is 100 requests/minute.
```

Where does the code end and the documentation begin? Claude has to infer it from context, and with longer inputs it can get confused — mixing up which lines belong to which.

**✅ Better — XML tags make the boundaries obvious:**

```
Please debug the following code. I'm getting a timeout error when calling the user endpoint.

<my_code>
def fetch_user(user_id):
    response = requests.get(f"/users/{user_id}")
    return response.json()
</my_code>

<docs>
The /users/{id} endpoint returns user profile data.
Timeouts default to 30 seconds. Pass timeout= to override.
Rate limit is 100 requests/minute.
</docs>

Use the docs to identify what's missing from my_code.
```

Now there's zero ambiguity. Claude knows exactly what's code, what's reference material, and what the task is.

### Custom tag names

You don't have to use "official" XML tags — there's no standard list. Make up whatever tag names are **descriptive and specific** to your content:

- `<sales_records>` is better than `<data>`
- `<athlete_information>` is better than `<info>`
- `<my_code>` and `<docs>` clearly separate different kinds of content
- `<user_email>` and `<previous_replies>` for an email assistant
- `<research_paper>` and `<user_question>` for a research helper

The more descriptive the tag name, the more Claude can infer about the *purpose* of that section, not just its existence as a block.

### When to use XML tags

XML tags are most useful when:

- You're including **large amounts of context or data** (anything more than a few lines).
- You're **mixing different types of content** in one prompt (code + docs, user profile + instructions, multiple documents, etc.).
- You want to be **extra clear about content boundaries** — especially for prompts that will be reused or run automatically.
- You're **interpolating multiple variables** into a template. If your prompt has placeholders like `{user_data}`, `{context}`, and `{question}`, wrapping each one in its own tag prevents them from bleeding into each other.
- You're building prompts that will go through **prompt evaluation workflows**, where consistency matters more than elegance.

For a short one-line question, XML tags are overkill. But the moment your prompt has more than one piece of content, they start earning their keep.

### Real-world example

A structured prompt for generating a meal plan:

```
<athlete_information>
- Height: 6'2"
- Weight: 180 lbs
- Goal: Build muscle
- Dietary restrictions: Vegetarian
</athlete_information>

Generate a 7-day meal plan based on the athlete information above.
Include macros for each meal and ensure all meals are vegetarian.
```

Now it's crystal clear that the height, weight, goal, and restrictions all belong together as athlete data, and the instructions below apply *to* that data. Claude won't get confused about which bits are parameters and which are directives.

### Tags inside a Python prompt

Putting XML tags into an f-string template is straightforward:

```python
prompt = f"""
You are a meal-planning assistant.

<athlete_information>
{athlete_data}
</athlete_information>

<dietary_restrictions>
{restrictions}
</dietary_restrictions>

Generate a 7-day meal plan based on the athlete information above.
Include macros for each meal and respect all dietary restrictions.
"""

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=2048,
    messages=[{"role": "user", "content": prompt}],
)
```

Notice how each interpolated variable gets its own wrapping tag. Even if `athlete_data` is a messy multi-line string with awkward formatting, Claude still knows exactly where it starts, ends, and what it represents.

### Asking for XML output too

Tags work in the other direction as well. You can ask Claude to **wrap its response** in XML tags so you can parse it programmatically later:

```python
prompt = f"""
Analyze this product review and respond in the following format:

<sentiment>positive, negative, or neutral</sentiment>
<summary>one-sentence summary</summary>
<key_issues>bullet list of any issues raised</key_issues>

Review:
<review>
{review_text}
</review>
"""
```

You then parse the response by extracting everything between `<sentiment>` and `</sentiment>`, etc. Pair this with `stop_sequences` (e.g. `stop_sequences=["</key_issues>"]`) for a clean cutoff, and you have a reliable way to get structured output without needing full JSON mode.

### Rule of thumb

> **When in doubt, wrap it.** Short prompts don't need tags, but the moment your prompt has more than one type of content — data, instructions, examples, user input, reference material — tag everything. The small cost of extra markup is almost always worth the gain in clarity, especially as prompts grow and get reused.

---

## Claude SDKs and Official Documentation

Everything covered so far in this document has used the Python SDK, but Anthropic provides official client libraries in a range of languages so you can work with Claude from whichever stack you are already in. This section is a quick tour of what is available and where to find the authoritative information when something changes.

### The official SDKs

Anthropic maintains official SDKs for Python, TypeScript, Java, Go, Ruby, C#, and PHP, along with a command-line interface for shell scripting and quick experimentation. Each one provides idiomatic interfaces for its language, full type safety, and built-in support for the features you will use most often: streaming, retries, error handling, tool use, and beta features.

The SDKs differ in the small details of how they expose the same underlying API. The Python SDK offers both synchronous and asynchronous clients and uses Pydantic models for request and response types. The TypeScript SDK works in Node.js, Deno, Bun, and browser environments. The Java SDK uses a builder pattern with `CompletableFuture` for async work. The Go SDK leans on context-based cancellation and functional options, while Ruby uses Sorbet types and C# integrates with .NET's `IChatClient` abstraction. The PHP SDK uses value objects and a builder pattern. Whichever language you pick, the conceptual model is the same: you create a client, call `messages.create()` (or the equivalent), and get back a structured response.

The table below summarises the minimum versions required for each official SDK:

| SDK | Minimum version |
|---|---|
| Python | 3.9+ |
| TypeScript | 4.9+ (Node.js 20+) |
| Java | 8+ |
| Go | 1.23+ |
| Ruby | 3.2.0+ |
| C# | .NET Standard 2.0 |
| PHP | 8.1.0+ |

All of the SDKs are open-sourced on GitHub under the `anthropics` organisation. If you need to inspect the source, file an issue, or contribute a fix, you will find the repositories at `github.com/anthropics/anthropic-sdk-python`, `github.com/anthropics/anthropic-sdk-typescript`, and so on for each language. Beyond the official libraries, Anthropic also provides an OpenAI SDK compatibility layer, which lets you point existing code written against the OpenAI SDK at the Claude API with minimal changes — useful if you are migrating an existing application or want to try Claude without rewriting your integration from scratch.

### Two ways to build: Messages and Claude Managed Agents

When you are building with the Claude API, there are two main developer surfaces to choose from. The **Messages API** gives you direct model access: you construct every turn of a conversation yourself, manage conversation state in your own code, and write your own tool loop if you are doing agentic work. This is the approach the rest of this document has focused on, and it is the right starting point for most applications because it gives you full control over how Claude is called.

**Claude Managed Agents** is a newer, higher-level offering for teams building autonomous agents. Instead of managing conversation state and tool loops yourself, you define an agent once and Anthropic handles the infrastructure: stateful sessions, persistent event history, and deployment. It is aimed at production agent workloads where you would otherwise be rebuilding the same scaffolding from scratch, and it trades some of the flexibility of raw Messages for a much faster path to production. For most starter projects, Messages is the right choice; reach for Managed Agents when you are shipping an agent at scale and want Anthropic to manage the runtime.

### Where to access Claude

Beyond the first-party Claude API at `api.anthropic.com`, Claude is also available through three major cloud platforms. Each routes requests to the same underlying models, but the billing, authentication, and regional availability differ depending on which provider you use.

**Amazon Bedrock** makes Claude available as a managed service inside AWS. You subscribe to Anthropic models from the Bedrock console, authenticate with either AWS credentials (SigV4) or bearer tokens in some SDKs, and call Claude through the `InvokeModel` or `Converse` APIs. Bedrock uses ARN-versioned model identifiers that look like `anthropic.claude-opus-4-6-v1` rather than the simpler `claude-opus-4-6` strings used by the direct API. One thing worth knowing: Bedrock distinguishes between global endpoints (which route dynamically to regions with available capacity and have no pricing premium) and regional endpoints (which guarantee data routing through specific geographies for compliance reasons, with a 10% pricing premium). Claude Opus 4.6 and Sonnet 4.6 both have the full 1-million-token context window on Bedrock, though Bedrock applies a 20MB request payload limit that you may hit before the token limit if you are sending large documents or many images.

**Google Cloud Vertex AI** provides Claude through Google's AI platform, integrated into the Vertex AI ecosystem. If your team already lives in GCP, this is usually the simplest way to get Claude into your existing pipelines, authentication, and billing. Vertex AI has its own regional pricing and model availability that differ from the direct Anthropic API.

**Microsoft Foundry** (the current name for Claude's availability inside Microsoft's Azure AI platform) rounds out the set for teams in the Microsoft ecosystem. As with Bedrock and Vertex, the underlying models are the same — the differences are in how you authenticate, where requests are routed, and how you are billed.

The practical decision is almost always driven by where the rest of your infrastructure already lives. If you are on AWS, Bedrock makes sense. If you are on GCP, use Vertex AI. If you are on Azure, use Foundry. If you are not tied to any of them, the direct Claude API is the simplest path and usually gets new features first.

### The Administration API

For teams running Claude in production across multiple projects or users, Anthropic provides an **Administration API** for managing the operational side of your account programmatically. This is distinct from the Messages API — you do not use it to talk to Claude, you use it to manage *how* people on your team talk to Claude. Typical use cases include creating and managing workspaces (logical groupings that isolate projects from each other), rotating and provisioning API keys, monitoring usage and costs across teams, and enforcing access controls. If you are a solo developer, you probably will not need this. If you are running Claude for an engineering organisation with multiple teams, it is how you keep things auditable and under control.

### Beyond Messages: the wider platform

The Claude platform includes a lot more than the core Messages API, and it is worth knowing what exists so you can reach for the right tool when a problem comes up. Anthropic provides server-side tools including **web search**, **web fetch**, **code execution**, **bash**, **text editor**, **memory**, and a full **computer use** tool, all of which can be attached to a Messages request so Claude can go beyond pure text generation. There is a **Files API** for uploading and referencing documents, images, and PDFs across requests, first-class **vision** support for image input, and **prompt caching** that can cut input costs by up to 90% when you are reusing large chunks of context (system prompts, long documents, conversation history) across many calls. **Batch processing** gives you a 50% discount on requests that can wait up to 24 hours, which is ideal for bulk work like classification, generation pipelines, or running large evaluation datasets.

On the model capability side, Claude supports **extended thinking** (where the model generates visible reasoning before its final answer), **adaptive thinking** (which lets Claude decide how much reasoning a request warrants), **structured outputs** for reliable JSON responses, **citations** that link answers back to source material, and **multilingual** support across many languages. For agent-building specifically, there is a full set of **MCP (Model Context Protocol)** documentation covering both remote MCP servers and the MCP connector, and a **Skills** system for packaging domain expertise that Claude can use across calls. The **Workbench** in the Claude Console is a browser-based prompt playground that is useful for iterating on prompts before you wire them into code, and there is a dedicated **Evaluation Tool** for running the kind of prompt evaluation workflow covered earlier in this document without having to build it from scratch.

The point is not that you need any of this on day one — you can ship a lot with just the Messages API, a well-chosen model, and a thoughtful prompt. But as your application matures, knowing what exists saves you from reinventing wheels Anthropic has already built.

### Source documentation

When details in this document feel out of date, or you need the authoritative answer on something specific, go directly to Anthropic's documentation. The links below cover the pages that sit behind most of this section and are the best starting points for deeper research.

- [Claude Platform — Home](https://platform.claude.com/docs/en/home) — entry point for all developer documentation
- [Models and pricing overview](https://platform.claude.com/docs/en/about-claude/models/overview) — current model family, capabilities, and pricing details
- [Client SDKs overview](https://platform.claude.com/docs/en/api/client-sdks) — official SDK documentation for Python, TypeScript, Java, Go, Ruby, C#, PHP, and CLI
- [Administration API](https://platform.claude.com/docs/en/build-with-claude/administration-api) — programmatic management of workspaces, API keys, and usage
- [Claude on Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock) — using Claude through AWS
- [Claude on Google Vertex AI](https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai) — using Claude through Google Cloud
- [Claude in Microsoft Foundry](https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry) — using Claude through Microsoft Azure
- [GitHub: anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python) — source code and issue tracker for the Python SDK
- [Claude Console](https://platform.claude.com/) — where to get API keys, try the Workbench, and manage your account

---

*More sections to be added as notes come in.*
