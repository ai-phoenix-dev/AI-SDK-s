<img src="./logo.png" alt="AI Phoenix" width="120" />

# New Starter Setup — VS Code, Node, Bun & Claude Code

| | |
|---|---|
| **Organisation** | AI Phoenix Ltd |
| **Author** | Warrick Dixon |
| **Audience** | New joiners setting up a development machine from scratch |
| **Platform** | Windows 11 (macOS notes included) |
| **Last updated** | 27 July 2026 |

> Follow this top to bottom. Each step ends with a **verify** command — if it prints a version number, move on. Total time: about 20–30 minutes, most of it downloads.

---

## Table of Contents

1. [What you're installing and why](#1-what-youre-installing-and-why)
2. [Before you start](#2-before-you-start)
3. [Install Visual Studio Code](#3-install-visual-studio-code)
4. [Install Git](#4-install-git)
5. [Install Node.js and npm](#5-install-nodejs-and-npm)
6. [Install Bun](#6-install-bun)
7. [Install Claude Code](#7-install-claude-code)
8. [Connect Claude Code to VS Code](#8-connect-claude-code-to-vs-code)
9. [Full verification checklist](#9-full-verification-checklist)
10. [Your first ten minutes in Claude Code](#10-your-first-ten-minutes-in-claude-code)
11. [Troubleshooting](#11-troubleshooting)

---

## 1. What you're installing and why

| Tool | What it is | Why we need it |
|------|-----------|----------------|
| **Visual Studio Code** | The code editor | Where you'll write everything; it has a built-in terminal that Claude Code runs inside |
| **Git** | Version control | Required by Claude Code on Windows, and how we share code via GitHub |
| **Node.js + npm** | JavaScript runtime and package manager | Runs most of our SDK templates and every MCP server we use (`npx` comes with it) |
| **Bun** | Faster JavaScript runtime and package manager | Our preferred runtime for quick scripts and the `.mjs` SDK templates |
| **Claude Code** | Anthropic's CLI coding agent | The main tool — it works in the VS Code terminal |

You need **Node and Bun both**. They overlap, but plenty of tooling (MCP servers in particular) assumes `npx` exists, and Bun is what we reach for day to day.

---

## 2. Before you start

- **Admin rights** on the laptop — if you can't install software, stop here and speak to Warrick.
- **A Claude account on a paid plan** (Pro, Max, Team or Enterprise), or Console access with API credits. The **free Claude.ai plan does not include Claude Code**. Use your `@aiphoenix.com` address.
- **A GitHub account** with access to the `ai-phoenix-dev` organisation.

Everything below is typed into **PowerShell**. Open it with **Start → type "PowerShell" → Windows PowerShell**. Later on you'll use the terminal *inside* VS Code instead, which is the same thing in a nicer window.

> **macOS users:** every step has a macOS equivalent listed underneath. Use the built-in **Terminal** app.

---

## 3. Install Visual Studio Code

### Option A — winget (fastest)

```powershell
winget install --id Microsoft.VisualStudioCode -e
```

### Option B — download

<https://code.visualstudio.com/download> → **Windows User Installer (x64)**.

During the wizard, tick these boxes:

- ✅ **Add "Open with Code" action to Windows Explorer file context menu**
- ✅ **Add "Open with Code" action to Windows Explorer directory context menu**
- ✅ **Add to PATH** (this is what makes the `code` command work)

**macOS:** `brew install --cask visual-studio-code`, then in VS Code press `Cmd+Shift+P` → **Shell Command: Install 'code' command in PATH**.

**Verify** — close and reopen PowerShell first, then:

```powershell
code --version
```

You should see something like `1.130.0`.

### Learn the two things you'll use constantly

- **Open the terminal inside VS Code:** `` Ctrl+` `` (the backtick key, top-left under Esc). On macOS it's the same key with `Ctrl`.
- **Open a folder as a project:** **File → Open Folder…**, or from PowerShell `cd` into the folder and run `code .`

From this point on, **run everything in the VS Code terminal**.

---

## 4. Install Git

Claude Code on Windows requires Git for Windows. It also gives you the Bash shell that some scripts need.

```powershell
winget install --id Git.Git -e
```

Or download from <https://git-scm.com/downloads>. Accept the defaults in the installer.

**macOS:** `brew install git` (or Git arrives with the Xcode command line tools).

Then set your identity once — use your real name and your AI Phoenix email:

```powershell
git config --global user.name "Your Name"
git config --global user.email "you@aiphoenix.com"
```

**Verify:**

```powershell
git --version
```

> Deeper Git material lives in [`../Git-and-GitHub/Installing-and-Using-Git.md`](../Git-and-GitHub/Installing-and-Using-Git.md) and the [cheat sheet](../Git-and-GitHub/Git-GitHub-Cheat-Sheet.md). Read those in week one, not now.

---

## 5. Install Node.js and npm

npm comes bundled with Node — you never install it separately. Take the **LTS** release, not "Current".

```powershell
winget install --id OpenJS.NodeJS.LTS -e
```

Or download the LTS Windows installer from <https://nodejs.org/en/download>.

**macOS:** `brew install node`.

**Verify** — reopen the terminal so the PATH refreshes:

```powershell
node --version
npm --version
```

Known-good on a working machine: Node `v24.16.0`, npm `12.0.1`. Anything on the current LTS line is fine.

> **If you already had Node installed:** don't reinstall over the top. Check the version, and if it's older than v20 update it via the same installer.

---

## 6. Install Bun

**Windows** — in PowerShell:

```powershell
irm bun.sh/install.ps1 | iex
```

**macOS / Linux:**

```bash
curl -fsSL https://bun.sh/install | bash
```

**Alternative, if the above is blocked by network policy** — install it through npm, which you now have:

```powershell
npm install -g bun
```

**Verify** — reopen the terminal first, since the installer edits your PATH:

```powershell
bun --version
```

Known-good: `1.3.4`.

Bun needs Windows 10 version 1809 or newer. On Windows 11 you're fine.

---

## 7. Install Claude Code

### Method 1 — native installer (recommended)

No Node required, no PATH fiddling, and it auto-updates itself in the background.

**Windows (PowerShell):**

```powershell
irm https://claude.ai/install.ps1 | iex
```

**macOS / Linux:**

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

### Method 2 — npm (fallback)

Only if the native installer fails on a locked-down machine:

```powershell
npm install -g @anthropic-ai/claude-code
```

Never install it with `sudo` / as administrator.

**Verify:**

```powershell
claude --version
```

Known-good: `2.1.220 (Claude Code)`.

### Log in

`cd` into any project folder and start it:

```powershell
cd C:\Users\<you>\AI-Phoenix\SDKs
claude
```

The first run asks how you want to authenticate. Choose **Claude account with subscription** and sign in with your AI Phoenix account in the browser window that opens. You can change this later with `/login`.

Type `/exit` (or press `Ctrl+C` twice) to quit.

---

## 8. Connect Claude Code to VS Code

There's a VS Code extension that adds diff views, file-selection awareness and a shortcut. Two ways to get it:

- **Automatic:** just run `claude` in the VS Code integrated terminal — it detects VS Code and offers to install the extension. Say yes.
- **Manual:** open the Extensions sidebar (`Ctrl+Shift+X`), search **"Claude Code"**, install the one published by **Anthropic**.

Once installed:

- `Ctrl+Esc` opens Claude Code from anywhere in VS Code.
- Run `/ide` inside a Claude session to confirm it's connected to the editor.
- Files you have open and text you have selected become part of the context automatically.

**This is the setup we work in:** VS Code on the left with your files, the integrated terminal at the bottom running `claude`.

---

## 9. Full verification checklist

Paste this whole block into a fresh VS Code terminal. Five version numbers should come back.

```powershell
code --version; git --version; node --version; npm --version; bun --version; claude --version
```

| Command | Expected | If it fails |
|---------|----------|-------------|
| `code --version` | `1.130.x` | VS Code wasn't added to PATH — see §11 |
| `git --version` | `2.4x.x` | Re-run the Git installer |
| `node --version` | `v20+` | Reopen the terminal, then reinstall |
| `npm --version` | `10+` | Comes with Node — reinstall Node |
| `bun --version` | `1.3.x` | Reopen the terminal, then try the npm method |
| `claude --version` | `2.1.x` | See §11 |

---

## 10. Your first ten minutes in Claude Code

Open a project folder in VS Code, press `` Ctrl+` ``, type `claude`, then:

| Command | What it does |
|---------|-------------|
| `/help` | Lists every slash command |
| `/init` | Reads the codebase and writes a `CLAUDE.md` project brief |
| `/status` | Shows your account, model and working directory |
| `/model` | Switches model |
| `/clear` | Clears the conversation when you change task — do this often |
| `Shift+Tab` | Cycles permission modes, including plan mode (plan first, then execute) |
| `Esc` | Interrupts Claude mid-task |
| `/exit` | Quits |

Two habits worth forming on day one:

1. **Ask before you edit.** Use plan mode (`Shift+Tab`) for anything non-trivial, read the plan, then let it run.
2. **`/clear` between tasks.** A stale conversation makes answers worse.

Then read [`Claude-code-complete-guide.md`](./Claude-code-complete-guide.md) — it covers every concept in plain English.

---

## 11. Troubleshooting

**"`bun` / `claude` / `code` is not recognised as the name of a cmdlet"**
The PATH was updated after your terminal opened. Close every terminal and VS Code window, reopen, and try again. If it still fails, sign out of Windows and back in.

**`irm ... | iex` fails with a script execution error**
Your execution policy is blocking it. Run this in the same window, then retry:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

This only affects that one window.

**Claude Code says you need a paid plan**
Your Claude account isn't on Pro/Max/Team, or you signed in with a personal address. Run `/login` and use your AI Phoenix account.

**Corporate proxy / SSL errors on install**
Try the npm route for both Bun and Claude Code (`npm install -g bun`, `npm install -g @anthropic-ai/claude-code`), which respects npm's proxy settings. If npm itself can't reach the registry, that's an IT ticket.

**`claude doctor`**
Run it any time the CLI misbehaves — it checks the installation, PATH and permissions, and tells you what's wrong.

---

## Quick reference — the whole thing in one block

For someone comfortable with PowerShell, this is the entire setup. Reopen the terminal between the winget block and the last two lines.

```powershell
winget install --id Microsoft.VisualStudioCode -e
winget install --id Git.Git -e
winget install --id OpenJS.NodeJS.LTS -e
# --- reopen the terminal here ---
irm bun.sh/install.ps1 | iex
irm https://claude.ai/install.ps1 | iex
# --- reopen the terminal here, then check ---
code --version; git --version; node --version; npm --version; bun --version; claude --version
```
