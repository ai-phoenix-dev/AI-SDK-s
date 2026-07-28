---
name: starterpack-notes
description: Processes raw study notes, Skilljar course material, or YouTube transcripts into the Starterpack reference docs. Use this whenever I paste notes or a transcript about Claude, Anthropic, the API, tool use, Cowork, or Claude Code skills and want it added to a Starterpack — even if I don't name a specific file. Handles fact-checking, routing to the correct doc, de-duplication, in-style integration, and TOC updates. Trigger this on phrases like "add these notes", "here are some course notes", "fold this into the Starterpack", or any time I drop course/transcript content and expect it filed.
---

# Processing notes into the Starterpacks

Follow these steps whenever I hand you raw notes, course material, or a transcript to add.
The general rules and house style live in `CLAUDE.md` — this skill is the procedure for the
ingestion task itself. Read both together.

## 1. Identify the topic and target file

Map the notes to the Starterpack whose scope they fit:

| Topic signals | File |
|---|---|
| Cowork, plugins, connectors, scheduling, file tasks, research/analysis, permissions, usage | `Claude Cowork Starterpack.md` |
| API, model comparison, Python SDK, parameters, temperature, stop sequences, XML tags, prompt eval | `Claude API Starterpack.md` |
| Tool use, function calling, agentic loop, tool schemas, strict mode, client/server tools, pricing | `Claude Tool Use Starterpack.md` |
| `SKILL.md`, skill matching, priority hierarchy, progressive disclosure, sub-agents, sharing | `Claude Code Skills Starterpack.md` |

If the notes span two files, split them and file each part where it belongs. If they fit no
existing file, **stop and propose a new Starterpack** — name it, state its scope, and explain
why it doesn't belong in an existing doc. Don't create the file until I agree.

## 2. Fact-check before writing

Course notes are a starting point, not ground truth.

- Verify specifics — model IDs, parameter names, limits, pricing, feature behaviour — against
  current Anthropic documentation. Search the web when anything is version-sensitive or
  could have changed.
- **Flag discrepancies explicitly** before integrating. Tell me what the notes say, what the
  current docs say, and which you're going with. Don't quietly "fix" it without surfacing it.
- Where notes are vague, fill the gap with concrete detail from the docs so the section is
  actually useful.

## 3. Check for duplication

Before writing anything, search the target file for the topic.

- Already covered well → say so, don't add a parallel section.
- Partially covered → **expand the existing section** with the new detail; don't spawn a duplicate.
- Not covered → add a new section in the right place.

## 4. Integrate in the house style

Match the existing docs exactly (full detail in `CLAUDE.md`):

- Prose for explanation, tables for comparisons, `---` between major sections.
- 💡 tips, ⚠️ warnings, `>` blockquotes for asides.
- Python examples with current SDK syntax and model IDs `claude-opus-4-6`,
  `claude-sonnet-4-6`, `claude-haiku-4-5-20251001`.
- Strip course boilerplate (feedback links, copyright, "What's next").
- Use Cape Town / South Africa context in examples where location is relevant.

## 5. Update the table of contents

Every file has a TOC with anchor links at the top. Whenever you add, rename, or remove a
section, update the TOC to match — including correct anchor slugs (lowercase, spaces to
hyphens, punctuation dropped).

## 6. Propose a commit message

End with a concise, descriptive commit message in the project's style:

- `Add scheduled tasks section to Cowork Starterpack`
- `Expand temperature section with range breakdown in API Starterpack`

---

> **Reminder:** if I'm only *asking a question* about a Claude feature rather than asking you
> to file notes, answer conversationally and leave the files alone.