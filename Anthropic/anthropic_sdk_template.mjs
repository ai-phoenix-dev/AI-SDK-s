/**
 * ╔══════════════════════════════════════════════════════════════════╗
 * ║                                                                  ║
 * ║   ██████╗ ██╗  ██╗ ██████╗ ███████╗███╗   ██╗██╗██╗  ██╗       ║
 * ║   ██╔══██╗██║  ██║██╔═══██╗██╔════╝████╗  ██║██║╚██╗██╔╝       ║
 * ║   ██████╔╝███████║██║   ██║█████╗  ██╔██╗ ██║██║ ╚███╔╝        ║
 * ║   ██╔═══╝ ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║██║ ██╔██╗        ║
 * ║   ██║     ██║  ██║╚██████╔╝███████╗██║ ╚████║██║██╔╝ ██╗       ║
 * ║   ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝╚═╝  ╚═╝       ║
 * ║                                                                  ║
 * ║   AI Phoenix — Anthropic Claude SDK Template (JavaScript)        ║
 * ║                                                                  ║
 * ╠══════════════════════════════════════════════════════════════════╣
 * ║                                                                  ║
 * ║   Version:      1.0.0                                            ║
 * ║   Last Updated: 03 March 2026                                    ║
 * ║   Author:       AI Phoenix                                       ║
 * ║   License:      Internal Use                                     ║
 * ║                                                                  ║
 * ║   Description:                                                   ║
 * ║   A practical reference template showing the most common ways    ║
 * ║   to use the Anthropic JavaScript/TypeScript SDK. Copy the       ║
 * ║   section you need into your own project.                        ║
 * ║                                                                  ║
 * ╠══════════════════════════════════════════════════════════════════╣
 * ║                                                                  ║
 * ║   Setup                                                          ║
 * ║   ─────                                                          ║
 * ║   1. Install the SDK:      npm install @anthropic-ai/sdk         ║
 * ║   2. Get an API key:       https://console.anthropic.com         ║
 * ║   3. Set env variable:     export ANTHROPIC_API_KEY="sk-ant-..." ║
 * ║                                                                  ║
 * ║   Available Models (as of March 2026)                            ║
 * ║   ────────────────────────────────────                           ║
 * ║   claude-opus-4-6            — Most intelligent, deep reasoning  ║
 * ║   claude-sonnet-4-5-20250929 — Best all-rounder (recommended)    ║
 * ║   claude-haiku-4-5-20251001  — Fastest & cheapest                ║
 * ║                                                                  ║
 * ║   Docs: https://docs.anthropic.com/en/api                        ║
 * ║                                                                  ║
 * ╚══════════════════════════════════════════════════════════════════╝
 */

import Anthropic from "@anthropic-ai/sdk";
import fs from "fs";
import path from "path";

// ── Configuration ───────────────────────────────────────────────────
// The SDK automatically reads ANTHROPIC_API_KEY from your environment.
// You can also pass it explicitly:
//   const client = new Anthropic({ apiKey: "sk-ant-..." });

const client = new Anthropic();

const MODEL = "claude-sonnet-4-5-20250929"; // Change to your preferred model


// ====================================================================
// 1. BASIC MESSAGE — Single prompt, single response
// ====================================================================
async function basicMessage() {
  const message = await client.messages.create({
    model: MODEL,
    max_tokens: 1024,
    messages: [
      { role: "user", content: "What is Claude Code in one sentence?" },
    ],
  });

  // message.content is an array of content blocks
  console.log(message.content[0].text);
  console.log(
    `Tokens used — input: ${message.usage.input_tokens}, output: ${message.usage.output_tokens}`
  );
}


// ====================================================================
// 2. SYSTEM PROMPT — Give Claude a persona or instructions
// ====================================================================
async function systemPromptExample() {
  const message = await client.messages.create({
    model: MODEL,
    max_tokens: 1024,
    system:
      "You are a senior JavaScript developer. Give concise, production-ready answers with code examples.",
    messages: [
      {
        role: "user",
        content:
          "How do I read a JSON file and filter items where the 'status' field equals 'active'?",
      },
    ],
  });

  console.log(message.content[0].text);
}


// ====================================================================
// 3. MULTI-TURN CONVERSATION — Chat with context
// ====================================================================
async function multiTurnConversation() {
  const messages = [
    {
      role: "user",
      content: "I'm building a SaaS app for project management.",
    },
    {
      role: "assistant",
      content:
        "That sounds great! What tech stack are you considering, and what's your primary target audience?",
    },
    {
      role: "user",
      content:
        "Node.js backend with React frontend. Targeting small agencies with 5-20 people.",
    },
  ];

  const message = await client.messages.create({
    model: MODEL,
    max_tokens: 2048,
    system: "You are a startup advisor helping plan an MVP.",
    messages,
  });

  console.log(message.content[0].text);
}


// ====================================================================
// 4. STREAMING — Get the response token by token
// ====================================================================
async function streamingResponse() {
  const stream = client.messages.stream({
    model: MODEL,
    max_tokens: 1024,
    messages: [
      { role: "user", content: "Write a short poem about coding at 2am." },
    ],
  });

  // Option A: Listen to text events
  stream.on("text", (text) => {
    process.stdout.write(text);
  });

  // Wait for the stream to finish
  const finalMessage = await stream.finalMessage();
  console.log(); // Newline after stream
  console.log(
    `Total tokens — input: ${finalMessage.usage.input_tokens}, output: ${finalMessage.usage.output_tokens}`
  );
}


// ====================================================================
// 5. STREAMING (ASYNC ITERATOR) — Alternative streaming pattern
// ====================================================================
async function streamingWithAsyncIterator() {
  const stream = await client.messages.create({
    model: MODEL,
    max_tokens: 1024,
    stream: true,
    messages: [
      { role: "user", content: "Give me 3 tips for writing clean JavaScript." },
    ],
  });

  for await (const event of stream) {
    if (
      event.type === "content_block_delta" &&
      event.delta.type === "text_delta"
    ) {
      process.stdout.write(event.delta.text);
    }
  }

  console.log(); // Newline after stream
}


// ====================================================================
// 6. IMAGE INPUT — Send an image for Claude to analyse
// ====================================================================
async function imageAnalysis() {
  const imagePath = path.join(process.cwd(), "screenshot.png");

  if (fs.existsSync(imagePath)) {
    // Read and base64 encode the image
    const imageData = fs.readFileSync(imagePath).toString("base64");

    const message = await client.messages.create({
      model: MODEL,
      max_tokens: 1024,
      messages: [
        {
          role: "user",
          content: [
            {
              type: "image",
              source: {
                type: "base64",
                media_type: "image/png",
                data: imageData,
              },
            },
            {
              type: "text",
              text: "Describe what you see in this image.",
            },
          ],
        },
      ],
    });

    console.log(message.content[0].text);
  } else {
    console.log(
      "No image file found — place a 'screenshot.png' in the same directory to test."
    );
  }

  // Option B: From a URL
  // {
  //   type: "image",
  //   source: {
  //     type: "url",
  //     url: "https://example.com/photo.jpg",
  //   },
  // }
}


// ====================================================================
// 7. TOOL USE — Let Claude call your functions
// ====================================================================
async function toolUseExample() {
  // Step 1: Define the tools
  const tools = [
    {
      name: "get_weather",
      description: "Get the current weather for a given location.",
      input_schema: {
        type: "object",
        properties: {
          location: {
            type: "string",
            description: "City and country, e.g. 'Cape Town, South Africa'",
          },
          unit: {
            type: "string",
            enum: ["celsius", "fahrenheit"],
            description: "Temperature unit (default: celsius)",
          },
        },
        required: ["location"],
      },
    },
  ];

  // Step 2: Send the message with tools available
  const message = await client.messages.create({
    model: MODEL,
    max_tokens: 1024,
    tools,
    messages: [
      {
        role: "user",
        content: "What's the weather like in Cape Town right now?",
      },
    ],
  });

  // Step 3: Check if Claude wants to use a tool
  for (const block of message.content) {
    if (block.type === "tool_use") {
      const { name: toolName, input: toolInput, id: toolUseId } = block;

      console.log(`Claude wants to call: ${toolName}(${JSON.stringify(toolInput)})`);

      // Step 4: Execute the tool yourself and return the result
      // (In production, you'd call your actual weather API here)
      const fakeResult = {
        temperature: 22,
        unit: "celsius",
        condition: "Partly cloudy",
      };

      // Step 5: Send the tool result back to Claude
      const followUp = await client.messages.create({
        model: MODEL,
        max_tokens: 1024,
        tools,
        messages: [
          {
            role: "user",
            content: "What's the weather like in Cape Town right now?",
          },
          { role: "assistant", content: message.content },
          {
            role: "user",
            content: [
              {
                type: "tool_result",
                tool_use_id: toolUseId,
                content: JSON.stringify(fakeResult),
              },
            ],
          },
        ],
      });

      console.log(followUp.content[0].text);
    } else if (block.type === "text") {
      console.log(block.text);
    }
  }
}


// ====================================================================
// 8. EXTENDED THINKING — Deep reasoning for complex tasks
// ====================================================================
async function extendedThinking() {
  const message = await client.messages.create({
    model: MODEL,
    max_tokens: 16000,
    thinking: {
      type: "enabled",
      budget_tokens: 10000, // How many tokens Claude can use to "think"
    },
    messages: [
      {
        role: "user",
        content:
          "Design a database schema for a multi-tenant SaaS project management app. Consider permissions, teams, projects, tasks, and audit logging.",
      },
    ],
  });

  // The response may contain both thinking and text blocks
  for (const block of message.content) {
    if (block.type === "thinking") {
      console.log("=== Claude's Thinking ===");
      console.log(
        block.thinking.length > 500
          ? block.thinking.slice(0, 500) + "..."
          : block.thinking
      );
      console.log();
    } else if (block.type === "text") {
      console.log("=== Claude's Response ===");
      console.log(block.text);
    }
  }
}


// ====================================================================
// 9. STRUCTURED OUTPUT — Get JSON back reliably
// ====================================================================
async function structuredOutput() {
  const message = await client.messages.create({
    model: MODEL,
    max_tokens: 1024,
    system:
      "You are a data extraction assistant. Always respond with valid JSON only — no markdown, no explanation, no backticks.",
    messages: [
      {
        role: "user",
        content: `Extract the following from this text into JSON with keys 'name', 'company', 'role', 'email':

Hi, I'm Sarah Chen. I'm the CTO at NovaTech Solutions. You can reach me at sarah@novatech.io.`,
      },
    ],
  });

  const raw = message.content[0].text;

  try {
    const data = JSON.parse(raw);
    console.log(JSON.stringify(data, null, 2));
  } catch {
    console.log(`Failed to parse JSON: ${raw}`);
  }
}


// ====================================================================
// 10. ERROR HANDLING — Production-ready patterns
// ====================================================================
async function robustApiCall() {
  try {
    const message = await client.messages.create({
      model: MODEL,
      max_tokens: 1024,
      messages: [{ role: "user", content: "Hello!" }],
    });

    console.log(message.content[0].text);
  } catch (error) {
    if (error instanceof Anthropic.AuthenticationError) {
      console.error(
        "Invalid API key. Check your ANTHROPIC_API_KEY environment variable."
      );
    } else if (error instanceof Anthropic.RateLimitError) {
      console.error("Rate limit hit. Wait a moment and retry.");
    } else if (error instanceof Anthropic.APIError) {
      console.error(`API error ${error.status}: ${error.message}`);
    } else {
      console.error("Unexpected error:", error.message);
    }
  }
}


// ====================================================================
// 11. MULTIPLE PARALLEL CALLS — Concurrent batch processing
// ====================================================================
async function parallelCalls() {
  const prompts = [
    "Summarise the benefits of TypeScript in 2 sentences.",
    "Summarise the benefits of Rust in 2 sentences.",
    "Summarise the benefits of Go in 2 sentences.",
  ];

  const ask = async (prompt) => {
    const message = await client.messages.create({
      model: MODEL,
      max_tokens: 256,
      messages: [{ role: "user", content: prompt }],
    });
    return message.content[0].text;
  };

  // Run all calls at the same time
  const results = await Promise.all(prompts.map((p) => ask(p)));

  prompts.forEach((prompt, i) => {
    console.log(`Q: ${prompt}`);
    console.log(`A: ${results[i]}\n`);
  });
}


// ====================================================================
// 12. EXPRESS.JS INTEGRATION — Simple API endpoint example
// ====================================================================
/*
  Uncomment and install express to use:  npm install express

  import express from "express";
  const app = express();
  app.use(express.json());

  app.post("/api/chat", async (req, res) => {
    try {
      const { message, history = [] } = req.body;

      const messages = [
        ...history,
        { role: "user", content: message },
      ];

      const response = await client.messages.create({
        model: MODEL,
        max_tokens: 2048,
        system: "You are a helpful assistant for our product.",
        messages,
      });

      res.json({
        reply: response.content[0].text,
        usage: response.usage,
      });
    } catch (error) {
      console.error("Chat error:", error);
      res.status(500).json({ error: "Something went wrong" });
    }
  });

  app.listen(3000, () => console.log("Server running on port 3000"));
*/


// ====================================================================
// 13. STREAMING API ENDPOINT — Server-Sent Events for frontends
// ====================================================================
/*
  Uncomment and install express to use:  npm install express

  import express from "express";
  const app = express();
  app.use(express.json());

  app.post("/api/chat/stream", async (req, res) => {
    const { message } = req.body;

    // Set headers for Server-Sent Events
    res.setHeader("Content-Type", "text/event-stream");
    res.setHeader("Cache-Control", "no-cache");
    res.setHeader("Connection", "keep-alive");

    const stream = client.messages.stream({
      model: MODEL,
      max_tokens: 2048,
      messages: [{ role: "user", content: message }],
    });

    stream.on("text", (text) => {
      res.write(`data: ${JSON.stringify({ text })}\n\n`);
    });

    stream.on("end", () => {
      res.write(`data: ${JSON.stringify({ done: true })}\n\n`);
      res.end();
    });

    stream.on("error", (error) => {
      res.write(`data: ${JSON.stringify({ error: error.message })}\n\n`);
      res.end();
    });
  });

  app.listen(3000, () => console.log("Streaming server on port 3000"));
*/


// ====================================================================
// MAIN — Uncomment the example you want to run
// ====================================================================
async function main() {
  console.log("=".repeat(60));
  console.log("  AI Phoenix — Anthropic Claude SDK Template (JS)  v1.0.0");
  console.log("  Last Updated: 03 March 2026");
  console.log("=".repeat(60));
  console.log();

  // Uncomment ONE of these to test:

  await basicMessage();
  // await systemPromptExample();
  // await multiTurnConversation();
  // await streamingResponse();
  // await streamingWithAsyncIterator();
  // await imageAnalysis();
  // await toolUseExample();
  // await extendedThinking();
  // await structuredOutput();
  // await robustApiCall();
  // await parallelCalls();
}

main().catch(console.error);
