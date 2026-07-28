# 🤖 CloseBot Starterpack

> **🏢 AI Phoenix Ltd** — Internal Reference Documentation
> Prepared by the AI Phoenix team · 29 June 2026
> Last updated: 29 June 2026

*A practical overview of the CloseBot REST API — the developer interface to CloseBot's AI sales-agent platform. Note: CloseBot is a third-party product, not an Anthropic or AI Phoenix service. Always verify details against the official docs at https://developers.closebot.com and https://docs.closebot.com.*

---

## Table of Contents

- [🤖 CloseBot Starterpack](#-closebot-starterpack)
  - [Table of Contents](#table-of-contents)
  - [🧭 What is CloseBot?](#-what-is-closebot)
  - [🧩 Core Concepts](#-core-concepts)
  - [🔑 Authentication](#-authentication)
  - [🌐 Base URL & Conventions](#-base-url--conventions)
  - [🗂️ API Surface at a Glance](#️-api-surface-at-a-glance)
  - [🚀 Quick Start](#-quick-start)
  - [📇 Working with Leads](#-working-with-leads)
  - [🤖 Working with Bots](#-working-with-bots)
  - [🔌 Sources & Integrations](#-sources--integrations)
  - [🪝 Webhooks](#-webhooks)
  - [📊 Metrics & Analytics](#-metrics--analytics)
  - [💰 Billing & Usage](#-billing--usage)
  - [⚠️ Common Pitfalls](#️-common-pitfalls)
  - [🔗 Official Resources](#-official-resources)
  - [🧠 The Main Idea](#-the-main-idea)

---

## 🧭 What is CloseBot?

CloseBot is an **AI sales-agent platform** built primarily for agencies running on **GoHighLevel (GHL)**, though it also integrates with other CRMs such as HubSpot. It automates the early stages of the sales pipeline — **lead qualification, objection handling, and appointment booking** — through natural, human-like text conversations over SMS, web chat, email, and other messaging channels.

Rather than a single static prompt, CloseBot (V2) uses an **objective-based** model: the bot works through modular tasks step by step, branching its logic based on buyer type, service interest, or urgency. This makes conversations more reliable and better suited to collecting structured lead data — name, email, interest level, booking intent — and mapping it back into the connected CRM.

The **developer API** documented here lets you manage that platform programmatically: create and publish bots, attach knowledge-base sources, drive lead conversations, stream test sessions, pull analytics, and manage agency billing — all over a standard REST interface.

> The key insight: CloseBot is the **orchestration and CRM layer**, not the model itself. You configure bots, objectives and knowledge sources; CloseBot runs the conversations against the connected channels and writes results back to your CRM.

---

## 🧩 Core Concepts

The vocabulary you will meet constantly across the API:

| Concept | What it is |
|---|---|
| **Agency** | The top-level account/tenant. Most resources (bots, billing, usage) are scoped to an agency. |
| **Source** | A connected data/CRM integration — e.g. a GoHighLevel sub-account or HubSpot. Provides channels, calendars, fields and tags. |
| **Bot** | A configured AI agent: a flow of objectives/nodes, versioned, that can be saved, validated and published. |
| **Lead** | A contact the bot converses with. Carries fields, tags, message history and an AI on/off toggle. |
| **Persona** | A reusable voice/personality definition applied to bots. |
| **Library / File** | Knowledge-base content (uploads or web-scrapes) attached to a source for the bot to reference. |
| **Smart FAQ** | Curated question/answer pairs the bot can draw on for accurate, controlled responses. |
| **Test Session** | A sandbox conversation for previewing a bot before publishing. |
| **Webhook** | An outbound event delivery so your systems react to bot activity. |

A typical hierarchy: **Agency → Source(s) → Bot(s) + Library/FAQ → Leads**.

---

## 🔑 Authentication

All API requests are authenticated with a **CloseBot API Key** passed in the **`X-CB-KEY`** header on **every** request:

```http
X-CB-KEY: cb_live_xxxxxxxxxxxxxxxxxxxx
```

> ⚠️ **Keep your key secret.** Never expose it in client-side code, browser requests, or public repositories. Treat it like a password and store it in an environment variable or secrets manager.

API keys themselves are managed through the **Account** endpoints:

| Action | Method & Path |
|---|---|
| Create a key | `POST /account/apiKey` |
| List keys | `GET /account/apiKey` |
| Delete a key | `DELETE /account/apiKey/{id}` |

**Create a key:**

```http
POST /account/apiKey HTTP/1.1
Host: api.closebot.com
X-CB-KEY: <existing-key>
Content-Type: application/json

{ "name": "My Integration Key" }
```

```json
{
  "id": "key-123abc",
  "key": "cb_live_xxxxxxxxxxxxxxxxxxxx",
  "name": "My Integration Key",
  "createdAt": "2026-06-29T10:30:00Z",
  "expiresAt": "2027-06-29T10:30:00Z"
}
```

> The full key value is shown **only once**, at creation. Capture it immediately — later you can list keys but not re-read the secret.

---

## 🌐 Base URL & Conventions

| Item | Value |
|---|---|
| **Base URL** | `https://api.closebot.com` |
| **Auth header** | `X-CB-KEY: <your key>` |
| **Content type** | `application/json` |
| **Pagination** | `page` (default `0`) and `pageSize` (default `20`) query params; responses return `total`, `page`, `pageSize`, `results[]` |
| **Timestamps** | ISO 8601 / UTC (e.g. `2026-06-29T10:30:00Z`) |
| **OpenAPI spec** | `https://developers.closebot.com/api-reference/openapi.json` |
| **Swagger JSON** | `https://megastream25-api.closebot.com/swagger/v1/swagger.json` |
| **Machine index** | `https://developers.closebot.com/llms.txt` |

List endpoints are paginated. To walk a full collection, increment `page` until you have consumed `total` records:

```http
GET /lead?page=0&pageSize=50&sourceId=source789 HTTP/1.1
Host: api.closebot.com
X-CB-KEY: <your key>
```

---

## 🗂️ API Surface at a Glance

The API is organised into the following resource groups. (Each is a family of REST endpoints — this table is a map, not an exhaustive list.)

| Group | What it covers |
|---|---|
| **Account** | Create / list / delete API keys |
| **Agency** | Get agency details, usage metrics, invite & revoke users, list agencies |
| **Billing** | Wallet balances, refills, transactions, billed usage, re-billing settings |
| **Bot** | Create (from scratch or with AI), save, validate flow, publish, duplicate, export, delete; node descriptors & builder templates; attach/detach sources; save tools |
| **Bot Metrics** | Messages, actions, booking graphs, leaderboards, logs, summaries, feedback |
| **Bot Source Variables** | Get & update per-source variables |
| **Bot Templates** | List reusable bot templates |
| **Bot Testing** | Create/update/delete test sessions, send messages, listen, force processing, rollback |
| **Hierarchy / Folders** | Organise bots and resources into folders |
| **Lead** | Get/list/search/update/delete leads, send messages, AI toggle, field updates, page history, typing state |
| **Library / Files** | Upload, web-scrape, attach/detach files to sources, content & metadata |
| **Live Demo** | Public-facing demo sessions with streamed messages |
| **Notifications** | List/update/delete notifications and forwarding settings |
| **Personas** | Create/list/update/delete reusable bot personalities |
| **Smart FAQ** | Create/list/delete FAQs, answer & follow up on multiple FAQs |
| **Source** | Add/get/update/delete sources; list calendars, channels, fields, tags, HubSpot owners |
| **Source Channels** | Manage custom channels per agency-source |
| **Webhook** | Send webhook events |

---

## 🚀 Quick Start

A minimal end-to-end flow to get talking to the API:

**1. List the sources (connected CRMs) in your agency:**

```bash
curl -s https://api.closebot.com/source \
  -H "X-CB-KEY: $CLOSEBOT_API_KEY"
```

**2. List leads for a source:**

```bash
curl -s "https://api.closebot.com/lead?sourceId=source789&page=0&pageSize=20" \
  -H "X-CB-KEY: $CLOSEBOT_API_KEY"
```

**3. Send a message to a lead:**

```bash
curl -s -X POST https://api.closebot.com/lead/lead123/send-message \
  -H "X-CB-KEY: $CLOSEBOT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "body": "Hi Jane — are you still interested in booking a call?" }'
```

The same three calls in **JavaScript (Node, fetch)**:

```js
const BASE = "https://api.closebot.com";
const headers = {
  "X-CB-KEY": process.env.CLOSEBOT_API_KEY,
  "Content-Type": "application/json",
};

// List sources
const sources = await fetch(`${BASE}/source`, { headers }).then(r => r.json());

// List leads for a source
const leads = await fetch(
  `${BASE}/lead?sourceId=source789&page=0&pageSize=20`,
  { headers }
).then(r => r.json());

// Send a message to a lead
await fetch(`${BASE}/lead/lead123/send-message`, {
  method: "POST",
  headers,
  body: JSON.stringify({ body: "Hi Jane — still keen to book a call?" }),
});
```

And in **Python (requests)**:

```python
import os, requests

BASE = "https://api.closebot.com"
headers = {
    "X-CB-KEY": os.environ["CLOSEBOT_API_KEY"],
    "Content-Type": "application/json",
}

leads = requests.get(
    f"{BASE}/lead",
    headers=headers,
    params={"sourceId": "source789", "page": 0, "pageSize": 20},
).json()

requests.post(
    f"{BASE}/lead/lead123/send-message",
    headers=headers,
    json={"body": "Hi Jane — still keen to book a call?"},
)
```

---

## 📇 Working with Leads

Leads are the contacts your bot converses with. Key endpoints:

| Action | Method & Path |
|---|---|
| List leads | `GET /lead?page=&pageSize=&sourceId=&leadId=` |
| Get a lead | `GET /lead/{leadId}` |
| Search leads | `POST /lead/search` |
| Send a message | `POST /lead/{leadId}/send-message` |
| Update lead fields | `PUT /lead/{leadId}/fields` |
| Get AI toggle | `GET /lead/{leadId}/ai-toggle` |
| Set AI toggle | `PUT /lead/{leadId}/ai-toggle` |
| Page-visit history | `GET /lead/{leadId}/page-history` |
| Delete a lead | `DELETE /lead/{leadId}` |

**Example — list leads response:**

```json
{
  "total": 150,
  "page": 0,
  "pageSize": 20,
  "results": [
    {
      "id": "lead123",
      "name": "John Doe",
      "contactId": "contact456",
      "lastMessageTime": "2026-06-15T10:30:00Z",
      "lastMessage": "Thanks for reaching out",
      "starred": false,
      "unread": true,
      "source": { "name": "GoHighLevel", "id": "source789" },
      "tags": ["prospect", "high-priority"],
      "fields": [],
      "instances": []
    }
  ]
}
```

> 💡 The **AI toggle** is the programmatic equivalent of "pause the bot and let a human take over." Turn it off when a human agent steps into the conversation, and back on to hand control to the bot again.

---

## 🤖 Working with Bots

A bot is a versioned flow you build, validate, then publish. The lifecycle endpoints:

| Stage | Endpoint(s) |
|---|---|
| **Create** | `POST /bot` (from scratch) · `POST /bot/create-with-ai` (AI-assisted) |
| **Inspect** | `GET /bot/{id}` · `GET /bot` (list) · `GET /bot/{id}/steps` |
| **Build** | `POST /bot/{id}/save` · `POST /bot/save-tools` · node descriptors & builder templates |
| **Validate** | `POST /bot/validate-flow` — preview/validate a KDL import without creating a bot |
| **Wire up data** | `POST /bot/{id}/attach-source` · `POST /bot/{id}/detach-source` |
| **Ship** | `POST /bot/{id}/publish` |
| **Manage** | `POST /bot/{id}/duplicate` · `GET /bot/{id}/export` · `DELETE /bot/{id}` |

A common build loop:

1. **Create** a bot (optionally with AI to bootstrap the flow).
2. **Save** edits to the working version and **validate the flow** to catch structural errors early.
3. **Attach** a source so the bot can read CRM fields, calendars and channels.
4. **Test** it in a sandbox session (see below) until conversations behave.
5. **Publish** to push the version live.

> ⚠️ Bots are **versioned**. Saving updates the working version; **publishing** is what makes a version active for real leads. Validate before you publish.

**Testing a bot before going live** — the Bot Testing group lets you drive a sandbox conversation:

| Action | Path |
|---|---|
| Create a test session | `POST /bot-testing/session` |
| Send a message | `POST /bot-testing/session/{id}/message` |
| Listen for responses | `GET /bot-testing/session/{id}/listen` |
| Force processing | `POST /bot-testing/session/{id}/force` |
| Roll back state | `POST /bot-testing/session/{id}/rollback` |

---

## 🔌 Sources & Integrations

A **source** is a connected CRM/channel integration (GoHighLevel sub-account, HubSpot, etc.). It exposes the building blocks a bot needs:

| Action | Path |
|---|---|
| Add a source | `POST /source` |
| Get / list sources | `GET /source/{id}` · `GET /source` |
| Update / delete | `PUT /source/{id}` · `DELETE /source/{id}` |
| List calendars | `GET /source/{id}/calendars` |
| List channels | `GET /source/{id}/channels` |
| List fields | `GET /source/{id}/fields` |
| List tags | `GET /source/{id}/tags` |
| List HubSpot owners | `GET /source/{id}/hubspot-owners` |

**Knowledge base (Library):** attach documents or web-scrapes to a source so the bot can answer accurately:

- `POST /library/upload` — upload a file
- `POST /library/web-scrape` — create a file from a website URL
- `POST /library/{fileId}/attach` / `…/detach` — link or unlink to a source
- `GET /library/{fileId}/content` · `GET /library/{fileId}` (metadata)

**Smart FAQ:** for tightly controlled answers, curate question/answer pairs (`POST /smart-faq`, `GET /smart-faq`) that the bot draws on instead of free-form generation.

---

## 🪝 Webhooks

CloseBot can push **outbound events** to your systems so you can react to bot activity (new bookings, qualified leads, tag changes) without polling.

```http
POST /webhook/send HTTP/1.1
Host: api.closebot.com
X-CB-KEY: <your key>
Content-Type: application/json
```

> 🔒 **Verify and secure your receiver.** Treat the endpoint that *receives* webhooks as public-facing: validate payloads, respond quickly with `2xx`, and process asynchronously. Notification **forwarding settings** (`GET/PUT /notification/forwarding-settings`) control where alerts are routed.

---

## 📊 Metrics & Analytics

The Bot Metrics group surfaces operational and performance data:

| Metric | Endpoint |
|---|---|
| Message count / records | `GET /botmetric/message-count` · `GET /botmetric/messages` |
| Action count / records | `GET /botmetric/action-count` · `GET /botmetric/actions` |
| Booking graph | `GET /botmetric/booking-graph` |
| Agency summary / metric | `GET /botmetric/agency-summary` · `GET /botmetric/agency-metric` |
| Leaderboards | `GET /botmetric/leaderboard/global` · `…/local` |
| Logs | `GET /botmetric/logs` |
| Message feedback | `GET /botmetric/messages-with-feedback` · `POST /botmetric/message-feedback` |

These power dashboards: conversation volume, booking conversion over time, and feedback signals you can feed back into prompt/objective tuning.

---

## 💰 Billing & Usage

CloseBot bills on a **wallet** model at the agency (and per-source) level. The Billing and Agency groups expose:

| Concern | Endpoint(s) |
|---|---|
| Agency usage metrics | `GET /agency/usage` |
| Agency / source wallet balance | `GET /billing/agency-balance` · `GET /billing/source-balance` |
| Refill a wallet | `POST /billing/refill-agency` · `POST /billing/refill-source` |
| Transactions | `GET /billing/agency-transactions` · `GET /billing/source-transactions` |
| Billed usage | `GET /billing/billed-usages` |
| Re-billing (auto top-up) | `GET/PUT /billing/re-billing` |

> 💡 **Re-billing** is automatic wallet top-up: when a balance falls below a threshold the configured payment method is charged. Check it before assuming a bot went quiet for technical reasons — it may simply be out of credit.

---

## ⚠️ Common Pitfalls

- **Forgetting the `X-CB-KEY` header** — it is required on *every* request, not just login. A missing/invalid key returns an auth error.
- **Not capturing the key at creation** — the full secret is returned only once, on `POST /account/apiKey`. Store it immediately.
- **Saving but not publishing** — edits land on the working version; leads only see a **published** version. Always `validate-flow` then `publish`.
- **Ignoring pagination** — list endpoints cap at `pageSize` (default 20). Loop on `page` until you have read `total` records, or you will silently miss data.
- **Leaking keys client-side** — never embed the API key in browser or mobile code. Proxy through your own backend.
- **Assuming endpoint paths are final** — exact paths and payloads can evolve. This guide is a curated map; treat the **OpenAPI/Swagger spec** as the source of truth.
- **Confusing the two domains** — `developers.closebot.com` is the **API reference**; `docs.closebot.com` is the **product/how-to** documentation. Different audiences.

---

## 🔗 Official Resources

| Resource | URL |
|---|---|
| Developer API reference | https://developers.closebot.com |
| Product documentation | https://docs.closebot.com |
| OpenAPI specification | https://developers.closebot.com/api-reference/openapi.json |
| Swagger JSON | https://megastream25-api.closebot.com/swagger/v1/swagger.json |
| Machine-readable index (for LLMs) | https://developers.closebot.com/llms.txt |
| Blog | https://closebot.com/blog |

---

## 🧠 The Main Idea

CloseBot is an **AI sales agent for GoHighLevel-style agencies**, and its REST API is the way to manage that platform programmatically. The mental model is a simple hierarchy: an **agency** owns **sources** (connected CRMs), each source feeds **bots** (versioned, objective-driven conversation flows backed by a knowledge base and FAQs), and bots converse with **leads** to qualify them and book appointments — writing results back into the CRM.

Authenticate with the `X-CB-KEY` header, build and **validate** a bot, **attach** a source, **test** it in a sandbox, then **publish**. From there, drive lead conversations, react to **webhook** events, watch the **metrics**, and keep an eye on the **wallet**. When in doubt about an exact path or payload, defer to the live OpenAPI spec — the platform evolves, and the spec is canonical.
