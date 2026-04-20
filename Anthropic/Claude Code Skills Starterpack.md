# Claude Code Skills Starterpack

*A practical reference for understanding, creating, and managing skills in Claude Code. Built from course notes and fact-checked against Anthropic's official documentation.*

---

## Table of Contents

- [What is a Skill?](#what-is-a-skill)
- [Why Skills Instead of CLAUDE.md?](#why-skills-instead-of-claudemd)
- [Where Skills Live](#where-skills-live)
- [The SKILL.md File](#the-skillmd-file)
- [Creating a Skill from Scratch](#creating-a-skill-from-scratch)
- [How Skill Matching Works](#how-skill-matching-works)
- [Skill Priority Hierarchy](#skill-priority-hierarchy)
- [Testing Your Skill](#testing-your-skill)
- [Updating and Removing Skills](#updating-and-removing-skills)
- [Supporting Files and Progressive Disclosure](#supporting-files-and-progressive-disclosure)
- [How Skills Compare to Other Claude Code Features](#how-skills-compare-to-other-claude-code-features)
- [Sharing Skills](#sharing-skills)
- [Skills and Sub-agents](#skills-and-sub-agents)
- [Troubleshooting Skills](#troubleshooting-skills)
- [Source Documentation](#source-documentation)

---

## What is a Skill?

A skill is a directory containing a **SKILL.md** file that teaches Claude Code how to do a specific task. It packages specialised knowledge — a workflow, a set of conventions, a step-by-step procedure — into a unit that Claude can discover automatically, load on demand, and follow every time.

When you install a skill, you are giving Claude a playbook for a particular class of work. Instead of re-explaining your PR format, your testing conventions, or your data analysis workflow every session, you write it once as a skill and Claude applies it whenever it is relevant.

Skills can be invoked in two ways:

- **Explicitly** — using a slash command (e.g. `/pr-description`) that maps to the skill's name.
- **Automatically** — Claude recognises that your request matches a skill's description and offers to load it.

---

## Why Skills Instead of CLAUDE.md?

CLAUDE.md is loaded into every session and stays in context the entire time. It is the right place for general rules that always apply: build commands, code style preferences, project structure. But the more you put in CLAUDE.md, the more context it consumes, and instruction adherence can drop as the file grows beyond roughly 200 lines.

Skills solve this by keeping specialised expertise **available but not loaded until needed**. Detailed CSV analysis procedures, PR description templates, deployment checklists — these only matter when you are actually doing that specific task. Skills keep them out of your base context until Claude recognises a relevant request, then loads them on demand.

Think of CLAUDE.md as your project's constitution (general rules that always apply) and skills as specialised procedures for particular jobs (loaded only when relevant).

---

## Where Skills Live

Claude Code looks for skills in two main directories:

- **Personal skills** — `~/.claude/skills/` — available in every Claude Code session, across all projects. This is where you put skills that reflect how *you* work, regardless of the project.
- **Project skills** — `.claude/skills/` (relative to the project root) — only loaded when you are working in that specific project. Shared with anyone who clones the repository, making them ideal for team standards and project-specific workflows.

On macOS and Linux, `~` expands to your home directory (e.g. `/Users/yourname` or `/home/yourname`). The skills directories may not exist by default — you create them yourself.

Enterprise and plugin skills also exist at higher and lower priority levels respectively (see [Skill Priority Hierarchy](#skill-priority-hierarchy)).

---

## The SKILL.md File

Every skill needs a **SKILL.md** file. It is the only required file in a skill directory. The file has two parts separated by YAML frontmatter dashes:

1. **Frontmatter** (between `---` markers) — metadata that tells Claude *about* the skill: its name, description, and optional configuration.
2. **Markdown content** (after the second `---`) — the actual instructions Claude follows when the skill is activated.

```markdown
---
name: explain-code
description: Explains code with visual diagrams and analogies. Use when explaining how code works, teaching about a codebase, or when the user asks "how does this work?"
---

When explaining code, always include:

1. **Start with an analogy**: Compare the code to something from everyday life
2. **Draw a diagram**: Use ASCII art to show the flow, structure, or relationships
3. **Walk through the code**: Explain step-by-step what happens
4. **Highlight a gotcha**: What's a common mistake or misconception?
```

The **name** field identifies your skill and becomes the `/slash-command`. The **description** is what Claude reads to decide whether to use the skill — it is the matching criteria. Everything after the second `---` is the instructions Claude follows once the skill is loaded.

### Frontmatter fields

The `name` and `description` fields are the most important. All others are optional.

| Field | Purpose | Constraints |
|---|---|---|
| `name` | Identifier and slash command name | Lowercase letters, numbers, and hyphens only. Max 64 characters. Should match your directory name. |
| `description` | When Claude should use this skill — the matching criteria | Max 1,024 characters. The most important field — Claude uses this for matching. |
| `model` | Specifies which Claude model to use for this skill | Optional. Use when a skill needs a specific model tier (e.g. Opus for complex reasoning). |
| `allowed-tools` | Restrict which tools Claude can use when the skill is active | Optional. E.g. `Read`, `Grep`. If omitted, Claude uses its normal permission model. |
| `disable-model-invocation` | If `true`, the skill can only be invoked via slash command, not automatically | Optional. Useful for skills you only want to trigger explicitly. |

### Writing effective descriptions

A good description answers two questions: **What does this skill do?** and **When should Claude use it?**

Compare these two descriptions:

- ❌ *"Helps with dogs"* — Claude would not know what to do with this. Too vague, no trigger phrases, no specifics.
- ✅ *"Creates personalised training plans for dogs based on breed, age, and behaviour issues. Use when the user asks about dog training, puppy behaviour, or obedience techniques."* — Clear action, clear trigger conditions.

If your skill is not triggering when you expect it to, **add more keywords that match how you actually phrase requests**. The description is the matching surface — if the words and intent you use are not reflected there, semantic matching will miss it.

---

## Creating a Skill from Scratch

Let's build a personal skill that teaches Claude how to write PR descriptions in a consistent format. Since it is a personal skill, it lives in your home directory and works across all your projects.

### Step 1 — Create the directory

The directory name should match your skill name:

```bash
mkdir -p ~/.claude/skills/pr-description
```

### Step 2 — Create SKILL.md

Create `~/.claude/skills/pr-description/SKILL.md` with the following content:

```markdown
---
name: pr-description
description: Writes pull request descriptions. Use when creating a PR, writing a PR, or when the user asks to summarize changes for a pull request.
---

When writing a PR description:

1. Run `git diff main...HEAD` to see all changes on this branch
2. Write a description following this format:

## What
One sentence explaining what this PR does.

## Why
Brief context on why this change is needed.

## Changes
- Bullet points of specific changes made
- Group related changes together
- Mention any files deleted or renamed
```

### Step 3 — Restart Claude Code

Claude Code loads skills at startup, so you must restart your session after creating or editing a skill. This is easy to forget and is the most common reason a new skill does not appear.

### Step 4 — Test it

Make some changes on a branch and say something like *"write a PR description for my changes."* Claude will indicate it is using the PR description skill, check your diff, and write a description following your template — same format every time.

---

## How Skill Matching Works

Understanding the matching process helps you write better skill descriptions.

**At startup**, Claude Code scans all four skill locations (enterprise, personal, project, plugins) but only loads the **name and description** from each SKILL.md — not the full content. This keeps the startup context lightweight even if you have many skills installed.

**When you send a request**, Claude compares your message against the descriptions of all available skills using semantic matching. For example, *"explain what this function does"* would match a skill described as *"explains code with visual diagrams and analogies"* because the intent overlaps. The matching is based on meaning, not keywords — Claude understands what you are trying to do and finds the skill whose description best fits.

**When a match is found**, Claude asks you to confirm loading the skill. This confirmation step keeps you aware of what context Claude is pulling in and prevents unexpected skill activations.

**After you confirm**, Claude reads the complete SKILL.md file (and any supporting files it references) and follows its instructions.

This means the **description field is the most important part of your skill definition** for automatic matching. A vague description leads to missed matches or false matches. A specific, intent-focused description leads to reliable activation.

### Tips for good descriptions

- State what the skill does *and* when to use it.
- Include the kinds of phrases a user would say: *"Use when creating a PR, writing a PR, or when the user asks to summarize changes."*
- Avoid overlapping descriptions across skills. If two skills have similar descriptions, Claude may select either one unpredictably.

---

## Skill Priority Hierarchy

If you clone a repository that has a skill with the same name as one of your personal skills, which one wins? There is a clear priority order:

| Priority | Level | Location |
|---|---|---|
| 1 (highest) | **Enterprise** | Managed settings, pushed by your organisation |
| 2 | **Personal** | `~/.claude/skills/` in your home directory |
| 3 | **Project** | `.claude/skills/` in the repository |
| 4 (lowest) | **Plugins** | Installed plugins |

This hierarchy lets organisations enforce standards through enterprise skills while still allowing individual customisation. If your company has an enterprise `code-review` skill and you create a personal `code-review` skill with the same name, the enterprise version takes precedence.

### Avoiding conflicts

Use descriptive, specific names to reduce the chance of collisions. Instead of just `review`, use something like `frontend-review` or `backend-review`. Instead of `deploy`, use `staging-deploy` or `production-deploy-checklist`.

---

## Testing Your Skill

After creating a skill and restarting Claude Code:

1. **Check it is discovered.** You can verify your skill is available by checking the skills list in Claude Code. If it does not appear, check the directory path and make sure SKILL.md exists directly inside the skill folder (not nested another level deeper).

2. **Test with a matching request.** Say something that should trigger your skill's description. For the PR description example, try *"write a PR description for my changes"* while on a branch with uncommitted or committed changes.

3. **Watch for the confirmation prompt.** Claude should indicate it wants to use your skill and ask for confirmation. This confirms the semantic matching is working.

4. **Check the output format.** Verify that Claude followed the instructions in your SKILL.md — the right structure, the right steps, the right format.

5. **Test edge cases.** Try phrasings that are close but not exact: *"summarise my changes for a PR"*, *"create a pull request description"*, *"what did I change on this branch?"* See whether the matching is too broad or too narrow, and adjust the description accordingly.

---

## Updating and Removing Skills

- **To update a skill** — edit its SKILL.md file. Change the description, refine the instructions, add new steps.
- **To remove a skill** — delete its entire directory.
- **Always restart Claude Code** after any changes for them to take effect. Claude loads skills at startup, so in-session edits are not picked up until the next session.

> **Note:** The official docs mention that some live change detection exists for skills edited during a session, but the reliable approach is to restart. If your edits do not seem to take effect, a restart is always the first thing to try.

---

## Supporting Files and Progressive Disclosure

Skills share Claude's context window with your conversation. When Claude loads a skill, its contents go into context — and a 20,000-line single file would consume a huge amount of that space, leaving less room for your actual work. This is where **progressive disclosure** comes in.

### The principle

Put your essential instructions in SKILL.md and detailed reference material in **separate files** that Claude reads only when needed. Think of SKILL.md as a table of contents in the context window rather than the whole book.

> **Rule of thumb:** Keep SKILL.md under **500 lines**. If you are exceeding that, consider splitting the content into supporting files.

### Recommended directory structure

The open standard suggests organising supporting files into three folders:

```
~/.claude/skills/system-design/
├── SKILL.md                        # Core instructions (< 500 lines)
├── scripts/                        # Executable code
│   └── validate-env.sh
├── references/                     # Additional documentation
│   ├── architecture.md
│   └── api-conventions.md
└── assets/                         # Images, templates, data files
    └── component-template.md
```

The SKILL.md is the only *required* file. Everything else is optional and loaded only when Claude follows an instruction that references it.

### Linking to supporting files

In your SKILL.md, reference supporting files with conditional instructions so Claude only loads them when relevant:

```markdown
---
name: system-design
description: Helps design system architecture. Use when discussing system design, component structure, or architectural decisions.
---

When helping with system design:

1. Ask what component or system the user is working on
2. If they ask about overall architecture, read `references/architecture.md` for the current system map
3. If they ask where to add a new component, use the template in `assets/component-template.md`
4. Follow the API patterns in `references/api-conventions.md` for any new endpoints
```

Notice that `references/architecture.md` only loads when someone asks about system design. If they are asking where to add a component, Claude reads the template instead — it does not load everything at once. This keeps context efficient.

### Scripts: execute, don't read

Scripts in your skill directory can **run without loading their contents into context**. The script executes and only the output consumes tokens. This is a significant context-saving technique.

```markdown
Before making changes, run `scripts/validate-env.sh` to check the environment is set up correctly.
```

Tell Claude to **run** the script, not **read** it. The difference matters:

- *"Run `scripts/validate-env.sh`"* → script executes, only its output (a few lines) enters context.
- *"Read `scripts/validate-env.sh`"* → the entire file content enters context, consuming tokens without executing anything.

Scripts are especially useful for:

- **Environment validation** — checking that dependencies, config files, and services are in place before the skill runs.
- **Data transformations** — operations that need to be consistent and are more reliable as tested code than as generated code.
- **Repeatable operations** — anything where the same exact steps should run every time, not be regenerated from scratch.

### Restricting tools with `allowed-tools`

Sometimes you want a skill that can only read files, not modify them — for security-sensitive workflows or read-only analysis tasks. The `allowed-tools` frontmatter field makes this possible:

```markdown
---
name: code-audit
description: Audits code for security vulnerabilities. Read-only analysis, never modifies files.
allowed-tools: Read Grep
---
```

When this skill is active, Claude can **only** use those listed tools without asking permission. No editing, no writing, no bash commands. If you omit `allowed-tools`, the skill does not restrict anything — Claude uses its normal permission model.

---

## How Skills Compare to Other Claude Code Features

Claude Code offers several customisation options — skills, CLAUDE.md, sub-agents, hooks, and MCP servers. They solve different problems, and knowing when to use each prevents you from building the wrong thing.

### Skills vs. CLAUDE.md

**CLAUDE.md** loads into every conversation, always. It is the right place for project-wide standards that should apply to everything Claude does in that project: "use TypeScript strict mode," "never modify the database schema," framework preferences, coding style.

**Skills** load on demand. Your PR review checklist does not need to be in context when you are writing new code — it activates when you ask for a review.

| Use CLAUDE.md when… | Use Skills when… |
|---|---|
| The instruction always applies | The expertise is only relevant sometimes |
| It is a project-wide constraint or preference | It is a task-specific procedure or workflow |
| It is short enough to keep in every context | It is detailed enough that it would clutter every conversation |

### Skills vs. Sub-agents

**Skills** add knowledge to your current conversation. When a skill activates, its instructions join the existing context and Claude uses them alongside everything else in the conversation.

**Sub-agents** run in a separate context. They receive a task, work on it independently, and return results. They are isolated from your main conversation.

| Use Skills when… | Use Sub-agents when… |
|---|---|
| You want to enhance Claude's knowledge for the current task | You want to delegate a task to a separate execution context |
| The expertise applies throughout the conversation | You need different tool access than the main conversation has |
| The work is part of the ongoing flow | You want isolation between delegated work and your main context |

### Skills vs. Hooks

**Skills** are request-driven — they activate based on what you are asking Claude to do.

**Hooks** are event-driven — they fire on specific events, like every time Claude saves a file or before certain tool calls. A hook might run a linter every time Claude saves a file, or validate input before a tool executes.

| Use Skills when… | Use Hooks when… |
|---|---|
| You have knowledge that informs how Claude handles requests | You need operations that run on every file save |
| You want guidelines that affect Claude's reasoning | You need validation before specific tool calls |
| Activation depends on the user's request | You want automated side effects of Claude's actions |

### Skills vs. MCP Servers

**Skills** provide knowledge and instructions — they tell Claude *how* to do something.

**MCP servers** provide external tools — they give Claude the *ability* to do something (query a database, search Slack, create a Jira ticket).

Skills and MCP servers often work together: a skill might contain instructions for *how* to use an MCP-connected tool effectively within a specific workflow.

### A typical setup

A well-configured Claude Code project might use all of these together, each handling its own speciality:

- **CLAUDE.md** — always-on project standards (code style, framework rules, constraints)
- **Skills** — task-specific expertise (PR reviews, deployment checklists, data analysis workflows)
- **Hooks** — automated operations (linting on save, validation before tool calls)
- **MCP servers** — external tool access (databases, APIs, third-party services)
- **Sub-agents** — delegated work that needs isolation from the main conversation

Don't force everything into skills when another option fits better. Use each tool for what it is designed for, and combine them for comprehensive customisation.

---

## Sharing Skills

Skills become more valuable when shared. A PR review skill that only you use is helpful. The same skill shared across your team standardises code review and provides a consistent experience across the organisation.

### Method 1 — Commit to the repository

The simplest sharing method. Place skills in `.claude/skills/` inside your project and commit them:

```
your-project/
└── .claude/
    └── skills/
        └── pr-review/
            └── SKILL.md
```

Anyone who clones the repository gets these skills automatically — no extra installation. When you push an update, everyone gets the changes on the next pull.

This works well for: team coding standards, project-specific workflows, and skills that reference your codebase structure.

### Method 2 — Distribute as a plugin

Plugins are designed to be shared across teams and projects. In your plugin project, create a `skills/` directory following the same structure — skill name folder with a SKILL.md inside. After you distribute the plugin to a marketplace, other users can download and install it into Claude Code for themselves.

Best for: skills that are not too project-specific and can be useful to the broader community or other teams in your organisation.

### Method 3 — Enterprise deployment

Administrators can deploy skills organisation-wide through managed settings. Enterprise skills take **highest priority** — they override personal, project, and plugin skills with the same name.

This is for: mandatory standards, security requirements, compliance workflows, and coding practices that **must** be consistent across the organisation. The keyword is *must* — if it is optional or a preference, personal or project skills are more appropriate.

### Choosing the right method

| Method | Best for | Who gets it |
|---|---|---|
| Project `.claude/skills/` | Team standards, project workflows | Anyone who clones the repo |
| Plugin | Cross-repository, community skills | Anyone who installs the plugin |
| Enterprise managed settings | Mandatory org-wide standards | Everyone in the organisation |

---

## Skills and Sub-agents

Here is something that surprises people: **sub-agents do not automatically see your skills.** When you delegate a task to a sub-agent, it starts with a fresh, clean context — your skills are not inherited.

### Which agents can use skills

- **Built-in agents** (explorer, plan, verify) — **cannot** access skills at all.
- **Custom sub-agents** you define — **can** use skills, but only when you explicitly list them in the agent definition.

### Adding skills to a custom sub-agent

To give a custom sub-agent access to specific skills, create an agent definition file in `.claude/agents/` and include a `skills` field listing which skills to load:

```markdown
# .claude/agents/frontend-reviewer.md

---
name: frontend-reviewer
description: Reviews frontend code for quality, accessibility, and performance.
skills:
  - code-review
  - accessibility-check
---

You are a frontend code reviewer. Review the provided code for:
1. Component structure and reusability
2. Accessibility compliance
3. Performance patterns
4. Consistent styling
```

When you delegate to this sub-agent, it has both skills loaded and applies them to every review.

### Important differences from main conversation skills

- **Skills load when the sub-agent starts**, not on demand like in the main conversation. Every skill you list is loaded immediately into the sub-agent's context.
- Because of this, **only list skills that are always relevant** to the sub-agent's purpose. Don't load ten skills into a sub-agent that only needs two — you will waste context and potentially confuse the agent.

### When to use skills with sub-agents

This pattern works well when:

- You want **isolated task delegation** with specific expertise (a frontend reviewer sub-agent that always applies your frontend standards).
- **Different sub-agents need different skills** — a frontend reviewer loads `code-review` and `accessibility-check`, a backend reviewer loads `code-review` and `api-conventions`.
- You want to **enforce standards in delegated work** without relying on prompts — the skill instructions are baked into the sub-agent's context every time it runs.

---

## Troubleshooting Skills

When skills don't work, the problem usually falls into one of a few categories: the skill doesn't trigger, doesn't load, has conflicts, or fails at runtime. Most fixes are straightforward.

### Quick checklist

| Problem | Likely cause | Fix |
|---|---|---|
| Not triggering | Description doesn't match your phrasing | Improve description, add trigger phrases |
| Not loading | Wrong path, filename, or YAML syntax | Check path structure, filename (`SKILL.md` exactly), frontmatter |
| Wrong skill used | Descriptions too similar across skills | Make descriptions more distinct and specific |
| Being shadowed | Higher-priority skill has the same name | Check priority hierarchy, rename your skill |
| Plugin skills missing | Cache issue or wrong plugin structure | Clear cache, restart Claude Code, reinstall |
| Runtime failure | Missing dependencies or permissions | Check packages are installed, scripts have execute permission |

### Skill doesn't trigger

Your skill exists, it passes validation, but Claude isn't using it when expected. The cause is almost always the **description**. Claude uses semantic matching, so your request needs to overlap with the description's meaning. If there is not enough overlap, no match.

**How to fix it:**

1. Check your description against how you actually phrase requests.
2. Add trigger phrases users would realistically say. For a performance skill, that might be: *"help me profile this"*, *"why is this slow?"*, *"make this faster."*
3. Test with variations. If any fail to trigger, add those keywords to your description.

### Skill doesn't load

If your skill doesn't appear when you ask Claude what skills are available, check these things in order:

1. **Correct location** — skills must be in `~/.claude/skills/skill-name/` (personal) or `.claude/skills/skill-name/` (project).
2. **Correct nesting** — the SKILL.md file must be inside a named directory, not at the skills root. The path is `skills/my-skill/SKILL.md`, not `skills/SKILL.md`.
3. **Exact filename** — the file must be named exactly `SKILL.md` (all caps `SKILL`, lowercase `.md`).
4. **Valid YAML frontmatter** — malformed frontmatter (missing dashes, bad indentation, unescaped characters) will cause silent loading failures.
5. **Restart Claude Code** — skills load at startup. If you created or edited a skill mid-session, restart.

You can also run `claude --debug` to see loading errors — look for messages mentioning your skill name. Sometimes this will surface the problem immediately.

### Wrong skill gets used

If Claude uses the wrong skill or seems confused between two skills, your descriptions are probably too similar. Make them distinct. Being as specific as possible does not just help Claude decide when to use your skill — it also prevents conflicts with other similar-sounding skills.

### Skill is being shadowed

If your personal skill is being ignored, a higher-priority skill might have the same name. Remember the priority hierarchy: Enterprise → Personal → Project → Plugins.

If you see that an enterprise `code-review` skill exists and you also have a personal `code-review` skill, the enterprise one wins every time. Your options:

1. **Rename your skill** to something more distinct (e.g. `frontend-pr-review`) — this is the practical fix.
2. **Talk to your admin** about the enterprise skill — but option 1 is usually faster.

### Plugin skills missing

You installed a plugin but cannot see its skills. Try:

1. Clear the cache.
2. Restart Claude Code.
3. Reinstall the plugin.

If skills still do not appear, the plugin's directory structure may be wrong. Use the AgentSkills validator tool to check.

### Runtime failures

The skill loads but fails during execution. Common causes:

- **Missing dependencies** — if your skill uses external packages, they must be installed in the environment. Add dependency information to your skill's instructions so Claude (or the user) knows what is required.
- **Script permissions** — scripts need execute permission (`chmod +x scripts/my-script.sh`).
- **Path separators** — use forward slashes (`/`) everywhere in file paths, even on Windows.

### The AgentSkills validator

The `agentskills` validator tool can check your skill structure for common issues. Installation varies by OS, but using `uv` is the quickest method. Once installed, navigate to your skill directory or run the command pointing at it:

```bash
agentskills verify ~/.claude/skills/my-skill/
```

If there is a structural problem (missing SKILL.md, malformed frontmatter, invalid field values), the validator will flag it.

---

## Source Documentation

- [Extend Claude with skills](https://code.claude.com/docs/en/skills) — the official Claude Code skills documentation
- [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) — skills in Claude.ai and Cowork
- [Claude Code docs home](https://code.claude.com/docs/en/overview) — entry point for all Claude Code documentation

---

*More sections to be added as notes come in.*
