# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

This is **AI Phoenix's "AI-SDK-s"** — an internal reference/knowledge collection, **not a buildable application**. There is no build system, no test suite, no package manifest, and no dependency lockfile at any level. The content is almost entirely Markdown study guides ("Starterpacks") plus a small number of copy-paste SDK code templates and Claude Code subagent definitions.

Treat work here as **documentation authoring and curation**, not software engineering. The main activities are: writing/editing Markdown guides, keeping the runnable templates current with the latest SDK and model IDs, and authoring subagent definitions.

## Repository structure

Top level is **one folder per AI provider / platform**:

```
Anthropic/        Most developed folder — Starterpacks, runnable SDK templates, Agents/
Openai/  Google/  GROK/  CrewAi/  Lanchain/  ElevenLabs/   Provider folders
Github-copilot/   Copilot-starterpack.md (substantial)
Moltbook/         Skills.md — vendored SKILL.md for the Moltbook agent social network API
```

Most provider folders currently contain **only a placeholder `Overview.md` (empty, 1 blank line)** — these are stubs awaiting content. Do not assume a folder has material; check first. As of writing, the folders with real content are `Anthropic/`, `Github-copilot/`, and `Moltbook/`.

### Inside `Anthropic/` (the reference folder for the rest)

- **`*Starterpack.md` / guide files** — the substance of the repo. Self-contained study guides on Claude Code, the Claude API, tool use, skills, agents, MCP, features, and Cowork. `Anthropic Cookbooks Guide.md` cross-references these guides to runnable notebooks in the upstream `anthropics/claude-cookbooks` repo.
- **`anthropic_sdk_template.py`** — a runnable Python reference of the most common Anthropic SDK calls (basic message, system prompt, streaming, async, vision, tool use, extended thinking, structured output, error handling, parallel calls). Examples are toggled by uncommenting one call in `__main__`.
- **`anthropic_dsk_template.mjs`** — the JavaScript/TypeScript equivalent (note the `dsk` typo in the filename is intentional/existing). Same example set plus Express endpoint snippets.
- **`Agents/`** — Claude Code **subagent definitions** (see below).
- **`MCP Examples/`** — runnable MCP course demo projects (one `uv` project per folder, each with its own `pyproject.toml` and `uv.lock`), referenced from `Claude MCP Starterpack.md`. These are the one exception to "no package manifests"; run with `uv sync` then `uv run client.py` inside the folder.

## Running the SDK templates

The two templates in `Anthropic/` are the only executable code. They require an API key in the environment and run a single uncommented example from their `main`/`__main__` block.

```powershell
# Python template
pip install anthropic
$env:ANTHROPIC_API_KEY = "sk-ant-..."
python Anthropic/anthropic_sdk_template.py

# JavaScript template (ESM, .mjs)
npm install @anthropic-ai/sdk
$env:ANTHROPIC_API_KEY = "sk-ant-..."
node Anthropic/anthropic_dsk_template.mjs
```

To run a different example, uncomment exactly one call in the template's main block (each is listed under "Uncomment ONE of these to test").

> The templates were last stamped March 2026 and hardcode `claude-sonnet-4-5-20250929` as the default `MODEL`, with `claude-opus-4-6` / `claude-haiku-4-5-20251001` in their header comments. When updating, prefer current model IDs (latest family is Claude 4.x — e.g. `claude-opus-4-8`, `claude-sonnet-4-6`) and bump the "Last Updated" stamp in the banner.

## Subagent definitions (`Anthropic/Agents/`)

These `.md` files are Claude Code subagent personas (`beast-mode`, `code-reviewer`, `Python-wizard`, `SDK-beast`). The canonical authoring format and field reference is documented in `Anthropic/Agents/Overview.md` — read it before creating or editing an agent. Each agent is YAML frontmatter (`name`, `description`, optional `tools`, `model`, `effort`, `maxTurns`, `disallowedTools`, `hooks`) followed by a body that becomes the agent's system prompt.

Note: these files are reference material in this repo. To actually use one in another project, it must live in that project's `.claude/agents/` (project scope) or `~/.claude/agents/` (user scope) — project scope wins on name collisions.

## Conventions when editing

- **Match the existing voice and structure.** Guides open with a logo (`<img src="./logo.png" .../>` or `../logo.png` from subfolders), often a metadata table (Organisation: AI Phoenix Ltd, Author, Date), then a Table of Contents with anchor links, then `---`-separated sections. Keep that shape.
- **British spelling** is used throughout the prose (organise, optimise, summarise, behaviour). Stay consistent.
- **Dates are absolute** (e.g. "29 March 2026"), and guides carry a "Last updated" line — update it when you make material changes.
- Internal cross-links between guides use relative paths with URL-encoded spaces (e.g. `./Claude%20Tool%20Use%20Starterpack.md`). Verify links resolve when renaming files.
- Filling a stub: replace an empty `Overview.md` with real content rather than adding a parallel file, so the per-provider folder stays single-entry until it genuinely needs more.

## Git

The working tree is a clone of `https://github.com/ai-phoenix-dev/AI-SDK-s.git` (branch `main`). Commit or push only when explicitly asked.
