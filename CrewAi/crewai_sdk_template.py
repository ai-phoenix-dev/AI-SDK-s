"""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║   ██████╗ ██╗  ██╗ ██████╗ ███████╗███╗   ██╗██╗██╗  ██╗       ║
║   ██╔══██╗██║  ██║██╔═══██╗██╔════╝████╗  ██║██║╚██╗██╔╝       ║
║   ██████╔╝███████║██║   ██║█████╗  ██╔██╗ ██║██║ ╚███╔╝        ║
║   ██╔═══╝ ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║██║ ██╔██╗        ║
║   ██║     ██║  ██║╚██████╔╝███████╗██║ ╚████║██║██╔╝ ██╗       ║
║   ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝╚═╝  ╚═╝       ║
║                                                                  ║
║   AI Phoenix — CrewAI SDK Template (Python)                      ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   Version:      1.0.0                                            ║
║   Last Updated: 10 June 2026                                    ║
║   Author:       AI Phoenix                                       ║
║   License:      Internal Use                                     ║
║                                                                  ║
║   Description:                                                   ║
║   A practical reference template for the CrewAI multi-agent      ║
║   framework, wired to use Claude as the underlying LLM. Copy     ║
║   the section you need into your own project.                    ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   Setup                                                          ║
║   ─────                                                          ║
║   1. Install:        pip install crewai crewai-tools             ║
║   2. Claude key:     https://console.anthropic.com               ║
║   3. Set env vars:   export ANTHROPIC_API_KEY="sk-ant-..."       ║
║                      (CrewAI routes LLM calls via LiteLLM, so    ║
║                       the key lives in the environment.)         ║
║                                                                  ║
║   How it works                                                   ║
║   ────────────                                                   ║
║   The framework is FREE and runs ENTIRELY on your machine.       ║
║   It has no intelligence of its own — it builds prompts from     ║
║   your agent/task definitions and calls Claude with YOUR key,    ║
║   billed per token by Anthropic. No CrewAI account is needed     ║
║   to run a crew locally.                                         ║
║                                                                  ║
║   Claude model strings (LiteLLM, provider-prefixed)              ║
║   ──────────────────────────────────────────────────            ║
║   anthropic/claude-opus-4-8           — deepest reasoning        ║
║   anthropic/claude-sonnet-4-6         — best all-rounder         ║
║   anthropic/claude-haiku-4-5-20251001 — fastest & cheapest       ║
║                                                                  ║
║   Docs: https://docs.crewai.com                                  ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""

import os

from crewai import Agent, Task, Crew, Process, LLM


# ── Configuration ───────────────────────────────────────────────────
# CrewAI reads ANTHROPIC_API_KEY from the environment automatically
# (via LiteLLM). Point an LLM at Claude with a provider-prefixed string.

llm = LLM(
    model="anthropic/claude-sonnet-4-6",  # Change to your preferred model
    temperature=0.3,
    max_tokens=4096,
)

# A cheaper model for high-volume "worker" agents (see example 4).
worker_llm = LLM(model="anthropic/claude-haiku-4-5-20251001", temperature=0.2)


# ====================================================================
# 1. BASIC CREW — One agent, one task
# ====================================================================
def basic_crew():
    """The simplest possible crew: a single agent doing a single task."""

    writer = Agent(
        role="Technical Writer",
        goal="Explain technical topics clearly to a general audience",
        backstory="A writer who values plain language over jargon.",
        llm=llm,
        verbose=True,  # Prints the prompts and steps — great for learning
    )

    task = Task(
        description="Explain what a multi-agent AI system is, in two short paragraphs.",
        expected_output="Two paragraphs of plain-English prose, no headings.",
        agent=writer,
    )

    crew = Crew(agents=[writer], tasks=[task])
    result = crew.kickoff()

    print(result)
    # Token/usage accounting is exposed on the result object:
    print(f"\nUsage: {result.token_usage}")


# ====================================================================
# 2. SEQUENTIAL PROCESS — A chain of agents passing work down
# ====================================================================
def sequential_crew():
    """Researcher → Writer. The writer's task receives the researcher's output."""

    researcher = Agent(
        role="Market Researcher",
        goal="Find concrete, current facts and figures on a topic",
        backstory="An analyst who never makes a claim without a number behind it.",
        llm=llm,
        verbose=True,
    )

    writer = Agent(
        role="Report Writer",
        goal="Turn raw findings into a crisp executive brief",
        backstory="A writer who turns data into decisions.",
        llm=llm,
    )

    research_task = Task(
        description="Research renewable energy adoption trends in South Africa for 2025-2026.",
        expected_output="A bullet list of 5-8 key findings, each with a figure.",
        agent=researcher,
    )

    writing_task = Task(
        description="Write a 300-word executive brief from the research findings.",
        expected_output="A polished brief in markdown.",
        agent=writer,
        context=[research_task],  # ← receives research_task's output as context
    )

    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, writing_task],
        process=Process.sequential,  # The default; shown here for clarity
    )

    print(crew.kickoff())


# ====================================================================
# 3. HIERARCHICAL PROCESS — A manager delegates to workers
# ====================================================================
def hierarchical_crew():
    """A manager agent plans and delegates tasks to worker agents."""

    researcher = Agent(
        role="Researcher",
        goal="Gather accurate information on demand",
        backstory="A diligent fact-finder.",
        llm=worker_llm,
    )

    writer = Agent(
        role="Writer",
        goal="Produce clear written deliverables",
        backstory="A concise, reliable writer.",
        llm=worker_llm,
    )

    task = Task(
        description=(
            "Produce a one-page overview of the electric vehicle market in Europe: "
            "research the key facts, then write the overview."
        ),
        expected_output="A one-page markdown overview with a short data table.",
    )

    crew = Crew(
        agents=[researcher, writer],
        tasks=[task],
        process=Process.hierarchical,
        # In hierarchical mode you must supply the manager's brain explicitly.
        # Use a strong model here — it does the planning and delegation.
        manager_llm=LLM(model="anthropic/claude-opus-4-8"),
        verbose=True,
    )

    print(crew.kickoff())


# ====================================================================
# 4. MIX MODELS BY ROLE — The core cost-optimization pattern
# ====================================================================
def mixed_models_crew():
    """Cheap model for volume work, strong model for synthesis."""

    # Three "worker" agents on Haiku — cheap and fast.
    workers = [
        Agent(
            role=f"Source Scanner {i}",
            goal="Pull raw facts from a single domain",
            backstory="A focused, no-frills data gatherer.",
            llm=worker_llm,  # claude-haiku — high volume, low cost
        )
        for i in range(1, 4)
    ]

    # One "synthesis" agent on a stronger model — quality where it counts.
    synthesiser = Agent(
        role="Lead Analyst",
        goal="Reconcile findings into a single coherent answer",
        backstory="A senior analyst who spots contradictions and fills gaps.",
        llm=LLM(model="anthropic/claude-opus-4-8"),  # premium model for the hard part
    )

    scan_tasks = [
        Task(
            description=f"Find 3 facts about AI regulation in region {i} (2025-2026).",
            expected_output="3 bullet points with sources.",
            agent=workers[i - 1],
        )
        for i in range(1, 4)
    ]

    synth_task = Task(
        description="Combine all regional findings into a global summary of AI regulation.",
        expected_output="A 200-word synthesis highlighting common themes and conflicts.",
        agent=synthesiser,
        context=scan_tasks,
    )

    crew = Crew(agents=workers + [synthesiser], tasks=scan_tasks + [synth_task])
    print(crew.kickoff())


# ====================================================================
# 5. BUILT-IN TOOLS — Give an agent real capabilities
# ====================================================================
def crew_with_builtin_tools():
    """Agents without tools can only recall training data — give them real ones.

    Many crewai_tools require their own API keys (e.g. SerperDevTool needs
    SERPER_API_KEY). Install with: pip install crewai-tools
    """

    from crewai_tools import SerperDevTool  # web search (needs SERPER_API_KEY)

    search_tool = SerperDevTool()

    researcher = Agent(
        role="Web Researcher",
        goal="Find up-to-date information using live web search",
        backstory="A researcher who always checks current sources before answering.",
        llm=llm,
        tools=[search_tool],  # ← the agent can now call web search
        verbose=True,
    )

    task = Task(
        description="What were the three biggest AI product launches this month?",
        expected_output="A list of 3 launches with one-sentence descriptions and dates.",
        agent=researcher,
    )

    crew = Crew(agents=[researcher], tasks=[task])
    print(crew.kickoff())


# ====================================================================
# 6. CUSTOM TOOL — Wrap your own function as a tool
# ====================================================================
def crew_with_custom_tool():
    """Define a bespoke tool with the @tool decorator (simplest form)."""

    from crewai.tools import tool

    @tool("Word Counter")
    def word_counter(text: str) -> int:
        """Count the number of words in the given text."""
        return len(text.split())

    editor = Agent(
        role="Editor",
        goal="Edit text to meet a strict length budget",
        backstory="A ruthless editor who counts every word.",
        llm=llm,
        tools=[word_counter],
        verbose=True,
    )

    task = Task(
        description=(
            "Write a product tagline for an AI note-taking app, then use the "
            "Word Counter tool to confirm it is 8 words or fewer."
        ),
        expected_output="The final tagline and its confirmed word count.",
        agent=editor,
    )

    crew = Crew(agents=[editor], tasks=[task])
    print(crew.kickoff())


# ====================================================================
# 7. STRUCTURED OUTPUT — Get a validated Pydantic object back
# ====================================================================
def structured_output_crew():
    """Force a task's output to match a Pydantic schema."""

    from pydantic import BaseModel

    class Contact(BaseModel):
        name: str
        company: str
        role: str
        email: str

    extractor = Agent(
        role="Data Extractor",
        goal="Pull structured contact details out of free text",
        backstory="A meticulous parser of messy input.",
        llm=llm,
    )

    task = Task(
        description=(
            "Extract the contact details from this text: "
            "'Hi, I'm Sarah Chen, CTO at NovaTech Solutions — sarah@novatech.io'"
        ),
        expected_output="A Contact object with name, company, role and email.",
        agent=extractor,
        output_pydantic=Contact,  # ← validated, typed output
    )

    crew = Crew(agents=[extractor], tasks=[task])
    result = crew.kickoff()

    # result.pydantic is a typed Contact instance
    contact = result.pydantic
    print(f"{contact.name} — {contact.role} @ {contact.company} ({contact.email})")


# ====================================================================
# 8. INPUTS / TEMPLATING — Reuse one crew with different inputs
# ====================================================================
def crew_with_inputs():
    """Use {placeholders} in your tasks and pass values at kickoff time."""

    analyst = Agent(
        role="Financial Analyst",
        goal="Give a balanced view on any company",
        backstory="A cautious analyst who weighs risk and opportunity.",
        llm=llm,
    )

    task = Task(
        description="Give a short SWOT analysis of {company} in the {sector} sector.",
        expected_output="Four short sections: Strengths, Weaknesses, Opportunities, Threats.",
        agent=analyst,
    )

    crew = Crew(agents=[analyst], tasks=[task])

    # Placeholders are filled from the inputs dict at runtime.
    result = crew.kickoff(inputs={"company": "Tesla", "sector": "automotive"})
    print(result)


# ====================================================================
# 9. BATCH / ASYNC — Run a crew over many inputs
# ====================================================================
def batch_and_async():
    """kickoff_for_each runs the same crew over a list of input dicts."""

    import asyncio

    writer = Agent(
        role="Slogan Writer",
        goal="Write a punchy slogan for any product",
        backstory="A copywriter with a gift for brevity.",
        llm=worker_llm,
    )

    task = Task(
        description="Write a single catchy slogan for {product}.",
        expected_output="One slogan, no more than 10 words.",
        agent=writer,
    )

    crew = Crew(agents=[writer], tasks=[task])

    # (a) Synchronous batch — one run per input dict:
    inputs = [
        {"product": "a smart water bottle"},
        {"product": "an AI calendar"},
        {"product": "noise-cancelling earbuds"},
    ]
    results = crew.kickoff_for_each(inputs=inputs)
    for r in results:
        print(r)

    # (b) Single async run — for use inside async apps (FastAPI, etc.):
    async def run_once():
        result = await crew.kickoff_async(inputs={"product": "a robot vacuum"})
        print(result)

    asyncio.run(run_once())


# ====================================================================
# 10. FLOWS — Event-driven orchestration with precise control
# ====================================================================
def flow_example():
    """Flows give you conditional, step-by-step control between crews/steps.

    Use a Flow (rather than a plain Crew) when you need branching, loops, or
    explicit state passed between stages — not just a fixed task chain.
    """

    from crewai.flow.flow import Flow, listen, start

    class GreetingFlow(Flow):
        @start()
        def generate_topic(self):
            # Any step can call an LLM, run a crew, or just run plain Python.
            self.state["topic"] = "the history of coffee"
            return self.state["topic"]

        @listen(generate_topic)
        def write_intro(self, topic):
            response = llm.call(f"Write a one-sentence hook about {topic}.")
            self.state["intro"] = response
            return response

    flow = GreetingFlow()
    result = flow.kickoff()
    print(result)


# ====================================================================
# 11. TRIGGER A DEPLOYED CREW — CrewAI AMP (Enterprise) REST API
# ====================================================================
def trigger_deployed_crew():
    """Call a crew you have DEPLOYED to the CrewAI AMP cloud platform.

    This is the same REST API the JavaScript template uses. It is optional and
    only relevant once a crew is deployed — it is NOT needed to run crews
    locally. Set these env vars first:
        CREWAI_API_URL    e.g. https://your-crew-name.crewai.com
        CREWAI_BEARER     the token from the crew's Status tab on the dashboard
    """

    import time
    import requests

    base_url = os.environ["CREWAI_API_URL"].rstrip("/")
    headers = {
        "Authorization": f"Bearer {os.environ['CREWAI_BEARER']}",
        "Content-Type": "application/json",
    }

    # (a) Discover what inputs the deployed crew expects.
    inputs_resp = requests.get(f"{base_url}/inputs", headers=headers, timeout=30)
    inputs_resp.raise_for_status()
    print("Required inputs:", inputs_resp.json())

    # (b) Kick it off — returns a kickoff_id you poll on.
    kickoff_resp = requests.post(
        f"{base_url}/kickoff",
        headers=headers,
        json={
            "inputs": {"topic": "renewable energy", "audience": "executives"},
            "meta": {"requestId": "demo-001", "source": "python-template"},
        },
        timeout=30,
    )
    kickoff_resp.raise_for_status()
    kickoff_id = kickoff_resp.json()["kickoff_id"]
    print(f"Started execution: {kickoff_id}")

    # (c) Poll /status/{kickoff_id} until the run completes.
    while True:
        status_resp = requests.get(
            f"{base_url}/status/{kickoff_id}", headers=headers, timeout=30
        )
        status_resp.raise_for_status()
        data = status_resp.json()
        state = data.get("state")
        print(f"State: {state}")

        if state in ("SUCCESS", "FAILED"):
            print(data.get("result") or data)
            break

        time.sleep(5)  # be gentle with the polling interval


# ====================================================================
# MAIN — Uncomment the example you want to run
# ====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  AI Phoenix — CrewAI SDK Template (Python)  v1.0.0")
    print("  Last Updated: 10 June 2026")
    print("=" * 60)
    print()

    # Uncomment ONE of these to test:

    basic_crew()
    # sequential_crew()
    # hierarchical_crew()
    # mixed_models_crew()
    # crew_with_builtin_tools()      # needs SERPER_API_KEY
    # crew_with_custom_tool()
    # structured_output_crew()
    # crew_with_inputs()
    # batch_and_async()
    # flow_example()
    # trigger_deployed_crew()        # needs a DEPLOYED crew + CREWAI_* env vars
