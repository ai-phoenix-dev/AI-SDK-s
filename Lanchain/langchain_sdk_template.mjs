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
 * ║   AI Phoenix — LangChain SDK Template (JavaScript)               ║
 * ║                                                                  ║
 * ╠══════════════════════════════════════════════════════════════════╣
 * ║                                                                  ║
 * ║   Version:      1.0.0                                            ║
 * ║   Last Updated: 12 June 2026                                    ║
 * ║   Author:       AI Phoenix                                       ║
 * ║   License:      Internal Use                                     ║
 * ║                                                                  ║
 * ║   Description:                                                   ║
 * ║   A practical reference template for LangChain.js (v1.x),        ║
 * ║   wired to use Claude as the underlying LLM. Unlike CrewAI,      ║
 * ║   LangChain has a FIRST-CLASS JavaScript library — this is the   ║
 * ║   full framework, not a REST wrapper.                            ║
 * ║                                                                  ║
 * ╠══════════════════════════════════════════════════════════════════╣
 * ║                                                                  ║
 * ║   Setup                                                          ║
 * ║   ─────                                                          ║
 * ║   1. Node 18+ and:                                               ║
 * ║        npm install langchain @langchain/core \                   ║
 * ║                    @langchain/anthropic zod                      ║
 * ║   2. Claude key:    https://console.anthropic.com                ║
 * ║   3. Set env var:   export ANTHROPIC_API_KEY="sk-ant-..."        ║
 * ║                                                                  ║
 * ║   How it works                                                   ║
 * ║   ────────────                                                   ║
 * ║   The framework is FREE and runs ENTIRELY on your machine.       ║
 * ║   ChatAnthropic is a thin wrapper over the official              ║
 * ║   @anthropic-ai/sdk, calling Claude with YOUR key, billed per    ║
 * ║   token by Anthropic. No LangChain/LangSmith account needed.     ║
 * ║                                                                  ║
 * ║   Claude model strings (bare Anthropic IDs)                      ║
 * ║   ─────────────────────────────────────────                      ║
 * ║   claude-opus-4-8     — deepest reasoning                        ║
 * ║   claude-sonnet-4-6   — best all-rounder                         ║
 * ║   claude-haiku-4-5    — fastest & cheapest                       ║
 * ║                                                                  ║
 * ║   Docs: https://docs.langchain.com                               ║
 * ║                                                                  ║
 * ╚══════════════════════════════════════════════════════════════════╝
 */

import { ChatAnthropic } from "@langchain/anthropic";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";
import { tool } from "@langchain/core/tools";
import { createAgent } from "langchain";
import { z } from "zod";

// ── Configuration ───────────────────────────────────────────────────
// ChatAnthropic reads ANTHROPIC_API_KEY from the environment.
// Note: do NOT set temperature/topP if you want to be able to swap in
// claude-opus-4-8 — newer Opus models reject sampling parameters.

const model = new ChatAnthropic({
  model: "claude-sonnet-4-6", // Change to your preferred model
  maxTokens: 4096,
});

// A cheaper model for high-volume worker steps.
const workerModel = new ChatAnthropic({ model: "claude-haiku-4-5", maxTokens: 1024 });


// ====================================================================
// 1. BASIC INVOKE — One prompt in, one response out
// ====================================================================
async function basicInvoke() {
  const response = await model.invoke("Explain what LangChain is in two sentences.");

  console.log(response.content);
  // Token accounting is on usage_metadata:
  console.log("\nUsage:", response.usage_metadata);
}


// ====================================================================
// 2. SYSTEM PROMPT — Role-tagged messages
// ====================================================================
async function systemPrompt() {
  const response = await model.invoke([
    { role: "system", content: "You are a pirate. Answer everything in pirate speak." },
    { role: "user", content: "What is a vector database?" },
  ]);
  console.log(response.content);
}


// ====================================================================
// 3. STREAMING — Print tokens as they arrive
// ====================================================================
async function streaming() {
  const stream = await model.stream("Write a four-line poem about the ocean.");

  for await (const chunk of stream) {
    // chunk.content is a string for plain text responses
    process.stdout.write(String(chunk.content));
  }
  console.log();
}


// ====================================================================
// 4. LCEL CHAIN — prompt.pipe(model).pipe(parser)
// ====================================================================
async function lcelChain() {
  const prompt = ChatPromptTemplate.fromMessages([
    ["system", "You translate {inputLanguage} to {outputLanguage}."],
    ["human", "{text}"],
  ]);

  const chain = prompt.pipe(model).pipe(new StringOutputParser()); // ← the pipeline

  const result = await chain.invoke({
    inputLanguage: "English",
    outputLanguage: "French",
    text: "The meeting is at three o'clock tomorrow.",
  });
  console.log(result); // already a plain string thanks to the parser
}


// ====================================================================
// 5. STRUCTURED OUTPUT — Get a validated, typed object back (Zod)
// ====================================================================
async function structuredOutput() {
  const contactSchema = z.object({
    name: z.string().describe("Full name"),
    company: z.string(),
    role: z.string(),
    email: z.string(),
  });

  const extractor = model.withStructuredOutput(contactSchema);

  const contact = await extractor.invoke(
    "Hi, I'm Sarah Chen, CTO at NovaTech Solutions — sarah@novatech.io"
  );
  // contact is a parsed object, not a string
  console.log(`${contact.name} — ${contact.role} @ ${contact.company} (${contact.email})`);
}


// ====================================================================
// 6. AGENT WITH TOOLS — createAgent handles the tool loop (v1.0 API)
// ====================================================================
async function agentWithTools() {
  // Tools are functions + a Zod schema; LangChain generates the JSON schema.
  const getWeather = tool(
    async ({ city }) => `It is sunny and 22°C in ${city}.`,
    {
      name: "get_weather",
      description: "Get the current weather for a city.",
      schema: z.object({ city: z.string().describe("City name") }),
    }
  );

  const wordCount = tool(
    async ({ text }) => String(text.split(/\s+/).length),
    {
      name: "word_count",
      description: "Count the number of words in the given text.",
      schema: z.object({ text: z.string() }),
    }
  );

  const agent = createAgent({
    model, // or the string shorthand "anthropic:claude-sonnet-4-6"
    tools: [getWeather, wordCount],
    systemPrompt: "You are a concise, helpful assistant.",
  });

  const result = await agent.invoke({
    messages: [{ role: "user", content: "Weather in Cape Town, in 8 words or fewer?" }],
  });
  console.log(result.messages.at(-1).content);
}


// ====================================================================
// 7. MIX MODELS BY STEP — The core cost-optimization pattern
// ====================================================================
async function mixedModelsChain() {
  // Step 1: Haiku classifies — cheap and fast.
  const classify = ChatPromptTemplate.fromTemplate(
    "Classify the sentiment of this review as positive/negative/mixed, one word only: {review}"
  )
    .pipe(workerModel) // claude-haiku — high volume, low cost
    .pipe(new StringOutputParser());

  // Step 2: A stronger model writes the customer reply.
  const respond = ChatPromptTemplate.fromTemplate(
    "Write a short, professional reply to a {sentiment} product review."
  )
    .pipe(new ChatAnthropic({ model: "claude-opus-4-8", maxTokens: 2048 })) // premium step
    .pipe(new StringOutputParser());

  const review = "Arrived late and the box was damaged, but the product itself is great.";
  const sentiment = await classify.invoke({ review });
  console.log(`Sentiment: ${sentiment}\n`);
  console.log(await respond.invoke({ sentiment }));
}


// ====================================================================
// 8. BATCH — Run many prompts concurrently
// ====================================================================
async function batchCalls() {
  const slogans = await workerModel.batch([
    "Write a slogan for a smart water bottle. Max 8 words.",
    "Write a slogan for an AI calendar. Max 8 words.",
    "Write a slogan for noise-cancelling earbuds. Max 8 words.",
  ]);
  for (const s of slogans) console.log(s.content);
}


// ====================================================================
// 9. EXPRESS ENDPOINT — Put a chain behind your own HTTP API
// ====================================================================
//
// import express from "express";
// const app = express();
// app.use(express.json());
//
// const summarise = ChatPromptTemplate.fromTemplate(
//   "Summarise in 3 bullet points:\n\n{text}"
// )
//   .pipe(model)
//   .pipe(new StringOutputParser());
//
// app.post("/summarise", async (req, res) => {
//   try {
//     res.json({ summary: await summarise.invoke({ text: req.body.text }) });
//   } catch (err) {
//     res.status(500).json({ error: err.message });
//   }
// });
//
// app.listen(3000, () => console.log("Listening on http://localhost:3000"));


// ====================================================================
// MAIN — Uncomment the example you want to run
// ====================================================================
async function main() {
  console.log("=".repeat(60));
  console.log("  AI Phoenix — LangChain SDK Template (JavaScript)  v1.0.0");
  console.log("  Last Updated: 12 June 2026");
  console.log("=".repeat(60));
  console.log();

  if (!process.env.ANTHROPIC_API_KEY) {
    console.log("Set ANTHROPIC_API_KEY before running these examples.");
    return;
  }

  // Uncomment ONE of these to test:

  await basicInvoke();
  // await systemPrompt();
  // await streaming();
  // await lcelChain();
  // await structuredOutput();
  // await agentWithTools();
  // await mixedModelsChain();
  // await batchCalls();
}

main().catch((err) => {
  console.error("Error:", err.message);
  process.exitCode = 1;
});
