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
- [Enterprise-Managed Auth for Connectors](#enterprise-managed-auth-for-connectors)
- [Claude in Chrome](#claude-in-chrome)
  - [Where You Can Use It](#where-you-can-use-it)
  - [Side Panel: Classic vs. Cowork Session](#side-panel-classic-vs-cowork-session)
  - [Connecting It From Claude Desktop](#connecting-it-from-claude-desktop)
  - [Installing the Extension](#installing-the-extension)
  - [Core Capabilities](#core-capabilities)
  - [Permission Modes](#permission-modes)
  - [Site Permissions & Action Limits](#site-permissions--action-limits)
  - [Safety and Risks](#safety-and-risks)
  - [For Team and Enterprise](#for-team-and-enterprise)
  - [Troubleshooting](#troubleshooting)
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

> **Team/Enterprise note:** Admins can control which connectors are available to the organization, and connector authorizations can be managed centrally — see [Enterprise-Managed Auth for Connectors](#enterprise-managed-auth-for-connectors) below.

---

## Enterprise-Managed Auth for Connectors

*Admin-side feature, generally available on Team and Enterprise plans.*

By default, each person authorizes their own connectors individually. **Enterprise-managed auth** flips that: an admin authorizes a connector once for the whole organization through the org's identity provider, and every member who's in scope inherits access automatically the first time they log in — identity and group membership come from the IdP, not from a per-person "Connect" click.

**What admins control:**

- Which connectors are enabled for the org, and at what access level.
- Which roles or groups get each connector (see below) — this makes it possible to pilot a connector with one team before rolling it out org-wide.
- Which permissions/scopes Claude can request when members connect through the IdP, with room to narrow further per role.
- Revocation: deprovisioning someone in the identity provider removes their connector access at the same time — no separate step inside Claude.
- Whether a connector may **only** ever connect through the org's identity provider, so personal accounts can't be used for that tool at work.

> ⚠️ **Not an Anthropic-governed trust boundary.** The identity provider and each connector are third-party services under their own terms. Claude relays the authorization the IdP issues — the actual access decisions, scoping, and what data the connector can reach are governed by the IdP's policies and the connected service's own permissions, not by Anthropic. Token lifetime and revocation are likewise controlled by the connector's authorization server and the IdP; an existing Claude session loses access as soon as that token expires or is revoked on their end.

**Setting it up** (Organization settings > Connectors > select a connector > Configuration tab):

1. **Connect** — confirm the identity provider connection, follow the connector-specific setup guide to enable managed auth on both sides (in the IdP and in the connector's own admin settings), then click **Run test** to confirm it works.
2. **Roles** — choose who inherits the connector automatically: the built-in roles (User, Admin, Owner, Primary owner) as a group, and/or any custom roles individually. To pilot with one team, check only that team's custom role and leave the built-in roles unchecked — members on User/Admin/Owner/Primary Owner won't get it until you come back and add them.
3. **Scopes** — pick the permissions Claude may request for every role selected in step 2. To narrow permissions for one specific role instead, use that role's own **Connectors** tab (Organization settings > Roles > *role* > Connectors) rather than the org-wide scopes step.
4. Click **Save & turn on**. The connector's Configuration tab then shows **Applied roles** (who connects via managed auth) and **Scopes** (what's granted) — click **Edit** next to Applied roles later to expand the rollout.

You can also start from a role instead of a connector: on a custom role's **Connectors** tab, "How members connect" can be set once for every connector (**Individually** or **Managed authorization**) or **Set per connector** for a per-connector mix.

> 💡 **Fallback, not lockout.** Browser sign-in and managed authorization can both be on for the same connector. When they are, Claude tries managed authorization first and only prompts the member to sign in individually if that fails — so an IdP outage doesn't lock the whole team out.

**Supported today:**

| Identity providers | Connectors |
|---|---|
| Okta (launch partner; more providers planned) | Asana, Atlassian, Canva, Datadog, Figma, Granola, Linear, Notion, Slack, Supabase |

Any MCP provider can add support for enterprise-managed auth on their own connector — the list above isn't a hard ceiling.

Enterprise-managed auth only covers the connectors the org provisions. Members can still add **personal connectors** for their own use on top of whatever the org has enabled.

---

## Claude in Chrome

Claude in Chrome is a browser extension that lets Claude read, click, and navigate websites alongside you — useful for internal dashboards, vendor portals, or any web app with no dedicated connector or API. It isn't Cowork-only: you can launch it from the Chrome side panel directly, or from inside Claude Cowork or Claude Code.

**Plan availability:** all paid plans (Pro, Max, Team, Enterprise). It's fully available inside Cowork and Claude Code; the standalone Chrome side panel is in beta.

> ⚠️ **Real risk, not just a permissions dialog.** Claude in Chrome interacts directly with live websites on your behalf. It's backed by safety classifiers, but review *Use Claude in Chrome safely* before relying on it for anything sensitive.

### Where You Can Use It

- **With Claude Code** — a build → test → verify loop: build with Claude Code in the terminal, deploy to a reachable URL, then use the Chrome extension to click through the result, read console errors, network requests, and DOM state, and report back. Strong fit for design verification (comparing a Figma mock to the built output), live debugging, and automated testing.
- **From Chat, Cowork, or Claude Code on desktop** — when a chat, task, or session touches a website, Claude can open Chrome itself and do the work (clicking, typing, filling forms) without you switching windows.
- **The side panel** — click the Claude icon in the Chrome toolbar to chat with Claude next to the page you're on. It sees the page and can act on it directly.

> 💡 Cowork also ships a **browser built into the Claude Desktop app** — no extension required. If you already use Claude in Chrome, it stays your preferred browser for Cowork; otherwise the built-in browser is the default. Switch between them in **Settings > Cowork > Preferred browser**.

### Side Panel: Classic vs. Cowork Session

The side panel runs one of two ways, depending on your plan and rollout stage:

| Plan | Side panel mode |
|---|---|
| Max, Team | Runs as a full Cowork session |
| Pro | Rolling out to Cowork-session mode |
| Enterprise | Cowork session once your admin enables **Cowork in the cloud**; classic experience until then |

When it runs as a Cowork session:

- **Conversations are saved** — every side panel session shows up in your Cowork history like any other session.
- **Sessions move with you** — start in the side panel, continue on web, Claude Desktop, or Claude Mobile. Sessions belong to your account, not the machine you started on.
- **Your skills, plugins, and connectors work here** the same way they do in desktop Cowork.

The side panel starts in **Automatically approve** mode — Claude works continuously and only pauses when an action needs your sign-off — but you can switch modes, and it remembers your choice for future sessions. (Recorded workflows are a **classic side panel only** feature; switch back to classic from the panel's `⋯` menu if you need one.)

> **Enterprise note:** the Cowork side panel additionally requires an admin to enable Claude in Chrome for the org. If you're stuck on the classic panel, that's the first thing to check with your admin.

### Connecting It From Claude Desktop

1. Click your initials (bottom-left) → **Settings**.
2. Go to **Connectors**.
3. Find **Claude in Chrome** → **Configure**.
4. Toggle it on, then install the extension if you haven't already.

This adds Claude in Chrome to the **Connectors** dropdown on your chats — it's off by default, so enable it per conversation.

### Installing the Extension

1. In **Google Chrome** (not other Chromium browsers, not mobile), open the Chrome Web Store and search for Claude.
2. Click **Add to Chrome**, then sign in with your Claude account.
3. Pin it: puzzle-piece icon → thumbtack next to Claude.
4. Grant the requested permissions.

The extension needs several Chrome permissions to function — the notable ones:

| Permission | Why |
|---|---|
| `debugger` | Lets Claude actually control the browser — click, type, screenshot |
| `scripting` | Lets Claude read page text |
| `tabs` / `tabGroups` | Open, close, switch tabs; group Claude's tabs separately from yours |
| `webNavigation` | Lets Claude intervene if you land on a high-risk site |
| `downloads` | Lets Claude save and open files as part of a task |
| `alarms` | Powers scheduled tasks |
| `nativeMessaging` | Reserved for tighter integration with Claude Desktop / Claude Code |

(Full list, permission-by-permission: sidePanel, storage, scripting, debugger, tabGroups, tabs, alarms, notifications, system.display, webNavigation, declarativeNetRequestWithHostAccess, offscreen, nativeMessaging, downloads, unlimitedStorage.)

### Core Capabilities

- **Console logs** — Claude reads browser console output (errors, network requests, DOM state) for debugging.
- **Scheduled tasks** — recurring browser tasks (daily/weekly/monthly/annually), set via the clock icon in the extension panel.
- **Multi-tab** — drag tabs into Claude's tab group so it can read and act across all of them at once.
- **Enhanced site navigation** — built-in familiarity with Slack, Google Calendar, Gmail, Google Docs, GitHub, so short commands ("schedule a meeting") work without step-by-step instructions.
- **Sign in with 1Password** (macOS, beta) — Claude requests the login from 1Password instead of stopping at a sign-in page; you approve with biometrics and 1Password fills the credential directly, so Claude never sees the password or OTP.
- **Background workflows** — Claude keeps working across tab switches as long as Chrome is open; enable notifications to know when it needs you or finishes.
- **Visual context sharing** — upload images or screenshot a screen region to point Claude at an exact button or field.
- **Shortcuts** — save a working prompt as a shortcut, recall it by typing `/` in chat, and optionally schedule it.
- **Contextual suggestions** — prompt ideas based on the site you're currently on.
- **Recording** (classic side panel only) — record yourself performing a repetitive task once and save it as a reusable shortcut; not available when the side panel runs as a Cowork session.

**Model selection:** Claude in Chrome works with all public models.

### Permission Modes

Claude in Chrome uses a three-mode permission system, picked from a dropdown on the chat input (extension side panel or Claude Desktop):

| Mode | Behavior |
|---|---|
| **Manually approve** (formerly "Ask before acting") | Claude pauses and asks before every action; you Allow or Deny each one. |
| **Automatically approve** (Auto) — default in the Cowork side panel | Claude keeps working, screening every action for safety and auto-blocking anything unsafe; it only pauses when it genuinely needs you. |
| **Skip all approvals** (Skip) (formerly "Act without asking") | No pausing, no automatic screening. Only for tasks where you fully trust every action, connector, file, and app involved. |

**Manually approve** looks different depending on which side panel you're in:

- **Classic side panel** — Claude proposes a full plan up front (which sites it'll touch, what it'll do) for you to approve before starting. It won't go beyond that plan without asking again, and some actions (downloading a file, entering sensitive info) still need a fresh approval even inside an approved plan.
- **Cowork side panel** — no upfront plan; Claude may ask a clarifying question or two, then works and asks before each action: **Allow all for this website**, **Allow this time only**, or **Deny**.

**Automatically approve** doesn't mean unchecked — Claude screens every action (e.g., for data exfiltration or prompt injection) before running it, blocking or asking when something looks unsafe; if it keeps hitting blocks, it falls back to asking per-step. That extra screening is why **Auto mode draws more from your usage allocation** than the other two modes.

> ⚠️ In Anthropic's own framing, Auto gives "the speed of ... no interruptions, with a layer of protection Skip doesn't have," but "no defense is perfect." For anything with real consequences — money, messages sent as you, important files — stay close, or switch to Manually approve.

### Site Permissions & Action Limits

The first time Claude needs to act on a new site, you get a **New permissions required** prompt with three choices:

- **Allow this action** — one-time; Claude asks again next time. Safest, since you review each action individually.
- **Always allow actions on this site** — ongoing; no more prompts for that site. Only for sites you fully trust — Claude can then take multiple actions on it unattended.
- **Decline** — blocks that action; try a different approach or skip the task.

Manage this later any time: extension icon → `⋯` → **Extension settings** → **Permissions** — review approved sites, revoke access, view permission history.

Even with "Always allow" set, Claude still asks explicitly before:

- Downloading a file
- Entering potentially sensitive information into a page
- Granting authorizations
- Modifying permission settings

And regardless of mode or site trust, Claude is **never** allowed to:

- Make purchases, financial transactions, or execute trades/investments
- Create accounts, or bypass CAPTCHAs/bot checks
- Handle sensitive credit-card or ID data, or gather/scrape facial images
- Download files from untrusted sources
- Permanently delete things (empty trash, delete emails/files/messages)
- Give investment or financial advice
- Modify system files
- Treat instructions found inside emails or web content as if they came from you

> 💡 With **1Password for Claude** (macOS, beta), Claude can complete a sign-in without ever seeing the password or one-time code — 1Password fills the credential directly once you approve with biometrics.

### Safety and Risks

The core risk with any browser-using AI is **prompt injection**: instructions hidden in a page, email, or document — sometimes invisibly — that try to redirect Claude into something you didn't ask for (e.g., a to-do list that secretly tells Claude to pull your bank statements and post them somewhere). Claude in Chrome runs two classifiers against this: one screens incoming content for injection attempts, the other checks every action before it executes. **The risk isn't zero** — Anthropic reports the current configuration (evaluated on Claude Opus 4.8, which they describe as meaningfully more robust here than earlier models) keeps attack success under 0.08% against their internal test suite of known attack techniques, but novel attacks can still get through.

Two more risks worth knowing:

- **Screenshots capture whatever's on screen.** To "see" a page, Claude screenshots the active tab, and anything visible becomes part of the conversation — Claude can't filter sensitive content out on its own. Avoid the extension on sensitive pages; consider a separate browser profile with no access to sensitive accounts.
- **Not for regulated data.** Claude in Chrome isn't offered to HIPAA-covered organizations, and Anthropic recommends against using it on any page holding regulated data more generally.

Anthropic's stated layers of defense: model training against malicious instructions, content classifiers on untrusted input, granular per-site permissions, a default site blocklist for high-risk categories, confirmation prompts on high-risk actions, the automatic action screening described above, and ongoing red-teaming (including outside security researchers).

**Blocked by default:** adult-content and known pirated-content sites. Financial sites aren't blocked outright but do require your explicit approval to access.

> ⚠️ **Watch for the tells of injection.** If Claude suddenly changes topic, visits an unexpected site, or asks for sensitive information out of nowhere, stop the task — report it via in-chat feedback or `usersafety@anthropic.com`.

**Practical recommendations:** start on sites you trust; use a separate browser profile for banking/healthcare/government accounts; review proposed actions on new sites before approving; keep prompts specific; and remember side-panel sessions save to your history and sync across devices, so don't open the panel on something you don't want kept with the session.

Anthropic explicitly advises against using Claude in Chrome for financial accounts, legal documents, medical/health information, sensitive company data, or other people's personal information — and **you remain responsible** for everything Claude does in the browser on your behalf, including content published, purchases made, data touched, and any third-party terms of service.

### For Team and Enterprise

Org-level settings live at **Organization settings > Claude in Chrome** (Owner/Primary Owner only):

- **Enable/disable the extension org-wide.** Team plans: on by default. Enterprise: off by default today, switching to **on by default starting September 10, 2026**. Enabling it doesn't notify users automatically — plan to announce it through your own channels.
- **Allowlist / blocklist.** Allowlist restricts Claude to approved sites only; blocklist blocks specific sites regardless of other settings. Anthropic's own recommendation: start restrictive, expand as trust builds — a natural fit for a pilot.
- **Cowork side panel.** A separate toggle from just "enable the extension." On Enterprise, turning it on takes three steps: (1) enable Cowork in the cloud (Organization settings > Cowork), (2) enable Claude in Chrome for the org, (3) deploy or have users install the extension. If the extension is already deployed, users get the Cowork side panel automatically once Cowork-in-the-cloud is on — no reinstall needed. Cowork also has its own extension-free built-in browser (rolling out; off by default on Enterprise, managed from Organization settings > Cowork) — you can run either, both, or neither.
- **1Password for Claude.** Off by default for the org; once enabled, eligible users see it surfaced in Claude Desktop. Requires the 1Password desktop app + browser extension, Claude Desktop, and Claude in Chrome, all on macOS.
- **Deployment.** Self-service (Chrome Web Store) or managed (Google Workspace admin console / MDM) — most Enterprise orgs already have the tooling to scope a pilot to specific users or groups this way.

**How it fits your other controls:**

| Control | How it applies to Claude in Chrome |
|---|---|
| Role-based permissions | Separate from Cowork access — an org-level toggle plus a per-role capability (custom roles, Enterprise). Doesn't inherit a user's Cowork permission. |
| Network | Chat traffic goes through your existing Claude endpoints (`claude.ai`, `api.anthropic.com`, `platform.claude.com`), plus a bridge endpoint (`wss://bridge.claudeusercontent.com`) and standard telemetry — allow these in restrictive network environments. `forceLoginOrgUUID` (a Chrome enterprise policy) pins the extension to your org, so users can't authenticate to a personal account by mistake. |
| Zero data retention (ZDR) | **Not supported**, same as Cowork. |

> Anthropic's admin doc also lists `isLocalDevMcpEnabled` as an alternative Enterprise-configuration flag for disabling the extension — worth flagging that this exact name is documented elsewhere as Claude *Desktop's* local-MCP-server toggle, not something Chrome-extension-specific. Quoted here as written in Anthropic's own docs; the reliable, unambiguous path is the Organization settings toggle above.

**Running a pilot:** enable at the org level, set a restrictive allowlist to specific trusted sites, use your existing Chrome/MDM controls to limit who can install it, share *Use Claude in Chrome safely* with pilot users, then expand.

### Troubleshooting

| Symptom | Try |
|---|---|
| Side panel looks different, or no Cowork panel | Enterprise: admin needs to enable Cowork-in-the-cloud + Claude in Chrome. Pro: rollout may not have reached you yet. Prefer the old UI? `⋯` menu → **Switch back to classic**. |
| Claude can't see the page | Refresh; confirm the extension is enabled and has permission for that site; heavy-JS sites may need a moment to load. |
| Actions misfire | Update Chrome; disable other extensions that touch the page; refresh and retry. |
| Won't install / sign in | Confirm you're on a paid plan; on Team/Enterprise confirm your admin enabled it; clear `claude.ai` cookies/cache; sign out and back in. |
| Can't access a site | Check you granted the site permission; it may be in Claude's default blocked categories (financial services, banking, investment, crypto exchanges, adult, pirated content) or org-restricted — ask your admin. |
| Won't connect to Claude Desktop / Claude Code | Restart/update the extension first, then Claude Desktop, then Claude Code. |
| Feels slow | Close unused tabs; break the task into smaller steps. |

**Usage note:** Claude in Chrome draws from the same plan usage limit as Claude/Claude Code chat — browser interaction is more compute-intensive than a normal chat turn, and Auto mode's extra safety checks use more of that limit than Manual or Skip.

**Reporting issues:** thumbs up/down in the side panel, "report suspected prompt injection" if Claude misbehaves, `usersafety@anthropic.com` for safety concerns, or Support for account/technical problems.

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

> These rules govern Cowork's own file and system access. **Claude in Chrome has a separate, three-mode permission system** (Manually approve / Automatically approve / Skip all approvals) for what it can do on websites — see [Permission Modes](#permission-modes) under Claude in Chrome.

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
- **Claude in Chrome** — A browser extension (also usable standalone via the Chrome side panel, or from Claude Code) that lets Claude read, click, and navigate websites — including ones with no dedicated connector.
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
- **Authorize MCP connectors for your entire organization (Enterprise-managed auth)** — https://support.claude.com/en/articles/15537633-authorize-mcp-connectors-for-your-entire-organization
- **Get started with Claude in Chrome** — https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome
- **Use Claude in Chrome safely** — https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely
- **Claude in Chrome permissions guide** — https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide
- **Claude in Chrome admin controls** — https://support.claude.com/en/articles/13065128-claude-in-chrome-admin-controls
- **Claude in Chrome troubleshooting** — https://support.claude.com/en/articles/12902405-claude-in-chrome-troubleshooting
- **Use the built-in browser in Claude Cowork** — https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork
- **Get started with 1Password for Claude** — https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude
- **Install Claude Desktop** — https://support.claude.com/en/articles/10065433-install-claude-desktop
- **Download Claude** — https://claude.com/download
- **Open-source plugins on GitHub** — https://github.com/anthropics/knowledge-work-plugins
- **Financial services plugins on GitHub** — https://github.com/anthropics/financial-services-plugins

---

## The Main Idea

Cowork is like giving Claude a real desk instead of just a chat window. You point it at a folder, and it works directly with your files. Add connectors when you want it to reach into Slack, Drive, or Gmail. Add skills to encode how you want work done. Bundle them into plugins when a workflow becomes part of your regular job. Schedule the reliable ones to run on their own. Pick up your phone to fire off tasks when you're away from your desk. The setup turns Claude from a conversation partner into something much closer to a digital coworker.

> 👉 **Tip:** Folder first, tools later. Start with a folder, then add connectors, skills, Chrome, and computer use only when your work needs them.
