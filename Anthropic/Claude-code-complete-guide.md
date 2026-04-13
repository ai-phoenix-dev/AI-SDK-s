# The Complete Claude Code Concept Guide

> **36 essential concepts explained in plain English + a full slash command reference.**
> Based on the video *"Every Claude Code Concept Explained for Normal People"* — expanded with bonus concepts and a complete command cheatsheet.

---

## Part 0: Installing Claude Code

Before you can use any of the concepts in this guide, you need Claude Code installed on your machine. The good news: it takes about a minute.

### System Requirements

- **Operating System:** macOS 10.15+, Ubuntu 20.04+/Debian 10+, or Windows 10+
- **Memory:** 4GB RAM minimum
- **Network:** Internet connection required
- **Shell:** Bash, Zsh, PowerShell, or CMD
- **Windows only:** Git for Windows is required if not using WSL
- **Account:** A paid Anthropic account — Claude Pro, Max, Team, Enterprise, or a Console account with API credits. The free Claude.ai plan does **not** include Claude Code access.

### Method 1: Native Installer (Recommended)

This is Anthropic's recommended method. It requires **no Node.js, no npm, no PATH configuration**, and it auto-updates in the background.

**macOS / Linux** — paste this into your terminal:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Windows** — paste this into PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
```

That's it. The installer downloads the right binary for your system, places it in your PATH, and configures automatic updates.

### Method 2: Homebrew (macOS / Linux)

If you already use Homebrew, you can install via cask:

```bash
brew install --cask claude-code
```

Note: Homebrew installs do **not** auto-update. Run `brew upgrade claude-code` periodically to stay current.

### Method 3: npm (Legacy)

Still supported, but no longer the recommended path. Use this only if you need to pin a specific version or npm is standard in your workflow. Requires **Node.js 18+**.

```bash
npm install -g @anthropic-ai/claude-code
```

**Important:** Do NOT use `sudo npm install -g` — it causes permission and security issues. If you hit `EACCES` errors, configure a user-level npm directory instead:

```bash
mkdir ~/.npm-global
npm config set prefix '~/.npm-global'
echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.bashrc
source ~/.bashrc
npm install -g @anthropic-ai/claude-code
```

### Verify the Installation

Regardless of which method you used, confirm it worked:

```bash
claude --version
```

You should see a version number print out. If something looks off, run `claude doctor` — it auto-detects most configuration issues and suggests fixes.

### First Launch & Authentication

Navigate to a project folder and start Claude Code:

```bash
cd my-project
claude
```

On first launch, Claude Code will open a browser window for you to log in to your Anthropic account (Pro, Max, Team, Enterprise, or Console). Once authenticated, you're dropped into an interactive session and ready to start prompting.

That's the entire setup. Now, on to the concepts.

---

## Part 1: The Foundations (Concepts 1–8)

### 1. Claude Code

Unlike chatbots (ChatGPT, Gemini, Claude.ai) that can only *talk* to you, Claude Code can **take actions** on your computer. It creates files, builds websites, sets up databases, installs packages, and automates tasks — all from plain English instructions. You describe what you want; it builds it. No coding knowledge required.

### 2. The Terminal

Claude Code runs in the **terminal** — the black screen with white text — not in a browser. The terminal is simply another way to interact with your computer: instead of clicking buttons, you type commands. But here's the thing — you only need to know three commands:

- `claude` — opens Claude Code
- `Ctrl + C` (twice) — closes it
- `clear` — clears the screen

Everything else, you type in plain English.

### 3. Prompts

A prompt is what you type to tell Claude Code what to do — exactly like typing into ChatGPT. No special syntax. No code. Just describe what you want. The more specific you are, the better the result.

**Weak prompt:** *"Build me a website."*

**Strong prompt:** *"Build me a one-page landing page for a consulting business with a green colour scheme. I want a contact form and three cards explaining our services."*

Better prompts = better results. That's the whole game.

### 4. Permissions

Because Claude Code can make **real changes** to your computer (create files, run commands, delete things), it asks for your permission before doing anything significant. Clicking "approve" every 10 seconds kills your flow, so the smart approach is:

**Safe to pre-approve:**
- Reading files and folders
- Running the dev server
- Running tests
- Git operations (commits, pushes)

**Keep gated (require your approval):**
- Installing new packages
- Deleting files or folders
- API calls and sending data

You configure this in the `settings.json` file or by typing `/permissions`. Avoid the `--dangerously-skip-permissions` flag — even the creator of Claude Code says he never uses it.

### 5. Tool Use

What makes Claude Code powerful is that it has built-in **tools** to interact with your computer:

- **Read** — looks at your files and data
- **Write** — creates or edits files
- **Bash** — runs terminal commands (install packages, run tests, move files)

You don't tell Claude which tool to use. You describe the goal; Claude picks the right tool automatically.

### 6. Context Window

The context window is Claude's **short-term memory**. It holds everything Claude can see and think about during your current conversation: every message you send, every file it reads, every response it generates.

It has a **limit**. When a conversation gets too long, Claude starts losing track of earlier information — a phenomenon called **context rot**. The fix is simple:

- Keep conversations focused on one task
- Start fresh sessions when switching tasks
- Use `/clear` or `/compact` to manage it
- Watch the green bar at the bottom of the terminal for usage

### 7. Conversation History

Every session is automatically saved. If you close your terminal and come back later, you don't start from scratch:

- `claude --resume` — drops you back into your most recent conversation
- `claude --continue` — shows a list of all previous sessions to pick from

Essential for big projects that span multiple days.

### 8. Token Usage

Tokens are how cost is measured. One token is roughly ¾ of a word, so 1,000 tokens ≈ 750 words. Every prompt you send, every response you receive, every file Claude reads — all consume tokens.

Track your spending with:
- `/cost` — shows token usage for the current session
- `/stats` — provides detailed usage statistics

---

## Part 2: Making It Personal (Concepts 9–14)

### 9. CLAUDE.md

A markdown file in your project root where you write your preferences, rules, and project structure. Claude reads it **first**, every single time you start a session. Think of it as your permanent instruction manual.

Examples of what to include:
- *"We use TypeScript."*
- *"Always write in our brand voice."*
- *"Never use em dashes."*
- *"Run tests after every change."*

Write it once, benefit from it forever. It's arguably the most important file in any Claude Code project. Use `/init` to create one or `/memory` to edit it.

### 10. Memory

Beyond the manual CLAUDE.md, Claude Code has an **automatic memory** system. It observes your patterns and stores preferences that persist across sessions — your preferred language, coding style, project conventions.

You can manage it directly:
- Ask Claude to *"remember that I prefer Tailwind CSS"*
- Ask Claude to *"forget that preference about dark mode"*
- Ask Claude to *"show me what you remember"*

Memory is built in the background as you work. You won't see it in your project directory, but it's always there.

### 11. Compact Context

When the context window fills up (~85–95%), Claude **automatically** summarises the key information and clears the noise, passing that summary into the next part of the conversation.

You can also trigger it manually:

```
/compact keep info about API calls and database schema
```

This gives Claude specific instructions on what to preserve. Memory compacting keeps Claude sharper during long sessions.

### 12. Models

Claude Code uses a **family of AI models**, each with different strengths:

| Model | Speed | Cost | Best For |
|-------|-------|------|----------|
| **Haiku** | Fastest | Cheapest | Simple, quick tasks |
| **Sonnet** | Medium | Mid-range | Most everyday tasks (the all-rounder) |
| **Opus** | Slowest | Most expensive | Complex reasoning and multi-step problems |

Switch mid-conversation with `/model`. The key rule: use Sonnet for most things, Opus when it matters, Haiku for trivial tasks.

### 13. Denying File Access

Not every file should be visible to Claude. Some are massive (wasting context), some contain sensitive data (API keys, passwords), and some are just irrelevant.

Add a **deny list** in `settings.json`:

```
"deny": [
  "Read(.env)",
  "Read(secrets/*)",
  "Read(credentials.json)"
]
```

Blocked files won't appear in search results and can't be read even if you ask directly.

### 14. Flags

Flags are options you add when **launching** Claude Code to customise behaviour for that session:

| Flag | What It Does |
|------|--------------|
| `--model` | Choose which model to use |
| `--allowed-tools` | Control which tools Claude can access |
| `--verbose` | Get detailed output on what Claude is doing |
| `--dangerously-skip-permissions` | Skip all permission checks (not recommended) |
| `--resume` | Resume the most recent conversation |
| `--worktree` / `-w` | Create an isolated work tree |
| `-p` | Run in CLI/headless mode (no interaction) |

Flags are entirely optional — they're just shortcuts for session-level settings.

---

## Part 3: Power Features (Concepts 15–23)

### 15. Extended Thinking

Some tasks need Claude to **reason through the problem** before acting. Extended thinking gives Claude a dedicated budget of tokens to think step by step before taking any action.

It's **on by default** — you no longer need to type "think hard" or "ultrathink." Claude automatically allocates a reasoning budget with a max cap. All you need to know: extended thinking = Claude reasoning before it acts.

### 16. Slash Commands

Type `/` followed by a command name to trigger a specific action. These are your shortcuts:

- `/init` — set up a new project
- `/compact` — shrink the context window
- `/clear` — wipe the conversation
- `/help` — list all available commands

You can create **custom slash commands** by adding markdown files to the `.claude/commands/` folder. See the full reference at the end of this guide.

### 17. Skills

Pre-written instruction files that teach Claude how to do specific tasks at a **higher quality** — building presentations, writing copy, designing frontends, etc.

When a task matches a skill's description, Claude loads those instructions before building. Skills use more context (because the instruction files are loaded in) but dramatically improve output quality.

You can install community skills or create your own. Skills are stored in `.claude/skills/` and each has a `SKILL.md` file as its entry point.

**Rule of thumb:** Use a skill when you want Claude to be *better* at something in your current conversation.

### 18. Hooks

Custom scripts that trigger **automatically** at specific events — no AI tokens consumed. Examples:

- Auto-format every file Claude saves
- Log every command Claude runs
- Run a linter after every code edit
- Validate inputs before allowing changes

Hooks are guardrails that run in the background. Configure them in `settings.json` or use `/hooks` to manage them interactively.

### 19. MCP Servers

**Model Context Protocol** servers connect Claude Code to your external tools — Airtable, Notion, Asana, Slack, GitHub, databases, and dozens more.

Once connected, Claude can pull data from those tools, push updates to them, and interact with your full stack from a single conversation window. This is what makes Claude Code a genuine automation powerhouse — it doesn't just work on your desktop, it works across your entire business.

Manage connections with `/mcp` or `claude mcp add`.

### 20. Sub-Agents

When a conversation gets long, context piles up and quality drops. Sub-agents solve this by spinning up **specialist instances** with their own clean context window.

The main Claude delegates a task → the sub-agent works independently → reports back the result.

Two benefits:
1. **Quality** — a focused specialist with clean context beats a generalist with too much info
2. **Speed** — multiple sub-agents can run in parallel on unrelated tasks

Claude will spin up sub-agents automatically when it deems the architecture necessary. You can also define custom agents in `.claude/agents/`.

**Rule of thumb:** Use a sub-agent when the task is entirely self-contained — *"go analyse this report and come back with findings."*

### 21. Agent Teams

An evolution of sub-agents. The limitation of sub-agents is that they can only report back to the main agent — they can't see each other's work. Agent teams fix this by allowing **direct communication** between teammates through a shared task list.

**When to use what:**
- **Single agent** — one feature, one file, simple task
- **Sub-agents** — independent specialist work, context getting bloated
- **Agent teams** — complex builds requiring real collaboration (e.g., API dev + frontend dev + tester all working in parallel)

### 22. Multimodal / Screenshot Support

You can paste **images and screenshots** directly into Claude Code. Use cases:

- **Bug reporting:** Screenshot the broken UI, paste it in, Claude sees exactly what's wrong
- **Design replication:** Paste in a design you like, ask Claude to build something matching it (expect ~60–70% accuracy on first pass)

Images use context space, but they're much faster than describing visual problems in text.

### 23. Checkpoints

Claude Code **automatically creates snapshots** of your code before every file edit. If something goes wrong:

1. Type `/rewind`
2. See a list of every prompt from your session
3. Pick the point you want to restore to
4. Choose to restore the code, the conversation, or both

No setup needed — checkpoints happen in the background. They're your safety net.

---

## Part 4: Real-World Essentials (Concepts 24–27)

### 24. Git Integration

Connect your GitHub account to Claude Code for **version control**. Git powers the checkpoint system and enables you to:

- Review Claude's changes
- Roll back specific edits
- Collaborate with a team without overwriting each other's work

You don't need to be a Git expert. It runs in the background keeping everything trackable and safe. Use `/install-github-app` to set up automatic PR reviews by Claude.

### 25. CLI / Headless Mode

Add the `-p` flag to run Claude Code **fully autonomously** — no conversation, no approval prompts, no waiting on your input.

```bash
claude -p "Build a REST API with user authentication"
```

Combine with `--allowed-tools` to control what it can and can't do.

**The Ralph Loop** takes this further: a plugin that repeatedly feeds Claude the same prompt with updated files until the task is complete. People have used it to ship entire projects overnight. It's headless mode on steroids.

### 26. Cost / Pricing

Two payment options:

| Option | How It Works | Best For |
|--------|-------------|----------|
| **Claude Pro / Max** | Monthly subscription ($20 / $100 / $200) with usage limits | Most builders — simple, predictable |
| **API Pay-As-You-Go** | Per-token charges | Light or variable usage |

For consistent use, the subscription is almost always the better deal. You don't want to be worrying about token counts mid-build.

### 27. Work Trees

Create **separate, isolated working directories** that each have their own files and branches but share the same repository history.

```bash
claude --worktree feature-auth     # Terminal 1
claude --worktree bugfix-login     # Terminal 2
claude --worktree refactor-api     # Terminal 3
```

Now three Claudes are working on completely different tasks simultaneously. They can't overwrite or interfere with each other. When finished, merge the branch back into your main project.

Sub-agents can also use work trees for full isolation. Work trees = parallel development without the chaos.

---

## Part 5: Bonus Concepts (28–36)

### 28. Plan Mode

One of Claude Code's most valuable features. Instead of jumping straight into writing code, Plan Mode puts Claude into a **read-only state** where it analyses your codebase, gathers requirements, and proposes a detailed plan — without editing any files.

Toggle it by pressing `Shift+Tab` twice (Normal → Auto-Accept → Plan Mode), or start a session in Plan Mode with:

```bash
claude --permission-mode plan
```

Claude will explore your code, ask clarifying questions, and produce a step-by-step implementation plan. You review and refine the plan, then switch back to normal mode (or auto-accept mode) and let Claude execute it.

**When to use Plan Mode:**
- Before major refactors or architecture changes
- When exploring an unfamiliar codebase
- For multi-step features that touch many files
- When you want to review the approach before any code is written

Think of it like approving blueprints before construction starts. You can also press `Ctrl+G` to open the plan in your text editor and tweak it directly.

### 29. Permission Modes

Claude Code has **three permission modes** you can cycle through with `Shift+Tab`:

| Mode | Indicator | Behaviour |
|------|-----------|-----------|
| **Normal Mode** | Default | Claude asks for approval on significant actions |
| **Auto-Accept Mode** | `⏵⏵ accept edits` | Claude executes edits without asking — useful once your plan is locked in |
| **Plan Mode** | `⏸ plan mode` | Read-only — Claude analyses and plans but cannot edit any files |

Cycling through modes during a session is a powerful workflow: plan in Plan Mode, then flip to Auto-Accept to let Claude implement at full speed.

### 30. .claudeignore

Similar to `.gitignore`, this file tells Claude Code which files and directories to **completely ignore** when indexing your project. Use it to keep large or irrelevant files (like `node_modules`, build folders, or massive datasets) out of Claude's awareness — saving context and improving performance.

### 31. Project Structure & /init

When you start a new project, how you scaffold your folder structure matters. A well-organised project means Claude can navigate and build more effectively. Use `/init` to set up your project structure and create the initial `CLAUDE.md` file with Claude's help.

### 32. Error Handling & Debugging Loops

One of Claude Code's most powerful behaviours is its ability to **read error messages, diagnose the issue, and retry automatically**. Understanding this loop — and knowing when to intervene versus letting Claude iterate — is a practical skill. If Claude is stuck in a loop, interrupt it and provide more context or a different approach.

### 33. Environment Variables & .env Files

For any real project, you'll need API keys, database URLs, and other sensitive configuration. Claude Code can help you create and use `.env` files properly, but make sure they're in your deny list so Claude never reads your actual secrets.

### 34. Deployment

Claude Code doesn't just build — it can help you **ship**. It can handle deployment to platforms like Vercel, Netlify, Railway, or a VPS, including build commands, environment configuration, and DNS setup. Knowing how to ask Claude to handle deployment closes the loop from idea to live product.

### 35. Testing & Verification

Beyond just pre-approving test commands, you can instruct Claude (via CLAUDE.md or prompts) to **always write tests alongside features**, then run them to verify its own work. This creates a built-in quality loop where Claude checks itself before moving on.

### 36. Piping & Chaining

You can pipe external content into Claude Code using standard terminal piping:

```bash
cat error.log | claude "What's causing this error?"
git diff | claude "Review these changes"
```

This feeds Claude real data without manual copy-pasting — a significant workflow accelerator.

---

## Part 6: Complete Slash Command Reference

### Session & Conversation

| Command | What It Does |
|---------|-------------|
| `/clear` (aliases: `/reset`, `/new`) | Wipes the entire conversation history for a fresh start. Your files and `CLAUDE.md` are untouched — only the conversational context in memory is reset. Use when switching tasks. |
| `/resume` (alias: `/continue`) | Open an interactive session picker to switch between previous conversations. Shows sessions from the same git repo. Press `R` to rename sessions. |
| `/fork` | Forks the current conversation into a new branch, so you can explore a different direction without losing your existing session. |
| `/rewind` (alias: `/checkpoint`) | Claude Code's undo command. Shows a list of checkpoints from your session and lets you restore code, conversation, or both to any earlier point. Use immediately after an unwanted change. |
| `/rename` | Rename the current session with a descriptive label so it's easy to find later in the session picker. |
| `/export` | Export the current conversation as text to a file or clipboard. Useful for documentation, sharing, or record-keeping. |
| `/compact [instructions]` | Compresses your conversation history by summarising it, freeing up context window space. Optionally add focus like `/compact keep info about API calls`. Reduces context by 60–80% while preserving key decisions. |
| `/exit` (alias: `/quit`) | Exits the Claude Code session (same as pressing `Ctrl+C` twice). |

### Code & Analysis

| Command | What It Does |
|---------|-------------|
| `/diff` | Opens an interactive diff viewer showing all uncommitted changes in your project. Great for reviewing what Claude has done before you commit. |
| `/review` | Triggers a code review of recent changes. Analyses code quality, security, performance, and test coverage. |
| `/security-review` | Runs a comprehensive security review of your code changes, focusing on exploitable vulnerabilities like injection risks, exposed credentials, and insecure configurations. |
| `/plan` | Enters Plan Mode — Claude switches to read-only and analyses your codebase, gathers requirements, and proposes a plan without editing any files. (Can also toggle with `Shift+Tab`.) |

### Context & Memory

| Command | What It Does |
|---------|-------------|
| `/context` | Visualises your current context window usage — how much space is used and what's consuming it. Useful for spotting when you're approaching the limit or if skills are being excluded. |
| `/memory` | Opens the `CLAUDE.md` file for direct editing. Add rules like *"always use absolute imports"* or *"commit messages in English"* — they'll persist across all future sessions. |
| `/cost` | Displays real-time token usage and estimated cost for your current session. Check regularly if on an API budget. |

### Configuration

| Command | What It Does |
|---------|-------------|
| `/config` (alias: `/settings`) | Opens the settings interface for configuring Claude Code's behaviour, permissions, and preferences. |
| `/permissions` (alias: `/allowed-tools`) | Manage which actions Claude can take without your approval. Add commands to an allow list so they get saved to `settings.json`. |
| `/status` | Shows version info, current model, account details, and session status at a glance. |
| `/model` | Switch between AI models (Haiku, Sonnet, Opus) mid-conversation. Match the model to the task: Haiku for simple, Sonnet for most things, Opus for complex reasoning. |
| `/fast` | Toggle fast mode on/off — trades some output quality for quicker responses. Useful for simple, repetitive tasks. |
| `/output-style` | Switch the output style Claude uses for responses (e.g., concise vs. detailed). |
| `/theme` | Change the colour theme of the Claude Code terminal interface. |
| `/vim` | Toggle Vim-style keybindings for editing within Claude Code. |
| `/statusline` | Configure the status line display at the bottom of the terminal — customise what info is shown. |
| `/terminal-setup` | Configure terminal keybindings and display settings for your environment. |
| `/keybindings` | Open the keybindings configuration to customise keyboard shortcuts. |

### Tools & Integrations

| Command | What It Does |
|---------|-------------|
| `/mcp` | Manage MCP (Model Context Protocol) server connections — add, remove, or configure connections to external tools like Airtable, Notion, Slack, etc. |
| `/hooks` | Manage hook configurations interactively — view, create, and edit the automated scripts that trigger at specific events. |
| `/ide` | Manage IDE integrations — connect Claude Code to VS Code or other editors for a smoother workflow. |
| `/plugin` | Discover, install, and manage plugins from community marketplaces. Plugins bundle slash commands, agents, skills, and hooks together. |
| `/agents` | Manage your custom AI sub-agents — view, create, and configure specialist agents for delegated tasks. |
| `/add-dir` | Add additional working directories to your current session, expanding what Claude can see and work with. |
| `/skills` | List all available skills — both built-in and custom. Shows which skills Claude can auto-invoke based on task descriptions. |

### GitHub

| Command | What It Does |
|---------|-------------|
| `/pr-comments` | Fetches and displays GitHub PR comments for the current branch, so you can address feedback directly in Claude Code. |
| `/install-github-app` | Set up the Claude GitHub App so Claude automatically reviews your pull requests. Finds real logic errors and security issues — customise the review prompt to reduce noise. |

### Accounts

| Command | What It Does |
|---------|-------------|
| `/login` | Sign in or switch Anthropic accounts. Also useful for refreshing your auth token without restarting the session if you hit a 401 error. |
| `/logout` | Signs you out of your current Anthropic account. |
| `/upgrade` | Opens the upgrade page to move to a higher plan (Pro → Max, etc.). |
| `/passes` | Share a free week of Claude Code with someone — available if your account is eligible. |
| `/usage` | Shows your current plan usage and rate limits — how much of your allowance you've consumed. |
| `/extra-usage` | Configure extra usage settings if you need to go beyond your plan's default limits. |
| `/privacy-settings` | View and update your privacy settings — control how your data is handled. |

### Utilities

| Command | What It Does |
|---------|-------------|
| `/help` | Displays the full list of all available slash commands, including custom and MCP commands. Your starting point when you're unsure what's available. |
| `/copy` | Copies Claude's last response directly to your clipboard. Quick way to grab output without selecting text. |
| `/init` | Initialises a new project by creating a `CLAUDE.md` file with your project structure, conventions, and preferences. The first command to run on any new project. |
| `/doctor` | Checks your Claude Code installation health. Run after updates to verify environment compatibility. Diagnoses common configuration issues. |
| `/feedback` (alias: `/bug`) | Submit feedback or report a bug directly to Anthropic from within Claude Code. |
| `/release-notes` | View the changelog to see what's new, fixed, or changed in the latest Claude Code updates. |
| `/stats` | Visualise your daily usage and streaks — see how actively you've been using Claude Code over time. |
| `/insights` | Generate a usage report with patterns and suggestions — helps you understand how you're using Claude Code and where you can improve. |
| `/tasks` | List all background tasks currently running — useful when Claude has kicked off long-running processes. |

### Platform

| Command | What It Does |
|---------|-------------|
| `/desktop` (alias: `/app`) | Continue your current session in the Claude desktop app for a richer interface. |
| `/mobile` (aliases: `/ios`, `/android`) | Generates a QR code to continue your session on the Claude mobile app. |
| `/sandbox` | Toggle sandbox mode on/off — runs Claude in an isolated environment for safer experimentation. |
| `/remote-control` (alias: `/rc`) | Enable remote control from claude.ai — lets you manage your terminal Claude Code session from the web interface. |
| `/remote-env` | Configure a remote environment for Claude Code to connect to (e.g., a cloud VM or remote server). |
| `/chrome` | Configure Claude in Chrome — set up the browser extension integration. |
| `/install-slack-app` | Install the Claude Slack app to bring Claude Code capabilities into your Slack workspace. |

### Bundled Skills (Invoked Like Slash Commands)

These ship with Claude Code and are prompt-based — Claude reads a playbook and orchestrates the work.

| Command | What It Does |
|---------|-------------|
| `/simplify` | Reviews your recently changed files for code reuse, quality, and efficiency issues, then fixes them. Spawns three review agents in parallel. Run after implementing a feature to clean up. Optionally add focus: `/simplify focus on memory efficiency`. |
| `/batch <instruction>` | Orchestrates large-scale changes across a codebase in parallel. Use for sweeping refactors or mass updates across many files. |

### Custom Commands

You can create your own slash commands by placing markdown files in these directories:

- **Project commands:** `.claude/commands/` — shared via git, project-specific
- **Personal commands:** `~/.claude/commands/` — available across all your projects

The filename becomes the command name. For example, `.claude/commands/review.md` creates the `/review` command.

Custom commands support:
- `$ARGUMENTS` — captures everything typed after the command
- `!backtick` syntax — embeds bash command output
- `@filename` — references specific files
- YAML frontmatter — for configuring allowed tools, model, and description

---

## Quick Reference: Useful Command Chains

| Scenario | Command Sequence |
|----------|-----------------|
| **Starting a new project** | `/init` → `/model` → start building |
| **Long session management** | `/cost` → `/compact` → `/cost` |
| **Troubleshooting** | `/doctor` → `/clear` → `/login` |
| **End of session** | `/cost` → `/memory` → `/logout` |
| **After a bad change** | `/rewind` → select restore point |
| **Context getting bloated** | `/context` → `/compact [keep X]` |

---

## Quick Reference: Essential CLI Flags

| Flag | Example | Purpose |
|------|---------|---------|
| `--resume` | `claude --resume` | Resume most recent conversation |
| `--model` | `claude --model opus` | Start with a specific model |
| `-p` | `claude -p "build X"` | Headless/CLI mode — no interaction |
| `-w` / `--worktree` | `claude -w feature-auth` | Create isolated work tree |
| `--allowed-tools` | `claude --allowed-tools Read,Write` | Restrict available tools |
| `--verbose` | `claude --verbose` | Detailed output on every action |
| `--permission-mode` | `claude --permission-mode plan` | Start in a specific mode (plan, auto-accept) |
| `--dangerously-skip-permissions` | *(not recommended)* | Skips all permission checks |

---

*Bookmark this guide and come back to it whenever you hit a concept you don't understand. The best way to learn Claude Code is to start building — the terminology will click as you use it.*
