# 🤖 HubSpot MCP & AI

> **🏢 AI Phoenix** — Internal Reference Documentation
> Prepared by the AI Phoenix team · 27 July 2026

*How to connect Claude — and Claude Code — to HubSpot, plus what HubSpot's own AI layer (Breeze) actually does. Companion to the [HubSpot Starterpack](./HubSpot-Starterpack.md).*

---

## 📑 Table of Contents

- [🧭 Two MCP Servers, Two Jobs](#-two-mcp-servers-two-jobs)
- [☁️ The Remote MCP Server — agent to CRM](#️-the-remote-mcp-server--agent-to-crm)
- [💻 The Developer MCP Server — building HubSpot apps](#-the-developer-mcp-server--building-hubspot-apps)
- [⚖️ MCP or the REST API?](#️-mcp-or-the-rest-api)
- [🌬️ Breeze — HubSpot's own AI](#️-breeze--hubspots-own-ai)
- [🛡️ Things to Get Right Before Pointing an Agent at a Live CRM](#️-things-to-get-right-before-pointing-an-agent-at-a-live-crm)
- [📚 Sources](#-sources)

---

## 🧭 Two MCP Servers, Two Jobs

HubSpot ships **two** MCP servers and they are easy to confuse. They solve completely different problems.

| | **Remote MCP server** | **Developer MCP server** |
|---|---|---|
| **Endpoint** | `https://mcp.hubspot.com` | Local process, launched by the HubSpot CLI |
| **Purpose** | Let an agent read and write **CRM data** | Let an agent **build HubSpot apps and CMS assets** |
| **GA** | 13 April 2026 | 19 February 2026 |
| **Auth** | OAuth 2.0 + PKCE | Handled by the CLI (`hs` auth) |
| **Use it when** | "Which deals stalled this month?" | "Scaffold a UI extension card" |

If you want Claude to answer questions about your pipeline, you want the **remote** one. If you want Claude Code to write HubSpot app code, you want the **local developer** one. There's nothing stopping you running both.

> **MCP recap:** the Model Context Protocol is an open standard for exposing tools and data to an AI agent over a defined interface. Background in [`../Anthropic/Claude MCP Starterpack.md`](../Anthropic/Claude%20MCP%20Starterpack.md).

---

## ☁️ The Remote MCP Server — agent to CRM

### What it exposes

| Tool | Does |
|------|------|
| `get_user_details` | Who the authenticated user is and what they can access |
| `search_crm_objects` | Filtered search across CRM records |
| `get_crm_objects` | Fetch by ID, up to 100 per request |
| `manage_crm_objects` | Create and update records |
| `search_properties` / `get_properties` | Property definitions — how an agent learns the schema |
| `search_owners` | Resolve record owners |
| *(campaign tools)* | Campaign analytics and contacts |

**Read/write:** contacts, companies, deals, tickets, line items, products, carts, orders, invoices, quotes, subscriptions, segments, and engagements (calls, emails, meetings, notes, tasks).

**Read-only:** users, teams, campaigns, landing pages, website pages, blog posts.

**Never exposed:** properties flagged as Sensitive Data, and Personal Health Information.

### Setting it up

1. In HubSpot: **Development → MCP Auth Apps → Create**.
2. Set a redirect URL — `http://localhost:6274/oauth/callback/debug` works for local testing.
3. Note the **client ID**, **client secret** and **redirect URL**.
4. Give those to your MCP client. It must support **PKCE** — this is mandatory, not optional.
5. Authorise: pick the HubSpot account, review the permissions, confirm.

Scopes are derived automatically from the tools the server offers at install time plus the permissions of the authorising user — you don't enumerate them yourself.

**The important consequence:** the agent inherits the permissions of *the person who authorised it*. Authorise as a Super Admin and the agent can touch everything that admin can. Authorise as a scoped service user and it can't. Choose deliberately.

### Adding it to Claude Code

```bash
claude mcp add --transport http hubspot https://mcp.hubspot.com
```

Then run `/mcp` inside Claude Code to trigger the OAuth flow and confirm the connection. `claude mcp list` shows what's registered.

Scope it to a project rather than installing it user-wide unless everyone genuinely needs CRM access from every repo.

---

## 💻 The Developer MCP Server — building HubSpot apps

This one runs locally and gives an agentic editor real knowledge of the HubSpot developer platform: project scaffolding, component config, CMS assets. It works with **Claude Code, VS Code, Cursor, OpenAI Codex, Gemini CLI** and other MCP-compatible tools.

```bash
npm install -g @hubspot/cli
hs init                # authenticate
hs mcp setup           # select your agentic tool and write its MCP config
```

Requires developer platform **v2025.2 or later** — on 2025.1 or older, upgrade the project first (and note 2025.1 loses support on **1 August 2026**).

What it's genuinely good for: generating correct `*-hsmeta.json` component config from a description, scaffolding App Cards and serverless functions with the current 2026.03 layout, and answering "how is this configured now" without you reading three doc pages. Which matters, because the config format changed in 2026.03 and a model working from memory will confidently produce the old shape.

---

## ⚖️ MCP or the REST API?

They aren't competitors. Different tools for different jobs.

| | **MCP** | **REST API / SDK** |
|---|---|---|
| Best for | Exploratory questions, ad-hoc analysis, agent workflows | Production integrations, scheduled syncs, anything deterministic |
| Access pattern | Natural language, model decides the calls | You decide the calls |
| Predictability | Varies by phrasing | Exact |
| Auditability | Harder — the model chose the actions | Straightforward |
| Throughput | Modest | Batch endpoints, 100 records/call |

**Rule of thumb:** if it runs on a cron and nobody reads the output, use the API. If a human is in the loop asking questions, use MCP.

Do not build a nightly data sync out of MCP tool calls. It'll be slower, less predictable and harder to debug than fifteen lines against the batch endpoints.

---

## 🌬️ Breeze — HubSpot's own AI

Breeze is HubSpot's native AI layer, sold as part of the platform rather than as a developer product. Three pillars:

**Breeze Assistant** *(renamed from Breeze Copilot at INBOUND 2025)* — the in-app copilot. Answers questions grounded in CRM data, drafts on-brand content, summarises deals and tickets, researches contacts, suggests next steps, and can write back to records.

**Breeze Agents** — autonomous agents that run in the background, monitor data and take multi-step actions. As of early 2026 there are four supported "Core Agents", including the Customer Agent (support deflection), Prospecting Agent (outbound research and sequencing) and Content Agent.

**Breeze Intelligence** — data enrichment: filling in firmographic gaps on contacts and companies, buyer intent signals, form shortening.

### Where Breeze fits against what we build

Breeze is closed — it runs HubSpot's models on HubSpot's terms, inside HubSpot's UI. It's a good answer for standard CRM chores where nobody wants to own code.

It is **not** the answer when we need our own prompts, our own model choice, our own evaluation, or logic that spans HubSpot *and* other systems. That's what the MCP server and the REST API are for — Claude in the driving seat, HubSpot as one of several tools it can reach.

Pricing sits on top of the Hub subscriptions and changes regularly; check with HubSpot directly rather than trusting a number in a doc.

---

## 🛡️ Things to Get Right Before Pointing an Agent at a Live CRM

1. **Start read-only.** Authorise the MCP connection as a user with read scopes, watch what the agent actually does for a week, then decide about writes.
2. **The authorising user is the blast radius.** Not the agent, not the prompt — the human whose permissions it borrowed.
3. **Sensitive data is excluded by the server, not by your prompt.** Don't rely on instructions to keep an agent away from data; rely on scopes.
4. **CRM writes are visible to the whole business.** A mangled `dealstage` shows up in someone's forecast within minutes. Have the agent propose, and a human confirm, until trust is earned.
5. **Search lags writes.** An agent that creates a record then searches for it will report failure. Fetch by returned ID instead.
6. **Rate limits still apply.** MCP calls consume the same account quota as everything else.
7. **Log it.** Keep a record of what the agent changed — HubSpot's record history helps, but your own audit trail is better.

---

## 📚 Sources

- [HubSpot MCP Server](https://developers.hubspot.com/ai-tools/mcp) — overview of both servers
- [Integrate AI tools with the remote HubSpot MCP server](https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server)
- [Developer MCP server (local) now in GA](https://developers.hubspot.com/changelog/hubspot-developer-mcp-server-for-app-and-cms-development-now-in-ga) — 19 February 2026
- [The HubSpot MCP Server — Public Beta announcement](https://developers.hubspot.com/changelog/mcp-server-beta)
- [Spring 2026 Spotlight](https://developers.hubspot.com/changelog/spring-2026-spotlight)
- [Model Context Protocol](https://modelcontextprotocol.io/)

---

*Last updated: 27 July 2026. MCP tool lists change between releases — run `/mcp` in Claude Code to see what the server actually offers today.*
