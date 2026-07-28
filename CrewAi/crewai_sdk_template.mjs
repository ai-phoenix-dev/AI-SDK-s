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
 * ║   AI Phoenix — CrewAI SDK Template (JavaScript)                 ║
 * ║                                                                  ║
 * ╠══════════════════════════════════════════════════════════════════╣
 * ║                                                                  ║
 * ║   Version:      1.0.0                                            ║
 * ║   Last Updated: 10 June 2026                                    ║
 * ║   Author:       AI Phoenix                                       ║
 * ║   License:      Internal Use                                     ║
 * ║                                                                  ║
 * ║   Description:                                                   ║
 * ║   A practical reference template for driving CrewAI from         ║
 * ║   JavaScript/Node.js. Copy the section you need.                 ║
 * ║                                                                  ║
 * ╠══════════════════════════════════════════════════════════════════╣
 * ║                                                                  ║
 * ║   IMPORTANT — read this first                                   ║
 * ║   ──────────────────────────                                    ║
 * ║   CrewAI's framework is PYTHON-ONLY. There is no JavaScript      ║
 * ║   library for building crews. From JS you interact with a crew   ║
 * ║   you have already DEPLOYED to the CrewAI AMP (Enterprise)       ║
 * ║   cloud platform, over its REST API:                             ║
 * ║                                                                  ║
 * ║       GET  /inputs              — list expected inputs           ║
 * ║       POST /kickoff             — start a run, returns id        ║
 * ║       GET  /status/{kickoff_id} — poll status + get result       ║
 * ║                                                                  ║
 * ║   To BUILD a crew, use crewai_sdk_template.py instead. (You can  ║
 * ║   also shell out to a Python crew from Node — see example 6.)    ║
 * ║                                                                  ║
 * ║   Setup                                                          ║
 * ║   ─────                                                          ║
 * ║   1. Node 18+ (built-in fetch). No package needed for the API.   ║
 * ║   2. Deploy a crew on CrewAI AMP; copy its URL + Bearer token    ║
 * ║      from the crew's Status tab on the dashboard.                ║
 * ║   3. Set env vars:                                              ║
 * ║        export CREWAI_API_URL="https://your-crew.crewai.com"      ║
 * ║        export CREWAI_BEARER="your-crew-token"                    ║
 * ║                                                                  ║
 * ║   Docs: https://docs.crewai.com/en/api-reference/introduction    ║
 * ║                                                                  ║
 * ╚══════════════════════════════════════════════════════════════════╝
 */

// ── Configuration ───────────────────────────────────────────────────
const BASE_URL = (process.env.CREWAI_API_URL ?? "").replace(/\/$/, "");
const BEARER = process.env.CREWAI_BEARER ?? "";

// Shared fetch wrapper: attaches auth + JSON headers and surfaces errors.
async function crewaiFetch(method, path, body) {
  const res = await fetch(`${BASE_URL}${path}`, {
    method,
    headers: {
      Authorization: `Bearer ${BEARER}`,
      "Content-Type": "application/json",
    },
    body: body ? JSON.stringify(body) : undefined,
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`CrewAI API ${method} ${path} → ${res.status}: ${text}`);
  }
  return res.json();
}


// ====================================================================
// 1. GET REQUIRED INPUTS — Discover what the deployed crew expects
// ====================================================================
async function getRequiredInputs() {
  const data = await crewaiFetch("GET", "/inputs");
  console.log("Required inputs:", data);
  return data; // e.g. { inputs: ["topic", "audience"] }
}


// ====================================================================
// 2. KICKOFF — Start a run, get a kickoff_id back
// ====================================================================
async function kickoff(inputs) {
  const data = await crewaiFetch("POST", "/kickoff", {
    inputs,
    // Optional metadata echoed back in status — handy for tracing.
    meta: { requestId: "demo-001", source: "node-template" },
  });

  console.log(`Started execution: ${data.kickoff_id}`);
  return data.kickoff_id;
}


// ====================================================================
// 3. CHECK STATUS — Poll a single time for a run's state/result
// ====================================================================
async function checkStatus(kickoffId) {
  const data = await crewaiFetch("GET", `/status/${kickoffId}`);
  console.log(`State: ${data.state}`);
  return data; // { state: "RUNNING" | "SUCCESS" | "FAILED", result?, ... }
}


// ====================================================================
// 4. FULL RUN — Kickoff, then poll until the crew finishes
// ====================================================================
async function runToCompletion(inputs, { intervalMs = 5000, timeoutMs = 300000 } = {}) {
  const kickoffId = await kickoff(inputs);
  const deadline = Date.now() + timeoutMs;

  // Poll /status until SUCCESS/FAILED or we time out.
  while (Date.now() < deadline) {
    const data = await checkStatus(kickoffId);

    if (data.state === "SUCCESS") {
      console.log("\n=== Result ===");
      console.log(data.result ?? data);
      return data;
    }
    if (data.state === "FAILED") {
      throw new Error(`Crew run failed: ${JSON.stringify(data)}`);
    }

    await new Promise((r) => setTimeout(r, intervalMs)); // wait, then re-poll
  }

  throw new Error(`Timed out after ${timeoutMs}ms waiting for ${kickoffId}`);
}


// ====================================================================
// 5. EXPRESS ENDPOINT — Expose the crew behind your own HTTP API
// ====================================================================
//
// import express from "express";
// const app = express();
// app.use(express.json());
//
// // Fire-and-poll: start a run and return the id immediately.
// app.post("/run", async (req, res) => {
//   try {
//     const kickoffId = await kickoff(req.body.inputs);
//     res.json({ kickoffId });
//   } catch (err) {
//     res.status(500).json({ error: err.message });
//   }
// });
//
// // Let the client poll for the result.
// app.get("/run/:id", async (req, res) => {
//   try {
//     res.json(await checkStatus(req.params.id));
//   } catch (err) {
//     res.status(500).json({ error: err.message });
//   }
// });
//
// app.listen(3000, () => console.log("Listening on http://localhost:3000"));


// ====================================================================
// 6. RUN A LOCAL PYTHON CREW FROM NODE — No platform needed
// ====================================================================
//
// If you have NOT deployed to CrewAI AMP, you can still drive the free,
// local Python framework from a Node app by shelling out to it. Have your
// Python script print its final result (ideally as JSON) on stdout.
//
// import { execFile } from "node:child_process";
// import { promisify } from "node:util";
// const run = promisify(execFile);
//
// async function runLocalCrew(inputsJson) {
//   const { stdout } = await run("python", ["crew_runner.py", inputsJson], {
//     env: { ...process.env }, // ANTHROPIC_API_KEY is inherited from here
//   });
//   return JSON.parse(stdout);
// }


// ====================================================================
// MAIN — Uncomment the example you want to run
// ====================================================================
async function main() {
  console.log("=".repeat(60));
  console.log("  AI Phoenix — CrewAI SDK Template (JavaScript)  v1.0.0");
  console.log("  Last Updated: 10 June 2026");
  console.log("=".repeat(60));
  console.log();

  if (!BASE_URL || !BEARER) {
    console.log(
      "Set CREWAI_API_URL and CREWAI_BEARER (from your deployed crew's\n" +
        "Status tab on the CrewAI AMP dashboard) before running the API examples."
    );
    return;
  }

  // Uncomment ONE of these to test:

  await getRequiredInputs();
  // await kickoff({ topic: "renewable energy", audience: "executives" });
  // await checkStatus("paste-a-kickoff-id-here");
  // await runToCompletion({ topic: "renewable energy", audience: "executives" });
}

main().catch((err) => {
  console.error("Error:", err.message);
  process.exitCode = 1;
});
