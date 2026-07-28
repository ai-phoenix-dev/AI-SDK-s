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
║   AI Phoenix — LangChain SDK Template (Python)                   ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   Version:      1.0.0                                            ║
║   Last Updated: 12 June 2026                                    ║
║   Author:       AI Phoenix                                       ║
║   License:      Internal Use                                     ║
║                                                                  ║
║   Description:                                                   ║
║   A practical reference template for LangChain (v1.x), wired     ║
║   to use Claude as the underlying LLM. Copy the section you      ║
║   need into your own project.                                    ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   Setup                                                          ║
║   ─────                                                          ║
║   1. Install:        pip install langchain langchain-anthropic   ║
║   2. Claude key:     https://console.anthropic.com               ║
║   3. Set env vars:   export ANTHROPIC_API_KEY="sk-ant-..."       ║
║                                                                  ║
║   How it works                                                   ║
║   ────────────                                                   ║
║   The framework is FREE and runs ENTIRELY on your machine.       ║
║   It has no intelligence of its own — ChatAnthropic is a thin    ║
║   wrapper over the official anthropic SDK, calling Claude with   ║
║   YOUR key, billed per token by Anthropic. No LangChain/         ║
║   LangSmith account is needed to run anything here.              ║
║                                                                  ║
║   Claude model strings (bare Anthropic IDs)                      ║
║   ─────────────────────────────────────────                      ║
║   claude-opus-4-8     — deepest reasoning                        ║
║   claude-sonnet-4-6   — best all-rounder                         ║
║   claude-haiku-4-5    — fastest & cheapest                       ║
║                                                                  ║
║   Docs: https://docs.langchain.com                               ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""

from langchain_anthropic import ChatAnthropic


# ── Configuration ───────────────────────────────────────────────────
# ChatAnthropic reads ANTHROPIC_API_KEY from the environment.
# Note: do NOT set temperature/top_p if you want to be able to swap in
# claude-opus-4-8 — newer Opus models reject sampling parameters.

model = ChatAnthropic(
    model="claude-sonnet-4-6",  # Change to your preferred model
    max_tokens=4096,
)

# A cheaper model for high-volume worker steps (see example 9).
worker_model = ChatAnthropic(model="claude-haiku-4-5", max_tokens=1024)


# ====================================================================
# 1. BASIC INVOKE — One prompt in, one response out
# ====================================================================
def basic_invoke():
    """The simplest possible call: a plain string prompt."""

    response = model.invoke("Explain what LangChain is in two sentences.")

    print(response.content)
    # Token accounting is on usage_metadata:
    print(f"\nUsage: {response.usage_metadata}")


# ====================================================================
# 2. SYSTEM PROMPT + MESSAGE TYPES — Structured conversations
# ====================================================================
def system_prompt_and_messages():
    """Messages are role-tagged. Use message objects or simple dicts."""

    from langchain_core.messages import HumanMessage, SystemMessage

    messages = [
        SystemMessage("You are a pirate. Answer everything in pirate speak."),
        HumanMessage("What is a vector database?"),
    ]
    # Equivalent dict form: [{"role": "system", "content": "..."}, ...]

    response = model.invoke(messages)
    print(response.content)


# ====================================================================
# 3. STREAMING — Print tokens as they arrive
# ====================================================================
def streaming():
    """stream() yields AIMessageChunk objects with partial content."""

    for chunk in model.stream("Write a four-line poem about the ocean."):
        print(chunk.content, end="", flush=True)
    print()


# ====================================================================
# 4. LCEL CHAIN — prompt | model | parser
# ====================================================================
def lcel_chain():
    """The pipe operator composes runnables into a reusable pipeline."""

    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You translate {input_language} to {output_language}."),
        ("human", "{text}"),
    ])

    chain = prompt | model | StrOutputParser()  # ← the pipeline

    result = chain.invoke({
        "input_language": "English",
        "output_language": "French",
        "text": "The meeting is at three o'clock tomorrow.",
    })
    print(result)  # already a plain string thanks to the parser


# ====================================================================
# 5. STRUCTURED OUTPUT — Get a validated Pydantic object back
# ====================================================================
def structured_output():
    """with_structured_output() returns typed, schema-validated data."""

    from pydantic import BaseModel, Field

    class Contact(BaseModel):
        """Contact details extracted from free text."""
        name: str = Field(description="Full name")
        company: str
        role: str
        email: str

    extractor = model.with_structured_output(Contact)

    contact = extractor.invoke(
        "Hi, I'm Sarah Chen, CTO at NovaTech Solutions — sarah@novatech.io"
    )
    # contact is a typed Contact instance, not a string
    print(f"{contact.name} — {contact.role} @ {contact.company} ({contact.email})")


# ====================================================================
# 6. TOOL CALLING (MANUAL LOOP) — See exactly how tools work
# ====================================================================
def manual_tool_calling():
    """bind_tools() + a hand-written loop. Use create_agent (example 7)
    in real code — this shows what it does under the hood."""

    from langchain_core.messages import HumanMessage, ToolMessage
    from langchain_core.tools import tool

    @tool
    def get_weather(city: str) -> str:
        """Get the current weather for a city."""
        return f"It is sunny and 22°C in {city}."

    model_with_tools = model.bind_tools([get_weather])

    messages = [HumanMessage("What's the weather in Cape Town?")]
    ai_msg = model_with_tools.invoke(messages)
    messages.append(ai_msg)

    # Claude responded with tool calls — execute them and send results back.
    for tool_call in ai_msg.tool_calls:
        result = get_weather.invoke(tool_call)  # runs the function
        messages.append(result)  # ToolMessage with the matching call id

    final = model_with_tools.invoke(messages)
    print(final.content)


# ====================================================================
# 7. AGENT — create_agent handles the tool loop for you (v1.0 API)
# ====================================================================
def agent_basic():
    """The LangChain 1.0 agent: one entry point, built on LangGraph."""

    from langchain.agents import create_agent
    from langchain_core.tools import tool

    @tool
    def get_weather(city: str) -> str:
        """Get the current weather for a city."""
        return f"It is sunny and 22°C in {city}."

    @tool
    def word_count(text: str) -> int:
        """Count the number of words in the given text."""
        return len(text.split())

    agent = create_agent(
        model=model,  # or the string shorthand "anthropic:claude-sonnet-4-6"
        tools=[get_weather, word_count],
        system_prompt="You are a concise, helpful assistant.",
    )

    result = agent.invoke(
        {"messages": [{"role": "user", "content": "Weather in Cape Town, in 8 words or fewer?"}]}
    )
    print(result["messages"][-1].content)


# ====================================================================
# 8. AGENT WITH MEMORY — Multi-turn conversations via a checkpointer
# ====================================================================
def agent_with_memory():
    """A checkpointer persists state; thread_id selects the conversation."""

    from langchain.agents import create_agent
    from langgraph.checkpoint.memory import InMemorySaver

    agent = create_agent(
        model=model,
        tools=[],
        system_prompt="You are a helpful assistant.",
        checkpointer=InMemorySaver(),  # swap for a DB-backed saver in prod
    )

    config = {"configurable": {"thread_id": "conversation-1"}}

    agent.invoke(
        {"messages": [{"role": "user", "content": "My name is Warrick."}]},
        config,
    )
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "What's my name?"}]},
        config,  # same thread_id → the agent remembers
    )
    print(result["messages"][-1].content)


# ====================================================================
# 9. MIX MODELS BY STEP — The core cost-optimization pattern
# ====================================================================
def mixed_models_chain():
    """Cheap model for volume work, strong model for synthesis."""

    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate

    # Step 1: Haiku classifies/extracts — cheap and fast.
    classify = (
        ChatPromptTemplate.from_template(
            "Classify the sentiment of this review as positive/negative/mixed, "
            "one word only: {review}"
        )
        | worker_model  # claude-haiku — high volume, low cost
        | StrOutputParser()
    )

    # Step 2: A stronger model writes the customer reply.
    respond = (
        ChatPromptTemplate.from_template(
            "Write a short, professional reply to a {sentiment} product review."
        )
        | ChatAnthropic(model="claude-opus-4-8", max_tokens=2048)  # premium step
        | StrOutputParser()
    )

    review = "Arrived late and the box was damaged, but the product itself is great."
    sentiment = classify.invoke({"review": review})
    print(f"Sentiment: {sentiment}\n")
    print(respond.invoke({"sentiment": sentiment}))


# ====================================================================
# 10. PROVIDER-AGNOSTIC INIT — init_chat_model with a provider prefix
# ====================================================================
def provider_agnostic_init():
    """init_chat_model lets the model be a config string — handy when the
    provider should be swappable without code changes."""

    from langchain.chat_models import init_chat_model

    claude = init_chat_model("anthropic:claude-sonnet-4-6", max_tokens=1024)
    print(claude.invoke("Say hello in three languages.").content)


# ====================================================================
# 11. BATCH + ASYNC — Run many prompts efficiently
# ====================================================================
def batch_and_async():
    """batch() parallelises client-side; ainvoke() is for async apps."""

    import asyncio

    # (a) Batch — one call per input, run concurrently:
    slogans = worker_model.batch([
        "Write a slogan for a smart water bottle. Max 8 words.",
        "Write a slogan for an AI calendar. Max 8 words.",
        "Write a slogan for noise-cancelling earbuds. Max 8 words.",
    ])
    for s in slogans:
        print(s.content)

    # (b) Async — for use inside async apps (FastAPI, etc.):
    async def run_once():
        response = await model.ainvoke("Why is the sky blue, in one sentence?")
        print(response.content)

    asyncio.run(run_once())


# ====================================================================
# 12. RAG SKETCH — Retrieval-augmented generation
# ====================================================================
def rag_sketch():
    """Anthropic has NO embeddings API — RAG needs a separate embeddings
    provider. Anthropic recommends Voyage AI:
        pip install langchain-voyageai
        export VOYAGE_API_KEY="pa-..."
    """

    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.vectorstores import InMemoryVectorStore
    from langchain_voyageai import VoyageAIEmbeddings  # needs VOYAGE_API_KEY

    # 1. Embed and index your documents (use a real vector DB in prod).
    vector_store = InMemoryVectorStore(VoyageAIEmbeddings(model="voyage-3.5"))
    vector_store.add_texts([
        "AI Phoenix Ltd is a consultancy specialising in applied AI.",
        "The Starterpack series is AI Phoenix's internal reference documentation.",
        "Claude is Anthropic's family of large language models.",
    ])

    # 2. Retrieve the most relevant chunks for the question.
    question = "What is the Starterpack series?"
    docs = vector_store.similarity_search(question, k=2)
    context = "\n".join(d.page_content for d in docs)

    # 3. Stuff the retrieved context into the prompt.
    chain = (
        ChatPromptTemplate.from_template(
            "Answer using ONLY this context:\n{context}\n\nQuestion: {question}"
        )
        | model
        | StrOutputParser()
    )
    print(chain.invoke({"context": context, "question": question}))


# ====================================================================
# MAIN — Uncomment the example you want to run
# ====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  AI Phoenix — LangChain SDK Template (Python)  v1.0.0")
    print("  Last Updated: 12 June 2026")
    print("=" * 60)
    print()

    # Uncomment ONE of these to test:

    basic_invoke()
    # system_prompt_and_messages()
    # streaming()
    # lcel_chain()
    # structured_output()
    # manual_tool_calling()
    # agent_basic()
    # agent_with_memory()
    # mixed_models_chain()
    # provider_agnostic_init()
    # batch_and_async()
    # rag_sketch()                  # needs VOYAGE_API_KEY + langchain-voyageai
