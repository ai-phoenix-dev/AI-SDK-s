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
║   AI Phoenix — Anthropic Claude SDK Template                     ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   Version:      1.0.0                                            ║
║   Last Updated: 03 March 2026                                    ║
║   Author:       AI Phoenix                                       ║
║   License:      Internal Use                                     ║
║                                                                  ║
║   Description:                                                   ║
║   A practical reference template showing the most common ways    ║
║   to use the Anthropic Python SDK. Copy the section you need     ║
║   into your own project.                                         ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   Setup                                                          ║
║   ─────                                                          ║
║   1. Install the SDK:      pip install anthropic                 ║
║   2. Get an API key:       https://console.anthropic.com         ║
║   3. Set env variable:     export ANTHROPIC_API_KEY="sk-ant-..." ║
║                                                                  ║
║   Available Models (as of March 2026)                            ║
║   ────────────────────────────────────                           ║
║   claude-opus-4-6            — Most intelligent, deep reasoning  ║
║   claude-sonnet-4-5-20250929 — Best all-rounder (recommended)    ║
║   claude-haiku-4-5-20251001  — Fastest & cheapest                ║
║                                                                  ║
║   Docs: https://docs.anthropic.com/en/api                        ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""

import os
import json
import base64
import asyncio
from pathlib import Path

from anthropic import Anthropic, AsyncAnthropic


# ── Configuration ───────────────────────────────────────────────────
# The SDK automatically reads ANTHROPIC_API_KEY from your environment.
# You can also pass it explicitly:
#   client = Anthropic(api_key="sk-ant-...")

client = Anthropic()
async_client = AsyncAnthropic()

MODEL = "claude-sonnet-4-5-20250929"  # Change to your preferred model


# ====================================================================
# 1. BASIC MESSAGE — Single prompt, single response
# ====================================================================
def basic_message():
    """The simplest possible API call."""

    message = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[
            {"role": "user", "content": "What is Claude Code in one sentence?"}
        ],
    )

    # message.content is a list of content blocks
    print(message.content[0].text)
    print(f"Tokens used — input: {message.usage.input_tokens}, output: {message.usage.output_tokens}")


# ====================================================================
# 2. SYSTEM PROMPT — Give Claude a persona or instructions
# ====================================================================
def system_prompt_example():
    """Set a system prompt to control Claude's behaviour."""

    message = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system="You are a senior Python developer. Give concise, production-ready answers with code examples.",
        messages=[
            {"role": "user", "content": "How do I read a CSV file and filter rows where the 'status' column equals 'active'?"}
        ],
    )

    print(message.content[0].text)


# ====================================================================
# 3. MULTI-TURN CONVERSATION — Chat with context
# ====================================================================
def multi_turn_conversation():
    """Send a conversation history for context-aware responses."""

    messages = [
        {"role": "user", "content": "I'm building a SaaS app for project management."},
        {"role": "assistant", "content": "That sounds great! What tech stack are you considering, and what's your primary target audience?"},
        {"role": "user", "content": "Python backend with React frontend. Targeting small agencies with 5-20 people."},
    ]

    message = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system="You are a startup advisor helping plan an MVP.",
        messages=messages,
    )

    print(message.content[0].text)


# ====================================================================
# 4. STREAMING — Get the response token by token
# ====================================================================
def streaming_response():
    """Stream the response for real-time display (great for UIs)."""

    with client.messages.stream(
        model=MODEL,
        max_tokens=1024,
        messages=[
            {"role": "user", "content": "Write a short poem about coding at 2am."}
        ],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)

    print()  # Newline after stream completes


# ====================================================================
# 5. ASYNC — For web apps, APIs, and concurrent calls
# ====================================================================
async def async_message():
    """Use the async client for non-blocking calls (FastAPI, etc.)."""

    message = await async_client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[
            {"role": "user", "content": "Give me 3 startup ideas in the AI space."}
        ],
    )

    print(message.content[0].text)


# ====================================================================
# 6. IMAGE INPUT — Send an image for Claude to analyse
# ====================================================================
def image_analysis():
    """Send an image (base64 or URL) for vision tasks."""

    # Option A: From a file
    image_path = Path("screenshot.png")
    if image_path.exists():
        image_data = base64.standard_b64encode(image_path.read_bytes()).decode("utf-8")

        message = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": "image/png",
                                "data": image_data,
                            },
                        },
                        {
                            "type": "text",
                            "text": "Describe what you see in this image.",
                        },
                    ],
                }
            ],
        )

        print(message.content[0].text)
    else:
        print("No image file found — place a 'screenshot.png' in the same directory to test.")

    # Option B: From a URL
    # {
    #     "type": "image",
    #     "source": {
    #         "type": "url",
    #         "url": "https://example.com/photo.jpg",
    #     },
    # }


# ====================================================================
# 7. TOOL USE — Let Claude call your functions
# ====================================================================
def tool_use_example():
    """Define tools (functions) that Claude can call."""

    # Step 1: Define the tools
    tools = [
        {
            "name": "get_weather",
            "description": "Get the current weather for a given location.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "City and country, e.g. 'Cape Town, South Africa'",
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Temperature unit (default: celsius)",
                    },
                },
                "required": ["location"],
            },
        }
    ]

    # Step 2: Send the message with tools available
    message = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        tools=tools,
        messages=[
            {"role": "user", "content": "What's the weather like in Cape Town right now?"}
        ],
    )

    # Step 3: Check if Claude wants to use a tool
    for block in message.content:
        if block.type == "tool_use":
            tool_name = block.name
            tool_input = block.input
            tool_use_id = block.id

            print(f"Claude wants to call: {tool_name}({json.dumps(tool_input)})")

            # Step 4: Execute the tool yourself and return the result
            # (In production, you'd call your actual weather API here)
            fake_result = {"temperature": 22, "unit": "celsius", "condition": "Partly cloudy"}

            # Step 5: Send the tool result back to Claude
            follow_up = client.messages.create(
                model=MODEL,
                max_tokens=1024,
                tools=tools,
                messages=[
                    {"role": "user", "content": "What's the weather like in Cape Town right now?"},
                    {"role": "assistant", "content": message.content},
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "tool_result",
                                "tool_use_id": tool_use_id,
                                "content": json.dumps(fake_result),
                            }
                        ],
                    },
                ],
            )

            print(follow_up.content[0].text)

        elif block.type == "text":
            print(block.text)


# ====================================================================
# 8. EXTENDED THINKING — Deep reasoning for complex tasks
# ====================================================================
def extended_thinking():
    """Enable extended thinking for complex reasoning tasks."""

    message = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        thinking={
            "type": "enabled",
            "budget_tokens": 10000,  # How many tokens Claude can use to "think"
        },
        messages=[
            {
                "role": "user",
                "content": "Design a database schema for a multi-tenant SaaS project management app. Consider permissions, teams, projects, tasks, and audit logging.",
            }
        ],
    )

    # The response may contain both thinking and text blocks
    for block in message.content:
        if block.type == "thinking":
            print("=== Claude's Thinking ===")
            print(block.thinking[:500] + "..." if len(block.thinking) > 500 else block.thinking)
            print()
        elif block.type == "text":
            print("=== Claude's Response ===")
            print(block.text)


# ====================================================================
# 9. STRUCTURED OUTPUT — Get JSON back reliably
# ====================================================================
def structured_output():
    """Ask Claude to return structured JSON data."""

    message = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=(
            "You are a data extraction assistant. "
            "Always respond with valid JSON only — no markdown, no explanation, no backticks."
        ),
        messages=[
            {
                "role": "user",
                "content": (
                    "Extract the following from this text into JSON with keys "
                    "'name', 'company', 'role', 'email':\n\n"
                    "Hi, I'm Sarah Chen. I'm the CTO at NovaTech Solutions. "
                    "You can reach me at sarah@novatech.io."
                ),
            }
        ],
    )

    raw = message.content[0].text

    try:
        data = json.loads(raw)
        print(json.dumps(data, indent=2))
    except json.JSONDecodeError:
        print(f"Failed to parse JSON: {raw}")


# ====================================================================
# 10. ERROR HANDLING — Production-ready patterns
# ====================================================================
def robust_api_call():
    """Handle common errors gracefully."""

    import anthropic

    try:
        message = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            messages=[
                {"role": "user", "content": "Hello!"}
            ],
        )
        print(message.content[0].text)

    except anthropic.AuthenticationError:
        print("Invalid API key. Check your ANTHROPIC_API_KEY environment variable.")

    except anthropic.RateLimitError:
        print("Rate limit hit. Wait a moment and retry.")

    except anthropic.APIStatusError as e:
        print(f"API error {e.status_code}: {e.message}")

    except anthropic.APIConnectionError:
        print("Could not connect to the Anthropic API. Check your internet connection.")


# ====================================================================
# 11. MULTIPLE PARALLEL CALLS — Async batch processing
# ====================================================================
async def parallel_calls():
    """Run multiple API calls concurrently for speed."""

    prompts = [
        "Summarise the benefits of TypeScript in 2 sentences.",
        "Summarise the benefits of Rust in 2 sentences.",
        "Summarise the benefits of Go in 2 sentences.",
    ]

    async def ask(prompt: str) -> str:
        message = await async_client.messages.create(
            model=MODEL,
            max_tokens=256,
            messages=[{"role": "user", "content": prompt}],
        )
        return message.content[0].text

    # Run all calls at the same time
    results = await asyncio.gather(*[ask(p) for p in prompts])

    for prompt, result in zip(prompts, results):
        print(f"Q: {prompt}")
        print(f"A: {result}\n")


# ====================================================================
# MAIN — Uncomment the example you want to run
# ====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  AI Phoenix — Anthropic Claude SDK Template  v1.0.0")
    print("  Last Updated: 03 March 2026")
    print("=" * 60)
    print()

    # Uncomment ONE of these to test:

    basic_message()
    # system_prompt_example()
    # multi_turn_conversation()
    # streaming_response()
    # asyncio.run(async_message())
    # image_analysis()
    # tool_use_example()
    # extended_thinking()
    # structured_output()
    # robust_api_call()
    # asyncio.run(parallel_calls())
