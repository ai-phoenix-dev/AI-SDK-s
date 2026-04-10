# Claude Cowork Starterpack

*A practical reference for getting started with Cowork. Built from the Skilljar Anthropic course and fact-checked against official Anthropic documentation.*

---

## Table of Contents

- [What is Cowork?](#what-is-cowork)
- [Requirements](#requirements)
- [Installing Claude Desktop](#installing-claude-desktop)
- [Opening Cowork](#opening-cowork)
- [Working in a Folder](#working-in-a-folder)
- [Projects](#projects)
- [Instructions: Global vs. Folder](#instructions-global-vs-folder)
- [Skills](#skills)
- [Memory](#memory)
- [Connectors](#connectors)
- [Claude in Chrome](#claude-in-chrome)
- [Computer Use (Fallback)](#computer-use-fallback)
- [Mobile / Dispatch](#mobile--dispatch)
- [Scheduled Tasks](#scheduled-tasks)
- [File and Document Tasks](#file-and-document-tasks)
- [Research and Analysis](#research-and-analysis)
- [Permissions and Safety](#permissions-and-safety)
- [Managing Usage](#managing-usage)
- [Plugins](#plugins)
- [Connectors vs. Plugins — Quick Clarification](#connectors-vs-plugins--quick-clarification)
- [Common Pitfalls](#common-pitfalls)
- [Prompt Patterns Cheat Sheet](#prompt-patterns-cheat-sheet)
- [Glossary](#glossary)
- [Official Documentation](#official-documentation)
- [The Main Idea](#the-main-idea)

---

## What is Cowork?

Cowork is Anthropic's agentic AI system for knowledge work, built on the same architecture that powers Claude Code but wrapped in a visual interface — no terminal required. Instead of responding one prompt at a time, Claude can take on complex, multi-step tasks, execute them on your behalf, and deliver finished work (formatted documents, organized files, synthesized research, etc.).

In short: regular chat *describes* how to do things; Cowork *actually does them* by reading, editing, and creating files in folders you grant access to.

---

## Requirements

- **Claude Desktop app** for macOS or Windows (not available on web or mobile)
- **Paid Claude plan** — Pro, Max, Team, or Enterprise
- **Active internet connection** throughout the session
- **Desktop app must stay open** while Claude is working — closing it ends the session

> If Cowork isn't showing up, confirm you're on a paid plan and that your desktop app is up to date.

---

## Installing Claude Desktop

Cowork lives inside the Claude Desktop app, so installing the app is step one.

1. Go to the official downloads page: **https://claude.com/download**
2. Pick the version for your operating system:
   - **macOS** (Apple Silicon or Intel)
   - **Windows** (x64 or ARM64)
3. Run the installer:
   - **macOS:** open the `.dmg` and drag Claude into your Applications folder.
   - **Windows:** run the `.exe` installer — it will download the remaining files, so keep your internet connection active.
4. Launch Claude from your **Applications folder** (macOS) or **Start menu** (Windows).
5. Sign in with your Anthropic account (or Google sign-in). You'll need a **paid plan** for Cowork — if prompted to upgrade, do that first.
6. Optional setup prompts: you can enable a **keyboard shortcut** and a **menu bar / system tray launcher** for quick access from anywhere on your system.

Once signed in, you're ready to open Cowork.

### Enterprise deployment

For managed environments, Anthropic provides **MSIX installers (Windows)** and **PKG installers (macOS)** with support for controlled version updates, SSO, and pre-approved desktop extensions.

---

## Opening Cowork

1. Launch Claude Desktop.
2. Find the mode selector at the top of the window (tabs for **Chat**, **Cowork**, and **Code**).
3. Click the **Cowork** tab — this switches you into "Tasks" mode.
4. Describe the task you want Claude to complete, review its approach, then let it run.

---

## Working in a Folder

- Click **Work in a folder** and select a directory on your computer.
- Claude can **read, create, and edit** files directly in that folder.
- Supported file types include PDFs, spreadsheets, Word docs, and many more.
- Claude **asks permission before making changes**, and shows its planned actions before executing — especially for destructive operations like deletions.
- You can grant one-time access or choose "Always Allow" for folders you use often.

> **Safety tip:** Start with non-critical folders while you learn how Cowork behaves. Avoid granting access to folders with sensitive financial, healthcare, or personal records.

---

## Projects

A **project** turns a folder into a persistent, self-contained workspace with its own:

- Files
- Links
- Instructions
- Scheduled tasks
- Memory

Projects let Claude keep context across sessions, which makes them especially useful for recurring or long-running work. When you create a project, you can name it, choose where to save it on your computer, add instructions, and attach additional files.

---

## Instructions: Global vs. Folder

Cowork supports two layers of standing instructions:

- **Global instructions** — apply to *every* Cowork session. Set these under **Settings > Cowork > Global instructions**. Use them for your preferred tone, output format, or background about your role.
- **Folder instructions** — project-specific context tied to a selected folder. Claude can even update these on its own during a session.

---

## Skills

**What they are:** Skills are markdown files that encode *how to do something* — domain expertise, step-by-step workflows, formatting rules, style guides. Claude draws on them automatically when a relevant task comes up, without you having to ask.

Think of a skill as a repeatable recipe. Once you've written one for a task you do regularly, you stop explaining it every time.

**Built-in skills:** Cowork ships with skills for common file operations — **pdf**, **docx**, **pptx**, **xlsx**, and canvas-design. These load automatically when you ask Claude to work with those file types. No setup required.

**Custom skills:** The real power comes from skills you write yourself. Examples of useful custom skills:

- A **brand-guidelines skill** so every deck, doc, and sheet comes out in your brand voice and styling.
- A **weekly briefing skill** that defines exactly how you want your Monday morning briefing formatted.
- A **client email skill** that captures your writing voice and common patterns.

**How to create one:**

- The easiest way is **Skill Creator**, a built-in tool that interviews you about what you want and generates a properly structured skill file. Type `/skill-creator` in any Cowork task to start.
- You can also write skills manually — they're just markdown files with a `SKILL.md` entry point and optional supporting files.
- Skills can be toggled on or off individually.

**Skills compound with other features.** A skill encodes *what to do*; a scheduled task decides *when*; a plugin bundles skills with connectors and commands for a whole role. Together they turn Cowork from a general assistant into something shaped around your actual work.

---

## Memory

Cowork has memory that can carry context across sessions — but with one important limitation:

> **Memory in Cowork is project-scoped only.** It's supported within projects but **not retained across standalone (non-project) Cowork sessions**. If continuity matters, use a project.

**What memory does for you:**

- Remembers context from tasks you've run in a project and applies it to future tasks in the same project.
- Scoped per project — what Claude learns in one project doesn't carry over to others. This is a feature, not a bug: client work stays separate, research projects don't cross-contaminate.

**What's excluded from memory:**

- Sensitive data like **passwords, financial details, and health information** is excluded by default.

**Managing what Claude remembers:**

- You can view, edit, and delete what Claude remembers at any time.
- Enterprise admins can disable memory organization-wide.
- Deleted conversations are removed from memory synthesis.

> **Rule of thumb:** If you want continuity on a piece of work, do it inside a project. If you want a clean slate, use a standalone Cowork session.

---

## Connectors

**What they are:** Connectors are single-purpose integrations that link Cowork to one external service at a time — Slack, Google Drive, Gmail, Google Calendar, Notion, Microsoft 365, Salesforce, Linear, Asana, Jira, and many more. Each connector is effectively an MCP (Model Context Protocol) server that gives Claude a defined way to read from and act on that specific tool.

**How they work:**

- Once a connector is authorized, you can refer to the tool naturally in your prompts ("check my calendar for Friday", "pull the latest deals from Salesforce", "post a summary in #product-updates").
- Claude can both **read** data from the tool and **take actions** in it — drafting emails, sending messages, creating calendar events, saving files, updating records, etc.
- Connectors work alongside local files, which is where Cowork's real power shows up: pull data from an external service and save it locally, or use local files as input for an action in an external tool.
- Cowork automatically picks the **fastest, most precise** path for a task: if a connector exists for what you need, it uses the connector first because it's quicker and less error-prone than navigating the app visually through computer use.

**Two types of connectors:**

- **Web connectors** — browser-based APIs (Gmail, Drive, Slack, Notion, etc.). These work through the web service's API.
- **Desktop extensions** — MCP servers that run locally on your machine, useful for tools that live on your computer.

**Where to manage them:** Go to **Settings > Connectors > Browse connectors** in Claude Desktop, or open **Customize** in the Cowork sidebar, which groups your plugins, skills, and connectors in one place.

**Permissions:** You explicitly authorize each connector and can revoke access at any time. Nothing connects silently — Claude can only reach tools you've turned on. Tool permissions can be set per category (read-only, write/delete) to **Always allow**, **Needs approval**, or **Blocked**.

> **Team/Enterprise note:** Admins can control which connectors are available to the organization, and connector authorizations can be managed centrally.

---

## Claude in Chrome

For websites that don't have a connector — like internal dashboards or vendor portals — you can enable **Claude in Chrome** as a connector.

- It's a browser extension that lets Cowork open pages, read content, and interact with them during tasks.
- Permissions are granted per site.
- Useful when the work lives in a web app with no direct API.

---

## Computer Use (Fallback)

When there's no connector *and* no Chrome extension for what you need, Cowork can fall back on **computer use** — Claude directly clicks, types, and navigates your desktop apps just like you would.

- Available in Cowork and Claude Code on Pro and Max plans (research preview).
- Runs outside the normal sandbox, so it's interacting with your real desktop.
- **Don't** use it on apps with sensitive data (banking, healthcare, government).
- Start with simple, low-risk tasks and monitor Claude's work, especially early on.

---

## Mobile / Dispatch

You can assign tasks to Cowork from your phone using **Dispatch** — Claude runs on your desktop and delivers results back to your phone. Useful for firing off work while you're away from your computer.

**Requirements:**

- **Pro or Max plan** (research preview).
- Both the **Claude Desktop app** and the **Claude mobile app** installed, updated, and signed into the same account.
- The desktop and mobile apps **paired** via QR code.
- Your **computer must be awake** and the **desktop app open** for Claude to complete tasks — Dispatch doesn't run in the cloud; it just lets you remote-control your desktop from your phone.

**How to set it up:**

1. On your Claude Desktop sidebar, click **Dispatch**, then **Get started**.
2. Scan the QR code with your phone.
3. On your phone, open the Claude mobile app > Dispatch.
4. From there, you can send tasks like "check my dashboard and summarize today's metrics" — Claude runs them on your desktop and sends the results back.

You get one continuous conversation that follows you from phone to desktop. Files Claude creates live on your desktop as usual.

> **Safety reminder:** Giving your phone the ability to trigger real actions on your computer creates a chain — phone → Claude → desktop apps and files. Start with low-stakes tasks and monitor until you trust the workflow.

---

## Scheduled Tasks

> ⚠️ **Important:** Scheduled tasks **only run while your computer is awake and the Claude Desktop app is open**. If your machine is asleep, shut down, or the app is closed when a task is due, that run is **skipped** — Cowork will then run it automatically once your computer wakes up or you reopen the app, and notify you it was delayed. Plan cadences around times your computer is actually on.

Scheduled tasks run any Cowork task automatically on a cadence you set. The task can be anything that already works well as a one-off — a prompt you've written, a plugin skill, or a refined workflow. Once it's reliable, you stop prompting for it each time.

> *Example:* "Every Monday at 9am, pull my calendar and draft a weekly priorities email."

**Available cadences:** hourly, daily, weekly, weekdays, or manually (on-demand).

### Setting one up

There are two ways to create a scheduled task:

1. **From inside a conversation** — type `/schedule` in any Cowork task. Claude walks you through the cadence, the folder, and what the output should look like. This method is best when you're still shaping the idea, because Claude helps refine it.
2. **From the sidebar** — click **Scheduled** in the left sidebar, then **New task** in the upper right. This works best when you already have a well-defined prompt you want to drop in.

There's an approval step before a task goes live, since you're signing off on something that will run repeatedly. Once approved, it runs on its own.

> **Worth knowing:** The prompt you write initially won't stay exactly as you wrote it. After the first run, Claude rewrites it based on what it learned — so it knows exactly what to do, where to find the info, and which connectors to use on subsequent runs.

### How runs work

- Each scheduled task runs as **its own fresh Cowork session**, with full access to your files, connectors, plugins, and skills — the same capabilities as a manual session.
- Tasks only fire while your **computer is awake and the Claude Desktop app is open**.
- If your computer is asleep or the app is closed when a task is due, Cowork **skips that run**, then runs it automatically once your computer wakes or you reopen the app — and notifies you it was delayed.
- Keep this in mind when writing prompts: a 9am task might actually run at 11pm if your machine was asleep all day. If timing matters, add guardrails directly into the prompt (e.g. "Only review today's items. If it's after 5pm, skip and summarize what was missed instead.").

> 💡 **Tip:** If you rely on scheduled tasks hitting exact times, prevent your computer from sleeping during those windows. On macOS, use **System Settings > Lock Screen / Battery** to adjust sleep timers, or run a tool like `caffeinate` / Amphetamine. On Windows, adjust **Settings > System > Power & battery > Screen and sleep**. Note that closing a laptop lid still triggers sleep on most setups.

### Managing scheduled tasks

From the **Scheduled** area in the sidebar, you can:

- Review past runs (including skipped ones)
- Edit the instructions or cadence
- Pause or resume a task
- Trigger a task on demand
- Delete a task

Task management actions like pausing and running on demand are done from the sidebar, not through `/schedule`.

### Scheduled tasks and projects

If you create a scheduled task from inside a project, it lives alongside that project's other work — a quick way to see everything running on a cadence for one piece of work in one place.

### A common pattern: skills + scheduling

Scheduled tasks and skills compose naturally. A **skill encodes what to do**; a **scheduled task decides when**. A briefing skill scheduled for 8am weekdays means the briefing is waiting every morning.

But you don't need a skill to schedule something. Any task that works well is a candidate.

### Email automation: draft, don't send

Scheduled tasks can reply to emails via the Gmail connector, but the safer pattern for unattended runs is to have Claude **create drafts** rather than send directly. You review the drafts in Gmail on your own time, tweak what needs tweaking, and send manually.

- ✅ Safe to automate: standard acknowledgments, low-stakes confirmations, out-of-office style replies.
- ❌ Never automate: anything involving money, contracts, client stakes, emotionally sensitive content, or replies where being wrong causes real damage.

---

## File and Document Tasks

### Key takeaways

- **Cowork produces real files.** Presentations with editable charts. Spreadsheets with working formulas. Documents with track changes. The files themselves are saved to your drive, ready to open.
- **The output is native.** A chart in a Cowork-made deck is an editable chart — you can click in, adjust the data, change the formatting, same as anything you made by hand. Not a flat image or export.
- **Templates and brand rules compound.** Once you've made a brand-guidelines skill, every file Cowork produces can reference it, so outputs stay consistent across decks, docs, and sheets without re-explaining your style each time.

### Tasks to reach for early

These prompts are good starting points. Notice the shape: each one names the **input**, the **transformation**, and the **output**.

**Organize what you have:**

- *"Sort my Downloads folder by file type into dated subfolders."*
- *"Rename all files in this folder using a consistent date-first format."*
- *"Create a formatted expense report from the receipts in this folder."*

**Create what you need:**

- *"Build a project tracking spreadsheet from these notes, with status columns and a summary view."*
- *"Turn these meeting notes into a slide deck. Use the brand-guidelines skill."*
- *"Combine the transcripts and notes in this folder into a formatted report."*

### The prompt pattern

Every good Cowork file/document prompt has three parts:

- **Input** — where the source material is. *"my Downloads folder"*, *"these meeting notes"*, *"this folder"*.
- **Transformation** — what to do with it. *"sort by type"*, *"turn into a slide deck"*, *"combine into"*.
- **Output** — what format to produce. *"dated subfolders"*, *"a spreadsheet with a summary view"*, *"a formatted report"*.

> *"Clean up my files"* has none of these elements. *"Sort my Downloads by file type into dated subfolders"* has all three. The first gets you a clarifying question. The second gets you work.

### Put it into practice

Take one of the prompts above. Replace the specifics with your own: your folder, your file types, your output format. Run it.

---

## Research and Analysis

### Where the shape of the work matters

Both chat and Cowork can help with research and analysis. The difference is in the **shape** of the work that fits each.

Chat is excellent when the material fits in one conversation: you can paste it, discuss it, iterate turn by turn. Cowork fits better when the work has one or more of these qualities:

- **Volume.** Too many files to paste, or files too large to hold at once. Cowork reads them in place — no upload step, and you're not bounded by what fits in a single chat.
- **Parallelism.** When the task is *"do the same analysis across N items,"* Cowork can process them simultaneously rather than one at a time (this is where sub-agents shine).
- **In-place computation.** Cowork can run code on files where they live and write results back to disk. No upload-and-re-download cycle. The output lands where you need it.

None of these are things chat *can't* touch — they're things Cowork is built to handle more naturally when they're the shape of the work.

### Examples of this shape

**Research synthesis**

Combine notes, articles, papers, and saved research into a coherent report. The value at scale comes from the cross-referencing: Cowork holds all the sources at once and can find connections you'd miss reading sequentially.

> *"Read everything in the research folder and write a synthesis report. Where do the sources agree? Where do they contradict each other? Flag any claim that only one source makes."*

**Transcript analysis**

Extract themes, decisions, and action items from a collection of meeting notes, interviews, or recordings. A few transcripts fit fine in a chat — a large batch benefits from Cowork reading them in parallel, and in particular, finding the places they *disagree*.

> *"Read all transcripts in this folder. What did most people agree on? Who disagreed, and what do those people have in common?"*

You might learn that the outliers share a trait. That's the insight buried at scale.

**Data analysis**

Statistical work on your data files: outlier detection, cross-tabulation, time-series. When the data lives on your drive, Cowork can work on it in place and write the results right back where you need them.

> *"For each customer in this file, calculate month-over-month usage change. Flag accounts with three consecutive months of decline and write a summary to the same folder."*

**Knowledge synthesis**

Point Cowork at your own accumulated notes, journals, or project files and ask what patterns it finds.

> *"Read all my project notes from the last six months. What questions keep coming up? What did I decide in one project that contradicts what I decided in another?"*

### The framing: ask for the signal

The most useful prompts here aren't *"summarize everything."* They're **the question you'd answer yourself if you had the time**. Some examples of sharpening a vague prompt into an actionable one:

- *"Summarize these transcripts"* → *"What did most people agree on? Who disagreed, and what do they have in common?"*
- *"Analyze this data"* → *"Which accounts are at risk based on the last three months? What's the common pattern?"*
- *"Review these papers"* → *"Where do these papers contradict each other? Which claims need the most caveats?"*

The sharper question gets you something actionable. *"Summarize"* gets you a wall of text you still have to read.

### Put it into practice

Think of a body of input you've been putting off working through — a folder of call notes, a dataset, a collection of saved research. Ask Cowork the sharp question. What's the outlier? What's the contradiction? What would change your decision?

---

## Permissions and Safety

Cowork can read and write real files and connect to real systems. These are the boundaries that shape how that works:

- **Isolated execution** — Work runs in an isolated environment (a virtual machine) on your computer, separate from your operating system. Cowork can't reach what it hasn't been granted.
- **Controlled file access** — You decide which folders Cowork can see. No grant, no access. Permissions can be one-time or "Always Allow" for folders you use often.
- **Network policies respected** — Cowork follows your organization's network rules. Restricted environments stay restricted. (Note: network egress permissions don't apply to the web search tool or MCPs, including Claude in Chrome.)
- **Deletion is gated** — Permanent deletion requires your explicit approval. You'll always see a prompt first before files are removed.
- **Plan before act** — For significant actions, Claude shows you what it plans to do and waits for your approval. You can redirect, refine, or take a different approach at any step.

### Audit, compliance, and regulated work

A few things worth knowing up front:

- Cowork **conversation history is stored locally** on your machine, not on Anthropic's servers.
- Cowork activity is **not captured** in Audit Logs, Compliance API, or Data Exports.
- Anthropic explicitly advises **not** using Cowork for HIPAA, FedRAMP, or FSI-regulated workloads.
- Team and Enterprise admins can toggle Cowork on or off for their organization at any time.

If you have workloads with regulatory requirements, check your plan's current documentation before routing anything sensitive through Cowork.

### Reviewing what Cowork did

Before you send an output onward or act on a result, **review it**. The more polished an output looks, the more a second look is worth — Cowork's confidence is the same whether the work is right or wrong. Your review catches the difference.

The habit:

1. Open the file.
2. Check a number.
3. Follow one thread of reasoning.

Three small checks cost you a minute and save you from shipping something wrong.

---

## Managing Usage

Cowork uses more of your allocation than chat does — multi-step, long-running agentic work is more compute-intensive than a single turn. A few habits help you spend it well:

- **Batch related work.** Starting a fresh session has overhead. If you have several related tasks, do them in one session rather than opening separate ones.
- **Use chat for tasks that fit it.** If a task doesn't need your files, your connected tools, or a real output file, chat is often faster and less resource-intensive. The quick test: *"Does this need my files, tools, or a real output?"* If no, use chat.
- **Monitor where you stand.** Check **Settings > Usage** periodically, especially as you're building habits and learning what eats the most allocation.

### Choosing the right model

Which model you use also affects consumption. Claude models come in three capability tiers that trade off capability against cost:

- **Opus** — handles the most complex multi-step work. Uses the most allocation. Reach for it when the task genuinely needs deep reasoning, long-horizon planning, or tricky edge cases.
- **Sonnet** — the sensible default for everyday tasks. Good balance of capability and efficiency.
- **Haiku** — the quickest and lightest. Great for simple, well-defined tasks where speed matters more than depth.

Match the model to what the task needs rather than defaulting to the highest tier for everything. A file-renaming task doesn't need Opus; a cross-referenced research synthesis across 40 papers probably does.

### Reflection questions

- Do you have any workflow where audit and compliance characteristics matter? If so, check your plan's current documentation before running it through Cowork.
- Are you running tasks in Cowork that would fit just as well in chat? That's an easy place to save allocation.
- When did you last open a Cowork output and actually check something in it before sending it onward?

---

## Plugins

**What they are:** Plugins are a higher-level bundle that packages **skills, connectors, slash commands, and sub-agents** together into a single installable unit. If a connector is one component (one integration), a plugin is a complete specialized agent built from many components, pre-configured for a specific role or workflow.

The idea: instead of setting up skills, connectors, and commands individually for, say, a sales workflow, you install a Sales plugin and Claude is ready to work like a sales specialist from the first conversation.

**What's inside a plugin:**

- **Skills** — domain expertise, best practices, and step-by-step workflows Claude draws on automatically when relevant (e.g. how to draft a client email, how to structure a financial model).
- **Connectors** — the external tools the plugin needs (CRM, knowledge base, email, etc.), wired up via MCP.
- **Slash commands** — explicit shortcuts you can trigger, like `/client-updates`, `/earnings`, or `/ic-memo`.
- **Sub-agents** — parallel workers Claude can spin up to handle pieces of a task simultaneously (e.g. processing 20 files with 5 sub-agents handling 4 files each).

Everything is file-based (markdown and JSON, no code required), which makes plugins easy to build, edit, fork, and share.

**Where to find them:** Anthropic maintains a growing library of plugins covering sales, finance, legal, marketing, HR, engineering, design, operations, data analysis, and more. They're open-sourced on GitHub (e.g. the `knowledge-work-plugins` and `financial-services-plugins` repos), and you can browse and install from directly inside Cowork.

**How to install a plugin:**

1. Open Claude Desktop and switch to the **Cowork** tab.
2. Click **Customize** in the left sidebar — this brings your plugins, skills, and connectors together in one place.
3. Click **Browse plugins** to open the full library.
4. Click **Install** on a plugin you want. You can also upload a custom plugin file if you've built one or received it from a colleague.
5. Installed plugins are saved **locally** to your machine.

**Customizing a plugin:**

Click **Customize** on any installed plugin and Cowork opens a new task where Claude walks you through adjusting its skills and connectors to match how you work. You can tweak terminology, swap connectors for your specific tool stack, or change the workflow steps to match your team's actual process.

**Building your own:**

Cowork includes a built-in plugin called **Plugin Create** that interviews you about what you want, then assembles the skills, connectors, and commands into a plugin package. You can also start from an Anthropic template on GitHub and modify it, since plugins are just markdown files held together by a `plugin.json` manifest.

**Example of a plugin in action:**

Without a plugin, a client-update workflow might mean: open Notion → check who's due → ask Claude to draft an email for each client → copy each draft into Gmail. Five clients, five manual loops.

With a client-management plugin, you type `/client-updates` in Cowork and the plugin pulls active projects from Notion, drafts an update for each client using your writing skill, flags anything overdue, and drops the drafts in Gmail — one command, five clients handled.

**Team and Enterprise:**

Owners on Team or Enterprise plans can distribute plugins across the organization through **plugin marketplaces**. A few differences there:

- Organization-managed plugins **can't be edited** by individual users, keeping shared tooling consistent.
- Some plugins may be **auto-installed** for team members (you can uninstall if you don't need them).
- Admins can control who installs what, and create private marketplaces with org-specific plugins.

---

## Connectors vs. Plugins — Quick Clarification

People mix these up, so to be clear:

- A **connector** is a single integration link between Claude and one external tool (e.g. the Gmail connector).
- A **plugin** is a higher-level package that can include **multiple connectors plus skills, slash commands, and sub-agents**, all configured together for a specific job function.

Think of connectors as individual components and plugins as complete, specialized agents built from those components.

---

## Common Pitfalls

Things that trip people up, and how to avoid them.

**"Cowork tab is missing."** Usually means your desktop app is out of date, or you're on a free plan. Update the app; confirm you're signed in to a paid plan.

**Scheduled tasks not firing.** Almost always because the computer was asleep or the app was closed when the task was due. Check the task's run history — you'll see skipped runs. Prevent sleep or accept the delayed-run behavior.

**Scheduled task stalls on folder permission.** If you haven't set "Always Allow" on the working folder, the task sits waiting for a permission prompt nobody will ever see. Grant Always Allow before scheduling.

**Connector authentication failure mid-run.** Connector auth tokens can expire. If a scheduled task suddenly starts failing, go to **Customize > Connectors**, disconnect, and reconnect the relevant service.

**Assuming Google Chat is a connector.** It isn't. Anthropic's Google Workspace connectors cover Gmail, Drive, and Calendar — but **not Google Chat**. Use Slack or email instead for notifications from scheduled tasks.

**The "prompt rewriting after first run" gotcha.** After its first run, Claude rewrites your scheduled task prompt based on what it learned. If the original prompt was ambiguous, the rewrite locks in whatever interpretation Claude landed on — which may not be what you meant. Write scheduled-task prompts as precisely as you can on day one.

**Confusing Gmail and Calendar in prompts.** Saying "check my calendar" when you mean "check my email" leads to Claude using the wrong connector. Be explicit about which tool you want touched, especially for unattended runs.

**Vague prompts → clarifying questions (or worse, guesses).** *"Clean up my files"* isn't actionable. *"Sort my Downloads folder by file type into dated subfolders"* is. Interactive sessions get clarifying questions; scheduled tasks get guesses.

**Standalone Cowork sessions forgetting context.** Memory in Cowork is **project-scoped only**. If you want continuity, work inside a project, not a standalone session.

**Trusting polished output.** A well-formatted, confident-sounding output can still be wrong. Open the file, check a number, follow one thread of reasoning before you ship it.

**Defaulting to Opus for everything.** Opus burns usage fast. Match the model to the task — use Sonnet for most things, Haiku for simple ones, Opus only when you genuinely need it.

---

## Prompt Patterns Cheat Sheet

Quick reference for the patterns that turn up across Cowork work.

### Input / Transformation / Output (file & document tasks)

Every good file task names three things:

- **Input** — where the source is
- **Transformation** — what to do with it
- **Output** — what format to produce

> ❌ *"Clean up my files"*
> ✅ *"Sort my Downloads folder by file type into dated subfolders."*

### Ask for the signal (research & analysis)

Don't ask for a summary — ask the question you'd answer yourself if you had the time.

> ❌ *"Summarize these transcripts"*
> ✅ *"What did most people agree on? Who disagreed, and what do they have in common?"*

> ❌ *"Analyze this data"*
> ✅ *"Which accounts are at risk based on the last three months? What's the common pattern?"*

### Draft, don't send (email automation)

For unattended email work, default to drafts so you review before anything goes out.

> ✅ *"Create a draft reply and save it to Drafts. Do NOT send it."*

### Guardrails in the prompt (scheduled tasks)

For scheduled tasks that might run at unexpected times, put timing guardrails in the prompt itself.

> ✅ *"Only review today's items. If it's after 5pm, skip and summarize what was missed instead."*

### Explicit file paths and names (any output task)

Don't let Cowork guess where files should go or what to name them — tell it.

> ✅ *"Save the report to `Weekly Reports/` as a markdown file named `YYYY-MM-DD-report.md` using the actual date of the run."*

### The test for when to use Cowork vs. chat

Ask: *"Does this need my files, my connected tools, or a real output file?"*

- **Yes** → Cowork
- **No** → Chat (faster, lighter, less allocation)

---

## Glossary

- **Cowork** — Anthropic's agentic mode inside the Claude Desktop app. Claude can read and write real files, use connectors, and complete multi-step tasks.
- **Chat** — The standard conversational mode. Good for discussions, Q&A, and tasks that don't need file access.
- **Code** — Claude Code, the developer-focused mode in Claude Desktop with Git integration, diff views, and coding-specific workflows.
- **Project** — A persistent Cowork workspace with its own folder, files, instructions, scheduled tasks, and memory. Memory in Cowork only works inside projects.
- **Folder** — A directory on your computer that you've granted Cowork permission to read and write.
- **Skill** — A markdown file encoding how to do something — a repeatable recipe Claude draws on automatically. Can be built-in (pdf, docx, pptx, xlsx) or custom.
- **Connector** — A single integration between Claude and one external service (Gmail, Slack, Drive, etc.), built on MCP.
- **Plugin** — A bundle of skills, connectors, slash commands, and sub-agents for a specific role or workflow.
- **Sub-agent** — A parallel worker Claude spins up to handle pieces of a complex task simultaneously.
- **MCP (Model Context Protocol)** — The open standard Anthropic introduced for connecting AI models to external tools and data sources. Every connector is effectively an MCP server.
- **Claude in Chrome** — A browser extension that lets Cowork interact with websites that don't have a dedicated connector.
- **Computer use** — Claude's fallback ability to click, type, and navigate your real desktop apps when no connector or Chrome extension fits.
- **Dispatch** — The feature for assigning Cowork tasks from your phone to your desktop, using the paired mobile and desktop apps.
- **Scheduled task** — A Cowork prompt saved to run automatically on a cadence (hourly, daily, weekly, weekdays, or on-demand).
- **Global instructions** — Standing instructions that apply to every Cowork session. Set under Settings > Cowork.
- **Folder instructions** — Project-specific instructions attached to a particular folder.
- **Memory** — Cowork's ability to remember context across sessions within a project (not across standalone sessions).
- **Customize** — The Cowork sidebar area that groups plugins, skills, and connectors in one place.
- **Research preview** — Anthropic's label for features still in early development. Cowork itself is a research preview, as are computer use and Dispatch.

---

## Official Documentation

Key Anthropic help center articles and resources for going deeper. Check these for current details if something in this document feels out of date.

- **Cowork product page** — https://claude.com/product/cowork
- **Get started with Cowork** — https://support.claude.com/en/articles/13345190-get-started-with-cowork
- **Organize your tasks with projects in Cowork** — https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-cowork
- **Use plugins in Cowork** — https://support.claude.com/en/articles/13837440-use-plugins-in-cowork
- **Schedule recurring tasks in Cowork** — https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-cowork
- **Let Claude use your computer in Cowork** — https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork
- **Assign tasks to Claude from anywhere in Cowork (Dispatch)** — https://support.claude.com/en/articles/13947068-assign-tasks-to-claude-from-anywhere-in-cowork
- **Use connectors to extend Claude's capabilities** — https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities
- **Use Google Workspace connectors** — https://support.claude.com/en/articles/10166901-use-google-workspace-connectors
- **Install Claude Desktop** — https://support.claude.com/en/articles/10065433-install-claude-desktop
- **Download Claude** — https://claude.com/download
- **Open-source plugins on GitHub** — https://github.com/anthropics/knowledge-work-plugins
- **Financial services plugins on GitHub** — https://github.com/anthropics/financial-services-plugins

---

## The Main Idea

Cowork is like giving Claude a real desk instead of just a chat window. You point it at a folder, and it works directly with your files. Add connectors when you want it to reach into Slack, Drive, or Gmail. Add skills to encode how you want work done. Bundle them into plugins when a workflow becomes part of your regular job. Schedule the reliable ones to run on their own. Pick up your phone to fire off tasks when you're away from your desk. The setup turns Claude from a conversation partner into something much closer to a digital coworker.

> 👉 **Tip:** Folder first, tools later. Start with a folder, then add connectors, skills, Chrome, and computer use only when your work needs them.
