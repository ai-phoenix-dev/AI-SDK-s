# 🚀 GitHub Copilot & SDK Starter Pack

> A developer's reference for the GitHub Copilot ecosystem — where you can use your subscription, SDK basics, and getting started fast.

---

## 📖 Table of Contents

- [What is GitHub Copilot?](#-what-is-github-copilot)
- [Where You Can Use Your Subscription](#-where-you-can-use-your-subscription)
- [Subscription Plans](#-subscription-plans)
- [GitHub Copilot Features](#-github-copilot-features)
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
```

### Why it matters
The CLI is the **same agentic engine** exposed through the SDK. If you understand the CLI, you understand the SDK's core behavior.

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
