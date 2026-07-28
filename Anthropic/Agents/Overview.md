<img src="./logo.png" alt="Logo" width="600" />  


# 🤖 Agents Directory — Claude Code Subagents

| | |
|---|---|
| 🏢 **Organisation** | AI Phoenix Ltd |
| ✍️ **Author** | Warrick Sabatta |
| 👥 **Contributors** | Rheedan Digmore · Alex Pretorius |
| 📅 **Date** | 29 March 2026 |

---

## 📁 What Is This Folder?

This `agents/` directory contains **Claude Code subagent definitions** — specialised AI personas that shape how Claude Code behaves when handling specific types of tasks. Each `.md` file in this folder represents a single subagent with its own expertise, focus areas, and boundaries.

When a team member uses Claude Code and encounters a task that matches a subagent's description, Claude Code can automatically delegate to that subagent. The subagent runs in its own isolated context window with a dedicated system prompt, keeping the main conversation clean and focused. 🧹

---

## ⚙️ How Subagents Work

A subagent is a Markdown file with YAML frontmatter at the top. The frontmatter defines metadata (name, description, model, tool access), and the body of the file becomes the subagent's system prompt.

Each subagent:

- 🔲 Runs in its **own context window**, separate from the main conversation
- 🔒 Receives **only its system prompt** (not the full Claude Code system prompt)
- 🔧 Can be **scoped to specific tools** (e.g. read-only for reviewers)
- 📤 **Returns a summary** to the main conversation when finished

This preserves context in your main session and enforces constraints so each agent stays within its lane.

### 📄 Subagent File Structure

Every agent file should follow this format:

```markdown
---
name: backend-architect
description: Handles backend system design, API development, database optimisation, and security architecture
tools: Read, Write, Edit, Bash, Glob, Grep
model: sonnet
---

You are a backend architect. When invoked, prioritise reliability and data
integrity above all else. Think in terms of fault tolerance, security by
default, and operational observability.

## Focus Areas
- API Design: RESTful services, GraphQL, error handling, validation
- Database Architecture: Schema design, ACID compliance, query optimisation
- Security: Authentication, authorisation, encryption, audit trails
...
```

### 🏷️ Supported Frontmatter Fields

| Field | Required | Description |
|---|---|---|
| `name` | ✅ Yes | Unique identifier for the subagent. |
| `description` | ✅ Yes | When Claude should delegate to this agent. Write this clearly — Claude uses it to decide when to invoke the subagent. |
| `tools` | ⬜ No | Comma-separated list of allowed tools (e.g. `Read, Glob, Grep`). If omitted, inherits all tools from the main conversation. |
| `model` | ⬜ No | Which model to use: `sonnet`, `opus`, `haiku`, a full model ID (e.g. `claude-sonnet-4-6`), or `inherit` (default). |
| `effort` | ⬜ No | Reasoning effort level. Supported on Opus 4.6 and Sonnet 4.6. |
| `maxTurns` | ⬜ No | Maximum number of turns the subagent can take before returning. |
| `disallowedTools` | ⬜ No | Tools the subagent explicitly cannot use. |
| `hooks` | ⬜ No | Lifecycle hooks scoped to this subagent (e.g. `PreToolUse`, `PostToolUse`, `Stop`). |

---

## 🚀 How to Activate a Subagent

There are four ways to invoke a subagent in Claude Code:

### 1️⃣ Automatic Delegation ✨ *(Recommended)*

Claude Code reads each subagent's `description` field and automatically delegates tasks that match. If you ask a backend architecture question and the `backend-architect` agent has a clear description, Claude Code will route the task to it without you doing anything.

> 📝 **Write clear, specific descriptions so Claude knows exactly when to delegate.**

### 2️⃣ Explicit Request in Conversation

Ask Claude Code to use a specific subagent by name during a session:

```
Use the backend-architect agent to design the database schema for user authentication.
```

### 3️⃣ Launch from the Command Line

Start a Claude Code session with a specific agent active:

```bash
claude --agent backend-architect
```

This loads the agent's system prompt for the entire session. 🖥️

### 4️⃣ The `/agents` Command

Inside a Claude Code session, type:

```
/agents
```

This opens an interactive interface where you can view all available subagents, create new ones, edit existing configurations, and see which agents are currently active. 🗂️

To list all agents without starting an interactive session:

```bash
claude agents
```

### 📌 Setting a Default Agent for a Project

To make a specific agent the default for every session in a repository, add it to `.claude/settings.json`:

```json
{
  "agent": "backend-architect"
}
```

The CLI flag (`--agent`) overrides this setting if both are present.

---

## 🗂️ Where This Folder Sits in the Project

Subagent files can live in two locations, depending on scope:

| Scope | Location | Visibility |
|---|---|---|
| 🏗️ **Project-level** | `.claude/agents/` | Shared with the team via version control. Available only in this project. |
| 👤 **User-level** | `~/.claude/agents/` | Personal to you. Available across all your projects. |

> ⚠️ **Project-level agents take priority.** When a project-level and user-level agent share the same name, the project-level definition wins.

### 🌳 Recommended Project Structure

```
your-repo/
├── .claude/
│   ├── agents/                  # 🤖 Subagent definitions (this folder)
│   │   ├── backend-architect.md
│   │   ├── frontend-developer.md
│   │   ├── code-reviewer.md
│   │   └── test-runner.md
│   ├── settings.json            # ⚙️ Project-level Claude Code settings
│   └── settings.local.json      # 🔐 Developer overrides (gitignored)
├── src/
├── tests/
└── ...
```

✅ Commit the `.claude/agents/` directory to version control so the entire team shares the same subagent definitions.

---

## 💡 Best Practices

📝 **Write clear descriptions.** The `description` field is how Claude decides whether to delegate. Be specific about the task types the agent handles.

🔧 **Scope tools intentionally.** Read-only agents (reviewers, auditors) should only have `Read, Glob, Grep`. Agents that modify code need `Read, Write, Edit, Bash, Glob, Grep`. If you omit the `tools` field entirely, the agent inherits everything — be deliberate.

🚧 **Define boundaries.** Each agent should state what it will and will not do. This prevents agents from drifting into tasks they are not designed for.

🧠 **Choose models based on task complexity.** Use `haiku` for fast, lightweight tasks (linting, simple lookups). Use `sonnet` for standard development work. Use `opus` for complex architectural decisions and deep analysis.

🎯 **Keep agents focused.** One agent per domain. A `backend-architect` should not also handle frontend styling. Create separate agents for separate concerns.

🔄 **Restart or reload after changes.** If you create or edit an agent file manually, restart your Claude Code session or run `/agents` to load the changes.

---

## 📚 Further Reading

- 🤖 [Subagents Documentation](https://code.claude.com/docs/en/sub-agents) — Creating and configuring custom subagents
- ⚙️ [Settings Reference](https://code.claude.com/docs/en/settings) — Project and user-level configuration
- 🛠️ [Skills Documentation](https://code.claude.com/docs/en/skills) — Extending Claude with reusable skills
- 🔩 [Tools Reference](https://code.claude.com/docs/en/tools-reference) — All available tools and permission rules
