# 🟠 HubSpot Starterpack

> **🏢 AI Phoenix** — Internal Reference Documentation
> Prepared by the AI Phoenix team · 30 July 2026

*A developer-focused guide to the HubSpot platform: authentication, the CRM API, client libraries, rate limits, and webhooks. HubSpot is a third-party platform, not an Anthropic product — verify details against the official docs at <https://developers.hubspot.com>.*

> ⚠️ **HubSpot changed a lot in the first half of 2026.** Date-based API versioning, service keys, and two MCP servers all landed between February and April. Older blog posts and Stack Overflow answers will tell you to use API keys or UI-created private apps — both are now legacy. This guide reflects the platform as of **July 2026**.

---

## 📑 Table of Contents

- [🧭 What HubSpot Is, for a Developer](#-what-hubspot-is-for-a-developer)
- [🗓️ What Changed in 2026](#️-what-changed-in-2026)
- [🧩 The CRM Data Model](#-the-crm-data-model)
- [🧲 The Leads Object](#-the-leads-object)
- [🗂️ What a Real Portal's Schema Looks Like](#️-what-a-real-portals-schema-looks-like)
- [🔑 Authentication — Pick One](#-authentication--pick-one)
- [🌐 Calling the API](#-calling-the-api)
- [🔍 Search, Batch and Associations](#-search-batch-and-associations)
- [🚦 Rate Limits](#-rate-limits)
- [📦 Client Libraries](#-client-libraries)
- [🔔 Webhooks](#-webhooks)
- [🏗️ Building Apps on the Developer Platform](#️-building-apps-on-the-developer-platform)
- [⚠️ Common Pitfalls](#️-common-pitfalls)
- [📚 Sources](#-sources)

---

## 🧭 What HubSpot Is, for a Developer

HubSpot is a CRM platform. Commercially it's sold as a set of "Hubs" (Marketing, Sales, Service, Content, Operations, Data, Commerce), but underneath them all sits **one shared CRM database** — the same contacts, companies and deals, viewed through different products.

For our purposes there are three ways in:

| Surface | What it's for | Where it runs |
|---------|--------------|---------------|
| **REST API** | Read and write CRM data from our own services | Anywhere — `api.hubapi.com` |
| **Developer platform (apps)** | Build UI extensions, cards, serverless functions, webhooks | Inside HubSpot, deployed via the HubSpot CLI |
| **MCP servers** | Let an AI agent read and write the CRM in natural language | Remote (`mcp.hubspot.com`) or local |

Most integration work is the first row. The MCP servers are the interesting new option and get their own guide — see [HubSpot MCP & AI](./HubSpot-MCP-and-AI.md).

---

## 🗓️ What Changed in 2026

Worth knowing before you read anything else about HubSpot online.

| Date | Change | Why it matters |
|------|--------|----------------|
| **10 Feb 2026** | **Service keys** enter public beta | The new recommended credential for system-to-system data integrations. Private apps created in the UI are now *legacy*. |
| **19 Feb 2026** | **Developer MCP server (local)** GA | Scaffold and build HubSpot apps from Claude Code, Cursor, VS Code. |
| **Mar 2026** | **Date-based API versioning** — `/2026-03/` | Replaces `/v1/`, `/v3/`, `/v4/`. New versions in March and September, each supported 18 months. |
| **Mar 2026** | **Developer Platform 2026.03** GA | Serverless functions reintroduced; App Pages; new `-hsmeta.json` config layout. |
| **13 Apr 2026** | **Remote CRM MCP server** GA | `mcp.hubspot.com` — agent-to-CRM access over OAuth. |
| **1 Aug 2026** | Projects on platform **2025.1 reach end of support** | Builds on 2025.1 will start failing. |
| **31 Oct 2026** | Classic CRM cards must migrate to **App Cards** | Certification revocation / marketplace delisting after this. |

The old **API key** (`hapikey` query parameter) is sunset for data access. If you find one in a codebase, it needs replacing.

---

## 🧩 The CRM Data Model

Four concepts and you can read most of the API.

**Objects** — the types of thing HubSpot stores. Standard ones are `contacts`, `companies`, `deals`, `tickets`, `products`, `line_items`, `quotes`, plus commerce objects (carts, orders, invoices, subscriptions) and the `leads` object covered below. You can also define **custom objects** on Enterprise.

**Records** — individual instances of an object. Each has a numeric `id` (HubSpot calls it the *record ID*). Note that the ID is also exposed as an ordinary property named **`hs_object_id`** — that's the name to use when filtering, sorting or selecting on it. There is no queryable property called `id`.

**Properties** — the fields on a record. `firstname`, `email`, `dealstage`, `amount`. Two things trip people up:
- Property names are **internal names**, not the labels shown in the UI. `First Name` in the UI is `firstname` in the API.
- **You only get the properties you ask for.** A bare `GET` returns a small default set, not everything. Pass `properties=email,firstname,lifecyclestage` explicitly.

**Associations** — typed links between records (contact → company, deal → line item). They have a *category* (`HUBSPOT_DEFINED` or `USER_DEFINED`) and a numeric *type ID*. Associations are their own API, not a property.

**Engagements** are activity records — calls, emails, meetings, notes, tasks — associated to the records they relate to.

---

## 🧲 The Leads Object

Worth its own section because it's frequently missed, and because it's usually the right answer for "we have an inbound enquiry, where does it go?"

HubSpot has a first-class **`leads`** object, distinct from both contacts and deals. It backs the prospecting workspace, and the model is:

- The **Contact** remains the person record — name, email, phone.
- The **Lead** is the *work item*: the thing a sales rep picks up, moves through stages, and closes out. It's associated to its contact via **`hs_primary_contact_id`**.

That separation is the point. A contact who enquires three times generates one contact record and three leads, and you can close out the first two without touching the person's data.

### Properties you'll actually use

| Property | What it is |
|---|---|
| `hs_lead_name` | Display name of the lead |
| `hs_pipeline_stage` | Current stage — the ID, not the label |
| `hs_lead_label` | `HOT` / `WARM` / `COLD` |
| `hs_lead_source` | Standard source enumeration |
| `hs_lead_type` | New business / Upsell / Re-attempting |
| `hubspot_owner_id` | The assigned rep ("Lead Owner") |
| `hs_primary_contact_id` | The association back to the Contact |
| `hs_associated_contact_*` | Rollup fields mirroring the contact (email, name…) — read-only conveniences |

### Pipelines and stages

Leads have their **own** pipeline, separate from deal pipelines. A commonly configured stage set is **New → Attempting → Connected → Qualified → Disqualified**, but the stages are **per portal** — customised names and extra stages are normal.

**Read them, don't hard-code them:**

```bash
GET /crm/v3/pipelines/leads
```

The response gives the stage IDs, which is what `hs_pipeline_stage` takes. Stage internal IDs are opaque numbers, not slugs, so there's no guessing them from the label.

### Access caveat

Leads are permission-gated more tightly than contacts or deals. A user (or an MCP connection authorised by that user) without the leads permission gets an `AUTHORIZATION_ERROR`, even though the object plainly exists in the portal. A service key with the right scopes reads it fine. If leads look "missing", check permissions before checking your code — see [HubSpot MCP & AI](./HubSpot-MCP-and-AI.md#permissions-decide-what-you-can-see).

---

## 🗂️ What a Real Portal's Schema Looks Like

Documentation shows you a handful of tidy properties. A production portal is not that. A profile of the `contacts` object on one live account:

| | Count |
|---|---|
| Total properties | **289** |
| `hs_`-prefixed HubSpot internals | **201** |
| Genuinely custom (created by the business) | **13** |
| The rest | Standard editable fields (`firstname`, `email`, `industry`, `lifecyclestage`…) |

Roughly **seven in ten properties are HubSpot's own machinery** — analytics attribution, email engagement counters, calculated scores, sync bookkeeping. They're read-only noise for most integration work.

**Practical consequences:**

- **Filter to non-`hs_` first** when mapping a schema. It turns 289 rows into about 90 and loses nothing you were going to write to.
- **Custom properties are a small, meaningful set.** Those 13 tell you more about how the business works than the other 276 combined — they're where the domain lives. Read their descriptions.
- **Watch for leftovers from other integrations.** Portals accumulate fields from every tool that's ever been connected. Prefixed clusters (`salesforce_*`, `mailchimp_*`, `sync_to_*`) are usually residue from a previous CRM or a retired integration, not live schema.

### Labels are not values

Portals relabel standard fields constantly, and **the UI label is not what the API takes**. Seen on a live portal:

| Internal value (`lifecyclestage`) | Label shown in the UI |
|---|---|
| `lead` | "Prospect" |
| `salesqualifiedlead` | "Sales Generated Lead" |

Someone reading the UI will tell you the stage is "Prospect". Writing `"Prospect"` fails. Always pull the definition and write the internal value.

### Don't guess property types

Type is not inferable from the name, and getting it wrong wastes an afternoon:

- `industry` **looks** like a picklist. On contacts it's a free-text string — any value is accepted, no option setup needed.
- `hs_lead_status` looks like it might hold a person or a label. It's a fixed workflow enum: `NEW`, `OPEN`, `IN_PROGRESS`, `OPEN_DEAL`, `UNQUALIFIED`, `ATTEMPTED_TO_CONTACT`, `CONNECTED`, `BAD_TIMING`.
- An enumeration can exist with **placeholder options** someone never finished filling in. Check `options` before assuming a picklist is usable.

```bash
# The definition, including options — one call, saves the guesswork
GET /crm/v3/properties/contacts/{propertyName}
```

### Creating properties is a separate permission

Two independent gates, and having one does not grant the other:

| To create a property… | You need |
|---|---|
| In the UI | The **"Edit property settings"** permission on your seat |
| Via the API | `crm.schemas.{object}.write` scope on the key |

A Super Admin-adjacent seat frequently lacks the first. If schema changes are part of your project, confirm who can actually make them **before** you plan around it.

---

## 🔑 Authentication — Pick One

Every request is a bearer token in an `Authorization` header. The only question is where the token comes from.

```
Authorization: Bearer <token>
```

### The decision table

| You are… | Use | Notes |
|----------|-----|-------|
| Reading/writing CRM data in **one** HubSpot account, no UI or webhooks | **Service key** *(beta)* | The current recommendation. No app to build. |
| Doing the above but you **need webhooks or UI extensions** | **Project-based app** with a static access token | Service keys can't do either. |
| Shipping to the **Marketplace** or many customer accounts | **OAuth 2.0** | Refresh-token flow, needs a backend. Up to 10 accounts if privately distributed, unlimited via Marketplace. |
| Configuring app-level features (e.g. custom channel registration) | **Developer API key** | Narrow, endpoint-specific. Not for data. |
| Anything, ever | ~~**API key** (`hapikey`)~~ | **Sunset.** Migrate off it. |

### Service keys — the default choice

Created in the HubSpot UI, not in code:

1. **Development → Keys → Service keys → Create service key** (also at *Settings → Integrations → Service keys*).
2. Name it after the integration that will use it.
3. **Add new scope** for each permission — e.g. `crm.objects.contacts.read`, `crm.objects.deals.write`. Grant the minimum.
4. **Create**, then **Show → Copy**. The token starts with `pat-` (e.g. `pat-na1-…`).

Only **Super Admins** and users with *Developer tools* permission can create them.

```bash
curl --request GET \
  --header "Authorization: Bearer pat-na1-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx" \
  --url "https://api.hubapi.com/crm/v3/objects/contacts?limit=10&archived=false"
```

**Rotation.** From the key's detail page: *Rotate and expire now* if it's leaked, or *Rotate and expire later* for planned rotation — the old key keeps working for 7 days, which is your window to redeploy. Rotate on a six-month cadence.

**What service keys cannot do:** webhooks, UI extensions, or any other developer-platform feature. Data only.

### OAuth 2.0 in one paragraph

Redirect the user to HubSpot's authorise URL with your `client_id`, requested scopes and `redirect_uri`. HubSpot redirects back with a `code`. Exchange the code for an `access_token` (short-lived) and a `refresh_token` (long-lived) at the token endpoint. Store the refresh token per account, and refresh before expiry. The Node SDK wraps the exchange in `hubspotClient.oauth.tokensApi.create(...)`.

### 🔐 Handling credentials at AI Phoenix

Never commit a token. Load from the environment (`HUBSPOT_ACCESS_TOKEN`), keep `.env` gitignored, and use a separate key per integration so one can be rotated without taking the others down.

---

## 🌐 Calling the API

**Base URL:** `https://api.hubapi.com`

Two URL shapes are live at once:

```
Legacy numeric   https://api.hubapi.com/crm/v3/objects/contacts
Date-based       https://api.hubapi.com/crm/objects/2026-03/contacts
```

The date sits **between the API name and the resource**, and `2026-03` is a **literal version string, not today's date** — never build it dynamically. New versions ship each March and September; each gets 6 months as *Current* and 12 more as *Supported*, then goes unsupported. Current `v4` APIs are expected to go unsupported when `/2027-03/` lands.

**Practical advice:** put the version in config (`HUBSPOT_API_VERSION=2026-03`), not scattered through the code. Migrating is then one variable and a test run.

### The CRUD shape

```bash
# Read a page
GET  /crm/objects/2026-03/contacts?limit=10&properties=email,firstname

# Read one
GET  /crm/objects/2026-03/contacts/{contactId}?properties=email,firstname

# Create
POST /crm/objects/2026-03/contacts
     { "properties": { "email": "a@b.com", "firstname": "Ada" } }

# Update (partial)
PATCH /crm/objects/2026-03/contacts/{contactId}
     { "properties": { "lifecyclestage": "customer" } }

# Archive (soft delete)
DELETE /crm/objects/2026-03/contacts/{contactId}
```

Everything lives under `properties`. There is no flat top-level field for `email`.

### Pagination

Cursor-based. The response carries `paging.next.after`; feed it back as the `after` query parameter until `paging` is absent.

```json
{
  "results": [ ... ],
  "paging": { "next": { "after": "1234567", "link": "..." } }
}
```

Don't try to compute offsets — there aren't any. The official SDKs expose auto-paginating iterators; prefer those.

---

## 🔍 Search, Batch and Associations

### Search

`POST /crm/objects/2026-03/{object}/search` with filter groups. Filters **within** a group are `AND`; **groups** are `OR`.

```json
{
  "filterGroups": [
    { "filters": [
      { "propertyName": "createdate", "operator": "GTE", "value": "1750000000000" },
      { "propertyName": "lifecyclestage", "operator": "EQ", "value": "lead" }
    ]}
  ],
  "sorts": [{ "propertyName": "createdate", "direction": "DESCENDING" }],
  "properties": ["email", "firstname", "createdate"],
  "limit": 100
}
```

Gotchas that cost people an afternoon:
- Search is **rate-limited far more tightly** than the rest of the API — about **4 requests/second**.
- Newly written records take a few seconds to become searchable. Search is not read-your-writes.
- Date values are **Unix milliseconds**.
- Max `limit` is 100, and search paging is capped — for full exports use the list endpoints, not search.

### Batch

Batch endpoints count as **one request** against the rate limit and take up to **100 records**, which makes them the single biggest performance lever available.

```
POST /crm/objects/2026-03/contacts/batch/read
POST /crm/objects/2026-03/contacts/batch/create
POST /crm/objects/2026-03/contacts/batch/update
POST /crm/objects/2026-03/contacts/batch/archive
```

A batch can partially succeed — it returns `207 MULTI_STATUS` with per-record errors. Check the body; don't just check the status code.

### Associations

```javascript
// Node SDK
await hubspotClient.crm.associations.v4.basicApi.create(
  'companies', companyId,
  'contacts',  contactId,
  [{ associationCategory: 'HUBSPOT_DEFINED', associationTypeId: AssociationTypes.companyToContact }]
)
```

You can also pull associated IDs inline on a read by passing an `associations` parameter, which saves a round trip.

---

## 🚦 Rate Limits

### Private apps and service keys, per account

| Tier | Per 10 seconds | Per day |
|------|---------------|---------|
| Free & Starter | 100 | 250,000 |
| Professional | 190 | 625,000 |
| Enterprise | 190 | 1,000,000 |
| With API Limit Increase add-on | 250 | 1,000,000+ |

Up to two limit increases can be purchased per account.

**OAuth marketplace apps:** 110 requests per 10 seconds per installing account. The limit-increase add-on does **not** apply.

**Search API:** ~4 requests/second, tracked separately.

### What the limits feel like in practice

Two things the table doesn't tell you, both confirmed against a live Enterprise portal:

**The daily allowance is account-wide and shared.** It is not per key. Every service key, private app and integration on the account draws from the same 1,000,000-call bucket. Adding a second integration doesn't add a second allowance.

**The daily cap is almost never what you hit.** That portal was running several established integrations and consuming roughly **1% of its daily allowance** — about 11,000 calls against a million. A new integration doing a handful of calls per event disappears into the rounding.

**The burst window is the real constraint**, and search is the sharp edge of it — ~4 requests/second against 190 per 10 seconds for everything else. What actually breaks things is a spike: a backlog draining after downtime, a fan-out over an array, a retry storm, a migration script with no pacing.

So the engineering effort belongs on burst behaviour, not on daily budgeting:

- Process sequentially where you can — one at a time is usually fast enough and always safe.
- Use batch endpoints (100 records, one request) instead of loops.
- Back off on `429` with jitter, and don't alert a human on it — it's expected, not a failure.
- Be especially careful with search in any loop. It's the limit you'll meet first.

### Headers and errors

| Header | Meaning |
|--------|---------|
| `X-HubSpot-RateLimit-Max` | Ceiling for the short window |
| `X-HubSpot-RateLimit-Remaining` | Left in the current window |
| `X-HubSpot-RateLimit-Daily` | Daily ceiling |
| `X-HubSpot-RateLimit-Daily-Remaining` | Left today |

Search responses omit these headers, and OAuth requests omit the daily ones.

Exceeding a limit returns **`429`** with a `policyName` telling you which one you hit (daily vs per-second). Handle it:

```javascript
async function withRetry(fn, attempts = 5) {
  for (let i = 0; i < attempts; i++) {
    try {
      return await fn()
    } catch (err) {
      const status = err?.code ?? err?.response?.status
      if (status !== 429 && status < 500) throw err        // don't retry 4xx
      if (i === attempts - 1) throw err
      await new Promise(r => setTimeout(r, 2 ** i * 1000 + Math.random() * 300))
    }
  }
}
```

Exponential backoff **with jitter** — without jitter, a fleet of workers retries in lockstep and you hit the limit again immediately.

The daily counter resets at midnight in the account's configured time zone, not UTC.

---

## 📦 Client Libraries

Official SDKs exist for **TypeScript/Node, Python, PHP, Ruby, Java and Go**, generated from a central API specification.

### Node / TypeScript — `@hubspot/api-client`

The mature, widely used one (v14.x as of July 2026).

```bash
npm install @hubspot/api-client
```

```javascript
import { Client } from '@hubspot/api-client'

const hubspotClient = new Client({
  accessToken: process.env.HUBSPOT_ACCESS_TOKEN,
  numberOfApiCallRetries: 3,
})

const page = await hubspotClient.crm.contacts.basicApi.getPage(
  10,          // limit
  undefined,   // after
  ['email', 'firstname', 'lastname'],
)
```

It rate-limits itself using Bottleneck (defaults: `minTime: 1000/9`, `maxConcurrent: 6`) and retries `5xx` responses with a `200 × retryNumber` ms delay, plus a 10-second retry on rate-limited calls when `numberOfApiCallRetries` is set.

### Python — two options

The **new** date-versioned SDK is `hubspot-sdk`, built on `httpx` with sync and async clients, full type hints, and auto-paginating iterators. It's still **pre-release** — pin the version and test before putting it in production.

```bash
pip install --pre hubspot-sdk     # 0.1.0a9 at time of writing, Python 3.9+
```

```python
from hubspot_sdk import HubSpot

client = HubSpot(access_token=os.environ["HUBSPOT_ACCESS_TOKEN"])
result = client.crm.objects.contacts.get(contact_id="12345")

for contact in client.crm.objects.contacts.list(limit=100):
    ...   # auto-paginates
```

The **established** package is `hubspot-api-client` (`pip install hubspot-api-client`) — v3-shaped, stable, what most existing HubSpot Python code uses.

> **Which to use:** new Python work → `hubspot-sdk`, accepting the pre-release caveat. Anything that must not break → `hubspot-api-client`. Node work → `@hubspot/api-client`, no ambiguity.

### When to skip the SDK

For a handful of endpoints, plain `fetch`/`httpx` against the date-versioned URLs is less machinery than an SDK, and it's the most direct way to use `/2026-03/` paths. See the runnable templates in this folder — [`hubspot_sdk_template.mjs`](./hubspot_sdk_template.mjs) and [`hubspot_sdk_template.py`](./hubspot_sdk_template.py).

---

## 🔔 Webhooks

Webhooks push CRM changes to your endpoint instead of you polling for them. **They require a project-based app** — a service key will not do.

- Subscribe per event type: object created, property changed, deleted, association changed.
- HubSpot batches events; your handler receives an **array**, not a single event.
- Requests are signed — validate the `X-HubSpot-Signature-v3` header against your app secret before trusting the body.
- Respond `2xx` fast (target well under 5 seconds) and do the real work on a queue. Slow endpoints get throttled and eventually unsubscribed.
- Delivery is at-least-once and **not ordered**. Make handlers idempotent.

The **Webhooks Journal API** (expanded in 2026.03) is the pull-based alternative: batched reads of up to 100 entries, CRM object filtering, list-membership subscriptions and snapshot status polling. Better than webhooks when you want to catch up after downtime.

---

## 🏗️ Building Apps on the Developer Platform

Needed for UI extensions, cards, serverless functions, or Marketplace distribution.

```bash
npm install -g @hubspot/cli
hs init                 # authenticate against an account
hs project create       # scaffold a project
hs project dev          # local dev with live reload
hs project upload       # deploy
```

Structure notes for platform **2026.03**:
- Configuration is per-component `*-hsmeta.json` files (e.g. `app-hsmeta.json`), replacing the older single-file configs.
- Scopes are declared in `app-hsmeta.json` (`crm.objects.contacts.write`), not in the UI.
- Auth type is set there too — `"type": "static"` for a single-account static token, or OAuth for distribution.
- **Serverless functions** returned in 2026.03 and integrate with App Cards, App Pages and App Settings.
- **App Pages** allow multi-page custom experiences with their own navigation.

Two deadlines already noted above: platform **2025.1 dies 1 August 2026**, and classic CRM cards must be **App Cards by 31 October 2026**.

---

## ⚠️ Common Pitfalls

1. **Expecting all properties back.** Always pass `properties=` explicitly.
2. **Using UI labels as property names.** Look up internal names in *Settings → Properties*.
3. **Writing then immediately searching.** The search index lags a few seconds.
4. **Hard-coding `2026-03` in 40 files.** One config value, please.
5. **Looping single requests where a batch would do.** 100 records per call, counted as one.
6. **Ignoring `207` responses.** Batches partially fail silently if you only check the status code.
7. **Retrying without jitter.** Synchronised retries re-trigger the limit.
8. **Reaching for a service key when you need webhooks.** It can't; you need a project app.
9. **Following a 2024 tutorial.** If it says `hapikey`, close the tab.
10. **Timestamps.** The REST API speaks Unix **milliseconds**; most date pickers give seconds. (The MCP server's SQL tool wants `'YYYY-MM-DD'` strings instead — same platform, different convention.)
11. **Guessing a property's type from its name.** `industry` is free text, not a picklist. Fetch the definition.
12. **Writing a UI label instead of the internal value.** "Prospect" in the UI can be `lead` in the API.
13. **Hard-coding pipeline stage IDs.** They're per portal. Read them from `/crm/v3/pipelines/{objectType}`.
14. **Confusing owner IDs with user IDs.** They're different numbers; `hubspot_owner_id` wants the owner ID.
15. **Reading "missing object" for "no permission".** An `AUTHORIZATION_ERROR` on `leads` means the seat, not the platform.

---

## 📚 Sources

- [HubSpot Developer Documentation](https://developers.hubspot.com/) — canonical reference
- [2026-03 API reference](https://developers.hubspot.com/docs/api/overview)
- [Make API requests using a service key (BETA)](https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/account-service-keys)
- [Service Keys enter public beta](https://developers.hubspot.com/changelog/service-keys) — 10 February 2026
- [Date-based API Versioning Migration Playbook](https://developers.hubspot.com/blog/date-based-api-versioning-migration-playbook)
- [Spring 2026 Spotlight](https://developers.hubspot.com/changelog/spring-2026-spotlight) — platform 2026.03
- [API usage guidelines and limits](https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines)
- [Updated SDKs for Date-based Versioning](https://developers.hubspot.com/changelog/updated-sdks-for-date-based-versioning) — 10 June 2026
- [Properties API](https://developers.hubspot.com/docs/api/crm/properties) · [Pipelines API](https://developers.hubspot.com/docs/api/crm/pipelines) · [Leads object](https://developers.hubspot.com/docs/api/crm/leads)
- [hubspot-api-nodejs on GitHub](https://github.com/HubSpot/hubspot-api-nodejs) · [`hubspot-sdk` on PyPI](https://pypi.org/project/hubspot-sdk/)
- Portal statistics, permission behaviour and rate-limit consumption figures above were observed directly against a live production portal in July 2026.

---

*Last updated: 30 July 2026. HubSpot ships breaking changes twice a year — re-check the changelog before relying on anything here for production work.*
