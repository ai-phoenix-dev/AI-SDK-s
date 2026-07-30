# AI-SDK-s — AI Development Knowledge Base

A combined technical reference and glossary for AI-native software development, covering large language models, agentic systems, AI coding tools, security, CI/CD, and the modern software development lifecycle.

Built and maintained by **AI Phoenix Ltd**.

---

## About

This repository is an open-source knowledge collection — not a runnable application. Content is primarily Markdown reference guides ("Starterpacks") and structured glossaries, with a small number of copy-paste SDK code templates.

**Content falls into two categories:**

1. **Original work** — guides, tool references, cheat sheets, lab write-ups, and SDK templates authored by AI Phoenix Ltd.
2. **Derived work** — glossary entries and course-note summaries adapted from lab materials in the [IBM AI Developer Professional Certificate](https://www.coursera.org/professional-certificates/applied-artifical-intelligence-ibm-watson-ai) (Coursera), which are explicitly licensed under the Apache License 2.0. See [Attribution](#attribution) for details.

---

## Content Structure

```
Anthropic/          Claude API, Claude Code, tool use, agents, MCP — Starterpacks and SDK templates
Google/             Gemini API setup guide
Github-copilot/     Copilot starterpack (now also at Git-and-GitHub/)
Git-and-GitHub/     Git workflows, Copilot, key-term guides
Hubspot/            HubSpot CRM API, auth, MCP servers — starterpacks and SDK templates
Moltbook/           Moltbook agent social network API skills reference
Openai/ GROK/ CrewAi/ Lanchain/ ElevenLabs/   Provider stubs (expanding)

AI Agents,Skills and Models/
  Glossary.md                   Cross-provider AI development glossary (~150 terms)
  AI-Development-Cheat-Sheet.md Practical examples for AI development concepts
  AI-Coding-Tools.md            Landscape of 19+ AI coding tools with comparison table
  AI-Models.md                  AI model architectures reference
  AI Agents/Overview.md         Five agent types, frameworks (LangChain, CrewAI, Auto-GPT, N8N)
  Dev-Tools/                    Stubs for AI-powered IDEs, code-gen platforms, specialist tools
```

---

## Usage

All content is licensed under the Apache License 2.0 — see [LICENSE](./LICENSE). You are free to:

- Read, copy, and share any file in this repository.
- Adapt or build on the content for your own projects or documentation.
- Use it for educational, commercial, or personal purposes.

**Requirements when redistributing or adapting:**

- Include a copy of the [LICENSE](./LICENSE) file.
- Include the [NOTICE](./NOTICE) file (or its contents) in any distribution.
- Carry a prominent notice in any modified files stating that you changed them.
- Retain all existing copyright and attribution notices.

---

## Contributing

Contributions are welcome. To contribute:

1. Fork the repository.
2. Create a branch (`git checkout -b feature/my-contribution`).
3. Make your changes, following the conventions in [`CLAUDE.md`](./CLAUDE.md).
4. If you are adding content derived from a third-party source, add an attribution comment at the top of the affected file and update `NOTICE` accordingly.
5. Open a pull request with a clear description of what you've added or changed.

**Style conventions** (from `CLAUDE.md`):
- British English spelling throughout (organise, behaviour, optimise, etc.)
- Absolute dates (e.g. "3 June 2026"), not relative dates
- Guides open with a metadata table (Organisation, Author, Last updated)
- Internal cross-links use relative paths with URL-encoded spaces

---

## Attribution

### IBM AI Developer Professional Certificate

Portions of the glossary and agent-type reference content in this repository are derived from lab and reading materials in the **IBM AI Developer Professional Certificate** (available on Coursera), which are licensed under the **Apache License, Version 2.0**.

Affected files:
- [`AI Agents,Skills and Models/Glossary.md`](./AI%20Agents%2CSkills%20and%20Models/Glossary.md) — some entries adapted from the "Glossary: Agentic AI and Vibe Coding" lab reading.
- [`AI Agents,Skills and Models/AI Agents/Overview.md`](./AI%20Agents%2CSkills%20and%20Models/AI%20Agents/Overview.md) — agent-type definitions (Section 2) and framework descriptions (Section 5) adapted from IBM course lecture notes and readings.

All IBM-derived content has been reformatted, restructured, and in many places extended with original examples and cross-references. See [`NOTICE`](./NOTICE) for a full description of changes made.

### Original content

All other content is original work by AI Phoenix Ltd and is also made available under the Apache License 2.0.

---

## License

Copyright 2026 AI Phoenix Ltd (Warrick Dixon)

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

> http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

A full copy of the license text is in the [LICENSE](./LICENSE) file.
