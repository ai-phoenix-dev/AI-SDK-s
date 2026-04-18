# 🚀 GitHub Copilot & SDK Starter Pack

> A developer's reference for the GitHub Copilot ecosystem — where you can use your subscription, SDK basics, and getting started fast.

---

## 📖 Table of Contents

- [What is GitHub Copilot?](#-what-is-github-copilot)
- [Where You Can Use Your Subscription](#-where-you-can-use-your-subscription)
- [Subscription Plans](#-subscription-plans)
- [GitHub Copilot Features](#-github-copilot-features)
- [Copilot Chat Modes](#-copilot-chat-modes)
- [Model Selection](#-model-selection)
- [GitHub Copilot CLI](#-github-copilot-cli)
- [GitHub Copilot SDK](#-github-copilot-sdk)
- [Quick Start Guides](#-quick-start-guides)
- [Useful Links](#-useful-links)

---

## 🤖 What is GitHub Copilot?

GitHub Copilot is an AI-powered coding assistant from GitHub + Microsoft that provides:

- ⚡ **Inline code completions** as you type
- 💬 **Chat** for coding questions and explanations
- 🧠 **Agent mode** for autonomous multi-file editing
- 🛠️ **CLI** for terminal-based agentic workflows
- 🔌 **SDK** for embedding Copilot into your own apps

It supports **multi-model routing** — choose between models from Anthropic (Claude), OpenAI (GPT), and Google (Gemini) depending on the task.

---

## 💻 Where You Can Use Your Subscription

Your Copilot subscription works across a **wide range of editors and environments**. Here's the full landscape:

### 🖥️ IDEs & Editors

| Editor | Inline Completions | Copilot Chat | Copilot Edits | Next Edit Suggestions |
|--------|:-----------------:|:------------:|:-------------:|:---------------------:|
| **Visual Studio Code** | ✅ | ✅ | ✅ | ✅ |
| **Visual Studio** | ✅ | ✅ | ✅ | ❌ |
| **JetBrains IDEs** (IntelliJ, PyCharm, WebStorm, Rider, etc.) | ✅ | ✅ | ✅ | ❌ |
| **Neovim / Vim** | ✅ | ❌ | ❌ | ❌ |
| **Xcode** | ✅ | ✅ | ❌ | ✅ |
| **Eclipse** | ✅ | ✅ | ❌ | ✅ |
| **Azure Data Studio** | ✅ | ❌ | ❌ | ❌ |

### 🌐 Other Platforms

| Platform | What You Can Do |
|----------|-----------------|
| **GitHub.com** | Copilot Chat, code review, cloud agent, issue assignment |
| **GitHub Mobile** | Copilot Chat on the go |
| **Windows Terminal** | Copilot Chat integration |
| **Terminal (any OS)** | GitHub Copilot CLI |
| **Your own apps** | Via the GitHub Copilot SDK |

---

## 💰 Subscription Plans

### 🆓 Copilot Free
- 2,000 completions/month
- 50 chat requests/month
- Limited model access
- Good for evaluation

### 👤 Copilot Pro — **$10/month** (or $100/year)
- ✅ Unlimited completions
- ✅ Access to premium models (Claude, GPT, Gemini)
- ✅ Copilot cloud agent
- ✅ Monthly premium request allowance
- 💡 The sweet spot for individual developers

### 🚀 Copilot Pro+ — Higher tier
- All Pro features
- Increased premium request quota (~1,500/month)
- Priority access to new models

### 🎓 Copilot Student — **Free**
- For verified students
- Unlimited completions
- Premium model access in chat
- Cloud agent access

### 🏢 Copilot Business — **$19/user/month**
- Organizational license management
- Policy controls
- Audit logs
- SAML SSO
- IP indemnity

### 🏛️ Copilot Enterprise — **$39/user/month**
- All Business features
- Fine-tuning on private codebase
- Knowledge base integration
- Advanced security

> 💡 **Note:** OSS maintainers, MVPs, students, and faculty may qualify for free access.

---

## 🛠️ GitHub Copilot Features

### ⚡ Code Completions
Autocomplete-style suggestions as you type — the classic Copilot experience.

### 💬 Copilot Chat
Conversational AI in your IDE. Ask questions, explain code, generate tests.

### 🎯 Copilot Edits
Multi-file editing from a single chat prompt. Available in VS Code, Visual Studio, JetBrains.

### 🧠 Copilot Agent Mode
Autonomous multi-file code changes within VS Code — plan, execute, iterate.

### ☁️ Copilot Cloud Agent
Assign GitHub issues to Copilot. It researches, creates a plan, makes changes on a branch, and opens a PR.

### 👀 Copilot Code Review
AI-powered PR reviews before human reviewers see them.

### 🗂️ Copilot Spaces
Organize code, docs, and specs into focused contexts for grounded responses.

### 🧩 Custom Agents & MCP
Build specialized agents with defined roles, tools, and boundaries. Connect to Model Context Protocol (MCP) servers.

### 🧠 Agentic Memory
Copilot can store and reuse knowledge about a codebase across sessions.

---

## 🎛️ Copilot Chat Modes

In VS Code (and Visual Studio), Copilot Chat has a **mode dropdown** at the bottom of the chat panel. Each mode changes how Copilot behaves — from explain-only to full autonomous execution.

> 💡 **Mental model:** Think of modes as a spectrum from *"explain only"* → *"take the wheel."*

### ❓ Ask Mode
**The simplest mode — pure Q&A, no code changes.**

- Highlight code, type a question, get an answer
- Explains code, suggests approaches, gives snippets
- **Does NOT touch your files**
- Perfect for: learning, debugging concepts, quick syntax refreshers

**Use when:** You need to understand something or want 100% confidence no edits are made.

```
Example: "What does this regex do?"
Example: "How do I debounce an input in React?"
```

---

### ✏️ Edit Mode
**Targeted, specific changes to files you choose.**

- You pick the files
- Describe changes in natural language
- Copilot shows diffs before applying
- You approve each iteration

**Use when:** You know exactly what you want, and want control over scope and number of LLM requests.

```
Example: "Refactor this to use async/await"
Example: "Add null checks to these functions"
```

---

### 📋 Plan Mode
**Breaks down work into structured steps before execution.**

- Decomposes complex tasks into sequenced steps
- Identifies risks and dependencies
- Defines acceptance criteria
- Great for preventing scope creep on large tasks

**Use when:** You're tackling something complex and want a blueprint before diving in.

```
Example: "Plan a migration from REST to GraphQL for our user service"
```

---

### 🤖 Agent Mode
**The most powerful mode — Copilot takes the wheel.**

- You give a high-level goal
- Copilot plans the steps, selects files, runs tools/commands, iterates
- Can run terminal commands (with confirmation)
- Reads error output and self-corrects
- Keeps going until the goal is reached

**Use when:**
- Task is complex, multi-step, multi-file
- You want MCP server integration (requires agent mode)
- You want Copilot to work autonomously

```
Example: "Build a login flow with JWT, add tests, and wire it into the router"
```

> ⚠️ **Billing note:** Each prompt in agent mode counts as one premium request × model multiplier. **Tool calls and follow-up actions are NOT charged** — only your prompts are.

---

### 🧠 AIAgentExpert Mode *(Advanced)*
**Agent mode optimized for deeper reasoning and higher verification.**

- Similar to Agent, but with more careful reasoning passes
- Better for risky or complex work where mistakes are costly
- Higher verification on every step

**Use when:** Working on critical production code or architectural changes.

---

### 🧩 Subagents *(inside Agent Mode)*
Delegate isolated tasks to a **subagent** with its own context window.

- Operates independently — doesn't pause for your feedback
- Returns final result to the main session
- Can't create other subagents (no nesting)

**Use when:**
- Research or analysis that shouldn't clutter main context
- Processing large docs/files
- Exploring different approaches in parallel

---

### 🎯 Quick Decision Heuristic

| Situation | Use |
|-----------|-----|
| 🤔 Not sure what's happening in the code | **Ask** |
| 🎯 Know exactly what change to make | **Edit** |
| 🗺️ Complex task, need a roadmap first | **Plan** |
| 🚀 High-level goal, let Copilot figure it out | **Agent** |
| 🛡️ Critical/risky work needing verification | **AIAgentExpert** |
| 🔬 Delegate deep research task | **Subagent** (in Agent) |

---

## 🧠 Model Selection

GitHub Copilot supports **multi-model routing** — you pick the LLM that fits the task. The model picker lives in the chat window dropdown.

### 🤖 Available Models (as of April 2026)

#### Anthropic (Claude)
- Claude Haiku 4.5
- Claude Sonnet 4, 4.5, 4.6
- Claude Opus 4.5, 4.6
- Claude Opus 4.6 (fast mode) — *Preview*
- **Claude Opus 4.7** — 🎁 *Promotional 7.5x multiplier until April 30, 2026*

#### OpenAI (GPT)
- GPT-5 mini
- GPT-5.2
- GPT-5.2-Codex
- GPT-5.3-Codex
- GPT-5.4
- GPT-5.4 mini

#### Google (Gemini)
- Gemini 2.5 Pro
- Gemini 3 Flash — *Preview*
- Gemini 3.1 Pro — *Preview*

#### xAI
- Grok Code Fast 1

#### Other
- Raptor mini — *Preview*

### 🎯 Auto Model Selection
Copilot has an **Auto** option that picks the best model based on task + availability. You can override manually anytime.

### 🔌 Bring Your Own Model (BYOM) *in IDE*
In the Copilot Chat model picker, select **Manage Models** to add your own API keys:
- Azure OpenAI
- OpenAI
- Anthropic
- More providers supported

### 💰 Premium Request Multipliers
Each model has a multiplier based on complexity/cost. Your premium request quota gets deducted by: `prompts × multiplier`. Check current rates in GitHub's model docs.

### 🎯 Model Picking Heuristic

| Task | Recommended |
|------|-------------|
| General coding | GPT-5.4, Claude Sonnet 4.6 |
| Deep reasoning / complex refactors | Claude Opus 4.7, GPT-5.4 |
| Fast, cheap tasks | Claude Haiku 4.5, Gemini 3 Flash, Grok Code Fast 1 |
| Long context / multimodal | Gemini 3.1 Pro |
| Codex-style autocomplete | GPT-5.2-Codex, GPT-5.3-Codex |
| Not sure | **Auto** |

---

## ⚡ GitHub Copilot CLI

Use Copilot from the terminal with natural language — plan, build, and execute workflows.

### Installation

```bash
# npm
npm install -g @github/copilot-cli

# bun
bun add -g @github/copilot-cli

# Authenticate
copilot auth login
```

### Basic Usage

```bash
# Start an interactive session
copilot

# Send a one-off prompt
copilot "Refactor the auth module to use async/await"

# Bootstrap a project with Copilot instructions
copilot init

# Run with auto-approval for trusted workflows
copilot --allow-all     # or --yolo
```

### 💡 Pro Tips

- **`!` prefix** — Run shell commands directly without calling the model (e.g. `!ls -la`)
- **`Ctrl+T`** — Toggle showing/hiding the model's reasoning process
- **`--resume`** — Resume a previous session with saved context
- **`?`** — Type `?` in the prompt for help

### 🎛️ Copilot CLI Slash Commands

Slash commands are **predictable, repeatable shortcuts** that don't consume premium request quota. Type `/` in an interactive session to see all available commands.

> 💡 **Start with three:** `/clear`, `/cwd`, and `/model` — they give you instant control over context, scope, and output quality.

---

#### 📦 Session Management

| Command | What It Does |
|---------|-------------|
| `/clear` | Delete the current session's conversation history — useful for switching tasks or resetting context |
| `/exit`, `/quit` | End the Copilot CLI session cleanly |
| `/session`, `/usage` | Display session stats: ID, duration, premium requests used, code changes |
| `/resume` | Resume a previous interactive session with saved context |
| `/keep-alive` | Keep your machine awake during long-running tasks |

---

#### 📁 Directory & File Access

| Command | What It Does |
|---------|-------------|
| `/add-dir <directory>` | Grant Copilot access to a specific directory (creates an audit trail) |
| `/list-dirs` | Show all directories Copilot is allowed to access |
| `/list-files` | Browse files within allowed directories |
| `/cwd [directory]` | Show or change the current working directory |
| `/cd [directory]` | Alias for `/cwd` |

---

#### ⚙️ Configuration

| Command | What It Does |
|---------|-------------|
| `/model [model]` | Switch the AI model (opens interactive picker if no model specified) |
| `/theme [show\|set\|list] [auto\|dark\|light]` | Configure terminal theme |
| `/terminal-setup` | Enable multiline input support |
| `/reset-allowed-tools` | Reset tool permissions to a clean slate |
| `/init` | Analyze codebase and generate/update `.github/copilot-instructions.md` |
| `/experimental on` | Enable experimental feature flags |
| `/update` | Update Copilot CLI to the latest version |

---

#### 🌐 External Services & Collaboration

| Command | What It Does |
|---------|-------------|
| `/agent` | Select a custom Copilot agent |
| `/delegate <prompt>` | Kick off an AI-generated pull request from the CLI |
| `/share [file\|gist] [path]` | Export the session as markdown (file or GitHub Gist) |
| `/remote` | 🆕 Enable remote control — stream session to GitHub web/mobile |
| `/mcp [show\|add\|edit\|delete\|disable\|enable]` | Manage MCP server configurations |
| `/mcp auth <server-name>` | Trigger a fresh OAuth flow for an MCP server |

---

#### 👤 Authentication & Users

| Command | What It Does |
|---------|-------------|
| `/login` | Sign in to GitHub Copilot |
| `/logout` | Sign out of Copilot |
| `/user show` | Show the current authenticated user |
| `/user list` | Display all authenticated users |
| `/user switch` | Switch between authenticated GitHub accounts |

---

#### 🆘 Help & Feedback

| Command | What It Does |
|---------|-------------|
| `/help` | Show all available commands and shortcuts |
| `/feedback` | Submit feedback — bug report, feature request, or survey |

---

### 🎯 Common Workflow Patterns

**Starting a new project:**
```
/init                     → Generate copilot-instructions.md
/add-dir ./src            → Scope access
/model Claude Sonnet 4.6  → Pick your model
```

**Team handoff / documentation:**
```
/usage                    → Check session stats
/share file ~/Desktop     → Export session as markdown
```

**Switching contexts:**
```
/clear                    → Wipe conversation history
/cwd ~/projects/new-app   → Move to new project
```

**Automation / PR workflow:**
```
/delegate Add dark mode support to settings page
```

### Why it matters
The CLI is the **same agentic engine** exposed through the SDK. If you understand the CLI and its slash commands, you understand the SDK's core behavior.

---

### 🌍 NEW: Remote CLI Sessions (Public Preview — April 13, 2026)

> 🔥 **Hot off the press:** Copilot CLI is **no longer a purely local experience.** You can now monitor and steer a running CLI session from **GitHub on the web or the GitHub Mobile apps.**

This is a huge shift — it turns the CLI into a **portable, multi-device agent** you can continue from anywhere.

#### 🚀 How it works

1. Start a session with `copilot --remote` (or enable mid-session with `/remote`)
2. The CLI displays a **link + QR code**
3. Scan or open it on **web or mobile** (iOS TestFlight / Google Play beta)
4. Your CLI activity **streams to GitHub in real time**
5. Actions stay in sync across both devices — steer from either side

#### ✅ What you can do remotely

- 💬 **Send mid-session steering messages** to the running agent
- ➕ Queue new messages to keep the agent going after its current turn
- 📋 **Review and modify plans** before implementation begins
- 🔄 Switch between **plan, interactive, and autopilot** modes
- 🛑 Stop a session entirely
- ✅ Approve or deny **permission requests** using your existing CLI settings
- ❓ Respond to `ask_user` tool prompts from Copilot

#### 🔐 Privacy & Scope
- Each remote session is **private** — only visible to the user who started it
- Requires the working directory to be a **GitHub repository**
- Business / Enterprise users: admin must enable **remote control + CLI policies** first

#### 💡 Getting Started Tips

```bash
# Update to latest CLI
/update

# Start a remote session
copilot --remote

# Or enable remote on an active session
/remote

# Keep your machine awake during long tasks
/keep-alive
```

#### 📱 Mobile Access
- **Android:** [Beta on Google Play](https://play.google.com/apps/testing/com.github.android)
- **iOS:** [TestFlight](https://testflight.apple.com/join/NLskzwi5)

#### 🎯 Why This Is Huge for AI Engineers
- 🏃 **Kick off long tasks locally, monitor from your phone** while you grab coffee or commute
- 🤝 **Async collaboration** — check agent progress without being at your machine
- 🌐 **Multi-device workflows** — start from laptop, steer from mobile, review on web
- 🔄 **Bridges CLI and cloud agent UX** — local power + remote accessibility
- 💼 **Real productivity unlock** for agentic workflows that take minutes or hours

> 📖 [Full Announcement](https://github.blog/changelog/2026-04-13-remote-control-cli-sessions-on-web-and-mobile-in-public-preview/) | [Remote Control Docs](https://docs.github.com/copilot/how-tos/copilot-cli/steer-remotely)

---

## 🧰 GitHub Copilot SDK

Released in **technical preview on January 22, 2026** and now in **public preview** (April 2026), the GitHub Copilot SDK exposes Copilot's agent runtime as a programmable library.

### 🎯 What It Does

The SDK gives you the **same production-tested agentic loop** that powers Copilot CLI — planning, tool invocation, file editing, command execution — available in your code.

### ✨ Key Capabilities

- 🔁 **Multi-turn conversations** with session management
- 🌊 **Streaming responses** (token-by-token)
- 🛠️ **Tool calling** (built-in + custom)
- 🔀 **Multi-model routing** (GPT, Claude, Gemini)
- 🔌 **MCP server integration**
- 🔑 **BYOK (Bring Your Own Key)** — use OpenAI, Microsoft Foundry, or Anthropic keys directly
- 🔐 **Permission framework** for gating sensitive operations
- 📊 **OpenTelemetry** support for observability
- 🖼️ **Blob attachments** (images, screenshots, binary data)

### 🗣️ Supported Languages

| Language | Package | Status |
|----------|---------|--------|
| **Node.js / TypeScript** | `@github/copilot-sdk` (npm) | ✅ CLI bundled |
| **Python** | `github-copilot-sdk` (PyPI) | ✅ CLI bundled |
| **.NET / C#** | `GitHub.Copilot.SDK` (NuGet) | ✅ CLI bundled |
| **Go** | Available | ⚠️ CLI install manually |

### 🏗️ How It Works

```
Your Application
      ↓
   SDK Client
      ↓ JSON-RPC
Copilot CLI (server mode)
```

The SDK manages the CLI process lifecycle automatically. Your API keys and auth are handled by the GitHub CLI — not stored in your app.

### 💳 Billing
Each prompt counts toward your **premium request quota**. BYOK mode lets you bypass this by using your own LLM provider keys.

---

## 🏁 Quick Start Guides

### 📦 Node.js / TypeScript

```bash
# npm
npm install @github/copilot-sdk

# bun
bun add @github/copilot-sdk

# yarn
yarn add @github/copilot-sdk

# pnpm
pnpm add @github/copilot-sdk
```

```typescript
import { CopilotClient } from "@github/copilot-sdk";

const client = new CopilotClient();
await client.start();

const session = await client.createSession({ model: "gpt-5" });
const response = await session.sendAndWait({ prompt: "Hello, world!" });

console.log(response?.data.content);
await client.stop();
```

### 🐍 Python

```bash
pip install github-copilot-sdk
```

```python
from copilot_sdk import CopilotClient

async with CopilotClient() as client:
    session = await client.create_session(model="gpt-5")
    response = await session.send_and_wait(prompt="Hello, world!")
    print(response.data.content)
```

### 🔷 .NET / C#

```bash
dotnet add package GitHub.Copilot.SDK
dotnet add package Microsoft.Extensions.AI
```

```csharp
using GitHub.Copilot.SDK;

await using var client = new CopilotClient();
await client.StartAsync();

await using var session = await client.CreateSessionAsync(new SessionConfig
{
    Model = "gpt-5.2"
});

var response = await session.SendAndWaitAsync("Hello, world!");
Console.WriteLine(response.Content);
```

### 🌊 Streaming Example (TypeScript)

```typescript
const session = await client.createSession({
  model: "gpt-5",
  streaming: true,
});

session.on("assistant.message_delta", (event) => {
  process.stdout.write(event.data.deltaContent);
});

session.on("session.idle", () => console.log());

await session.sendAndWait({ prompt: "Tell me a short joke" });
```

---

## 🎯 When to Use What

| Goal | Use |
|------|-----|
| Code completion while coding | **Copilot in your IDE** |
| Ask coding questions | **Copilot Chat** |
| Multi-file refactor in IDE | **Copilot Edits / Agent Mode** |
| Terminal-based agentic work | **Copilot CLI** |
| Embed AI in your own app | **Copilot SDK** |
| Assign autonomous tasks to AI | **Copilot Cloud Agent** |
| Automated PR reviews | **Copilot Code Review** |

---

## 🔗 Useful Links

### 📚 Official Docs
- [GitHub Copilot Docs](https://docs.github.com/en/copilot)
- [Copilot SDK Getting Started](https://docs.github.com/en/copilot/how-tos/copilot-sdk/sdk-getting-started)
- [Copilot Plans & Pricing](https://github.com/features/copilot/plans)
- [Copilot Features Overview](https://docs.github.com/en/copilot/get-started/features)

### 📦 SDK Repositories & Packages
- [copilot-sdk on GitHub](https://github.com/github/copilot-sdk)
- [Python Package (PyPI)](https://pypi.org/project/github-copilot-sdk/)
- [npm Package](https://www.npmjs.com/package/@github/copilot-sdk)

### 📝 Announcements & Guides
- [Copilot SDK Technical Preview Announcement](https://github.blog/news-insights/company-news/build-an-agent-into-any-app-with-the-github-copilot-sdk/)
- [Copilot SDK Public Preview Changelog](https://github.blog/changelog/2026-04-02-copilot-sdk-in-public-preview/)
- [Building Agents with Copilot SDK](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/building-agents-with-github-copilot-sdk-a-practical-guide-to-automated-tech-upda/4488948)

---

## 💡 Practical Tips for AI Engineers

1. **Use BYOK for experimentation** — skip the premium request quota while prototyping
2. **Start with the CLI first** — understanding it makes the SDK much clearer
3. **Compare with Claude Code** — both are agentic CLIs; great to know strengths of each
4. **Use the permission framework** — especially for production, gate destructive operations
5. **Leverage MCP support** — reuse your existing MCP servers across Copilot + Claude Code
6. **Monitor premium requests** — the quota matters at scale; use OpenTelemetry for visibility

---

## 🏷️ Status of the SDK

> ⚠️ **Public Preview** — The GitHub Copilot SDK is currently in public preview. APIs may change. Suitable for development, internal tools, and early adopter scenarios — check release notes before mission-critical production use.

---

*Last updated: 18 April 2026*
