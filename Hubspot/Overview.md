# 🟠 HubSpot — Notes

| | |
|---|---|
| 🏢 **Organisation** | AI Phoenix Ltd |
| 📚 **Topic** | The HubSpot developer platform — CRM API, SDKs, MCP servers |
| 📅 **Started** | 27 July 2026 |

---

## 📁 What Is This Folder?

Reference material for building against **HubSpot**, the CRM platform. The focus is the developer surface — authenticating, reading and writing CRM data from our own services, and connecting Claude to a HubSpot account — rather than how to use the HubSpot UI.

HubSpot is a third-party platform, not an Anthropic product. Everything here is verified against <https://developers.hubspot.com>, but HubSpot ships breaking changes twice a year, so treat the changelog as the source of truth for anything going to production.

---

## 📑 Contents

| File | What's inside |
|------|---------------|
| [HubSpot Starterpack](./HubSpot-Starterpack.md) | The main guide — data model, the Leads object, real-portal schema, authentication, the CRM API, rate limits, client libraries, webhooks, and the developer platform. |
| [HubSpot MCP & AI](./HubSpot-MCP-and-AI.md) | The two MCP servers, connecting Claude Code to a HubSpot account, the full tool inventory and its `query_crm_data` SQL surface, and what Breeze does. |
| [`hubspot_sdk_template.mjs`](./hubspot_sdk_template.mjs) | Runnable JavaScript reference — read, create, search, batch, associations, retry logic, webhook receiver. |
| [`hubspot_sdk_template.py`](./hubspot_sdk_template.py) | The Python equivalent, using `httpx` against the date-versioned endpoints. |

---

## 🧭 Suggested Reading Order

1. **HubSpot Starterpack — "What Changed in 2026"** first. Anything written before February 2026 is misleading about authentication, and most search results still are.
2. **Authentication** — decide between a service key, a project app and OAuth before writing any code.
3. **The templates** — get one call working end to end against a real account.
4. **HubSpot MCP & AI** — when you want Claude in the loop rather than a scripted integration.

A pattern worth knowing before you start: **connect the MCP server to explore the portal, then write the production integration against the REST API with a service key.** Discovery wants flexibility; production wants determinism. Details in the MCP guide.

---

## ⚡ The Short Version

- **Auth:** create a **service key** (`pat-…`) for single-account data work. UI-created private apps are legacy; the old `hapikey` API key is sunset.
- **Endpoints:** `https://api.hubapi.com` — new date-based paths look like `/crm/objects/2026-03/contacts`. `2026-03` is a literal version string, not today's date. Legacy `/crm/v3/` paths still work.
- **Rate limits:** 190 requests per 10 seconds on Professional and Enterprise; search is far tighter at ~4/second. Batch endpoints take 100 records and count as one request. The daily cap is account-wide and rarely the thing you hit — **bursts are**.
- **Gotcha that catches everyone:** you only get the properties you explicitly ask for, and property names are internal (`firstname`), not UI labels (`First Name`). The same applies to values — a stage shown as "Prospect" may be `lead` underneath.
- **When something looks missing:** check permissions before checking your code. Object access follows the seat, and `leads` in particular is gated more tightly than contacts or deals.

---

*Last updated: 30 July 2026.*
