/**
 * ╔══════════════════════════════════════════════════════════════════╗
 * ║                                                                  ║
 * ║   ██████╗ ██╗  ██╗ ██████╗ ███████╗███╗   ██╗██╗██╗  ██╗       ║
 * ║   ██╔══██╗██║  ██║██╔═══██╗██╔════╝████╗  ██║██║╚██╗██╔╝       ║
 * ║   ██████╔╝███████║██║   ██║█████╗  ██╔██╗ ██║██║ ╚███╔╝        ║
 * ║   ██╔═══╝ ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║██║ ██╔██╗        ║
 * ║   ██║     ██║  ██║╚██████╔╝███████╗██║ ╚████║██║██╔╝ ██╗       ║
 * ║   ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝╚═╝  ╚═╝       ║
 * ║                                                                  ║
 * ║   AI Phoenix — HubSpot SDK Template (JavaScript)                 ║
 * ║                                                                  ║
 * ╠══════════════════════════════════════════════════════════════════╣
 * ║                                                                  ║
 * ║   Version:      1.0.0                                            ║
 * ║   Last Updated: 30 July 2026                                     ║
 * ║   Author:       AI Phoenix                                       ║
 * ║   License:      Internal Use                                     ║
 * ║                                                                  ║
 * ║   Description:                                                   ║
 * ║   A practical reference for the most common HubSpot CRM API      ║
 * ║   calls, in both styles: the official SDK and raw fetch against  ║
 * ║   the date-versioned endpoints. Copy the bit you need.           ║
 * ║                                                                  ║
 * ╠══════════════════════════════════════════════════════════════════╣
 * ║                                                                  ║
 * ║   Setup                                                          ║
 * ║   ─────                                                          ║
 * ║   1. Install the SDK:   npm install @hubspot/api-client          ║
 * ║   2. Create a service key in HubSpot:                            ║
 * ║        Development → Keys → Service keys → Create service key    ║
 * ║        Grant only the scopes you need, then Show → Copy.         ║
 * ║   3. Set env variable:                                           ║
 * ║        $env:HUBSPOT_ACCESS_TOKEN = "pat-na1-..."   (PowerShell)  ║
 * ║        export HUBSPOT_ACCESS_TOKEN="pat-na1-..."   (bash)        ║
 * ║                                                                  ║
 * ║   API versions (as of July 2026)                                 ║
 * ║   ──────────────────────────────                                 ║
 * ║   2026-03  — current date-based version, /crm/objects/2026-03/   ║
 * ║   v3       — legacy numeric paths, still live, what the SDK uses ║
 * ║   New versions ship each March and September, supported 18 mths. ║
 * ║                                                                  ║
 * ║   Docs: https://developers.hubspot.com/docs/api/overview         ║
 * ║                                                                  ║
 * ╚══════════════════════════════════════════════════════════════════╝
 */

import { Client } from "@hubspot/api-client";

// ====================================================================
// CONFIG
// ====================================================================

const ACCESS_TOKEN = process.env.HUBSPOT_ACCESS_TOKEN;
const API_VERSION = process.env.HUBSPOT_API_VERSION ?? "2026-03";
const BASE_URL = "https://api.hubapi.com";

if (!ACCESS_TOKEN) {
  console.error("HUBSPOT_ACCESS_TOKEN is not set. See the setup block above.");
  process.exit(1);
}

// numberOfApiCallRetries makes the SDK retry 5xx and rate-limited calls.
const hubspot = new Client({
  accessToken: ACCESS_TOKEN,
  numberOfApiCallRetries: 3,
});

// ====================================================================
// 1. READ — list contacts
// ====================================================================
// You only get the properties you ASK for. A bare call returns a small
// default set, not the whole record.

async function listContacts() {
  const page = await hubspot.crm.contacts.basicApi.getPage(
    10,                                        // limit
    undefined,                                 // after (paging cursor)
    ["email", "firstname", "lastname", "lifecyclestage"],
  );

  for (const contact of page.results) {
    const p = contact.properties;
    console.log(`${contact.id}  ${p.firstname ?? ""} ${p.lastname ?? ""}  <${p.email ?? "no email"}>`);
  }

  // Cursor-based paging — feed paging.next.after back in as `after`.
  console.log("next cursor:", page.paging?.next?.after ?? "(end of results)");
}

// ====================================================================
// 2. READ — every contact, auto-paginated
// ====================================================================

async function listAllContacts() {
  const all = [];
  let after;

  do {
    const page = await hubspot.crm.contacts.basicApi.getPage(
      100, after, ["email", "firstname", "lastname"],
    );
    all.push(...page.results);
    after = page.paging?.next?.after;
  } while (after);

  console.log(`Fetched ${all.length} contacts.`);
  return all;
}

// ====================================================================
// 3. CREATE and UPDATE
// ====================================================================

async function createContact() {
  const created = await hubspot.crm.contacts.basicApi.create({
    properties: {
      email: `test.${Date.now()}@aiphoenix.com`,
      firstname: "Test",
      lastname: "Contact",
      lifecyclestage: "lead",
    },
  });

  console.log("Created contact", created.id);

  // PATCH semantics — only the properties you send are changed.
  const updated = await hubspot.crm.contacts.basicApi.update(created.id, {
    properties: { lifecyclestage: "marketingqualifiedlead" },
  });

  console.log("Now at stage:", updated.properties.lifecyclestage);
  return created.id;
}

// ====================================================================
// 4. SEARCH
// ====================================================================
// Filters inside a group are AND. Separate groups are OR.
// Search is limited to roughly 4 requests/second and lags writes by a
// few seconds — it is NOT read-your-writes.

async function searchRecentContacts() {
  const thirtyDaysAgo = Date.now() - 30 * 24 * 60 * 60 * 1000;

  const response = await hubspot.crm.contacts.searchApi.doSearch({
    filterGroups: [
      {
        filters: [
          // HubSpot timestamps are Unix MILLISECONDS.
          { propertyName: "createdate", operator: "GTE", value: `${thirtyDaysAgo}` },
        ],
      },
    ],
    sorts: [{ propertyName: "createdate", direction: "DESCENDING" }],
    properties: ["email", "firstname", "createdate"],
    limit: 100,
  });

  console.log(`${response.total} contacts created in the last 30 days.`);
  response.results.forEach((c) => console.log(" -", c.properties.email));
}

// ====================================================================
// 5. BATCH — the single biggest performance lever
// ====================================================================
// Up to 100 records per call, and the whole call counts as ONE request
// against the rate limit. Never loop single creates.

async function batchCreateContacts() {
  const inputs = Array.from({ length: 3 }, (_, i) => ({
    properties: {
      email: `batch.${Date.now()}.${i}@aiphoenix.com`,
      firstname: "Batch",
      lastname: `Contact ${i}`,
    },
  }));

  const response = await hubspot.crm.contacts.batchApi.create({ inputs });

  // A batch can PARTIALLY succeed (HTTP 207). Check the body, not just
  // the status code.
  console.log("status:", response.status);
  if (response.errors?.length) {
    console.warn(`${response.errors.length} record(s) failed:`);
    response.errors.forEach((e) => console.warn(" -", e.message));
  }
  response.results.forEach((r) => console.log("created", r.id));
}

// ====================================================================
// 6. ASSOCIATIONS
// ====================================================================
// Typed links between records. Not properties — their own API.

async function associateContactWithCompany(contactId, companyId) {
  await hubspot.crm.associations.v4.basicApi.create(
    "companies", companyId,
    "contacts", contactId,
    [{ associationCategory: "HUBSPOT_DEFINED", associationTypeId: 2 }], // company → contact
  );

  const associated = await hubspot.crm.associations.v4.basicApi.getPage(
    "contact", contactId, "company",
  );

  console.log("Associated companies:", associated.results.map((r) => r.toObjectId));
}

// ====================================================================
// 7. RAW FETCH — the date-versioned endpoints
// ====================================================================
// The SDK is built around the legacy /v3/ paths. To use /2026-03/ today,
// call it directly. Keep the version in config — never build it from the
// current date; "2026-03" is a literal version string.

async function hubspotFetch(path, options = {}) {
  const response = await fetch(`${BASE_URL}${path}`, {
    ...options,
    headers: {
      Authorization: `Bearer ${ACCESS_TOKEN}`,
      "Content-Type": "application/json",
      ...options.headers,
    },
  });

  if (!response.ok) {
    const body = await response.text();
    const error = new Error(`HubSpot ${response.status}: ${body}`);
    error.status = response.status;
    error.headers = response.headers;
    throw error;
  }

  return response.json();
}

async function listContactsDateVersioned() {
  const params = new URLSearchParams({
    limit: "10",
    properties: "email,firstname,lastname",
    archived: "false",
  });

  const data = await hubspotFetch(
    `/crm/objects/${API_VERSION}/contacts?${params}`,
  );

  data.results.forEach((c) => console.log(c.id, c.properties.email));
}

// ====================================================================
// 8. RATE LIMITS — retry with backoff and jitter
// ====================================================================
// Limits: 100 req/10s on Free & Starter, 190 on Pro & Enterprise,
// 250 with the limit-increase add-on. Daily 250k / 625k / 1M.
// Exceeding one returns 429 with a policyName saying which.

async function withRetry(fn, attempts = 5) {
  for (let i = 0; i < attempts; i++) {
    try {
      return await fn();
    } catch (err) {
      const status = err?.status ?? err?.code ?? err?.response?.status;

      // Don't retry genuine client errors — a 400 will always be a 400.
      if (status !== 429 && (status === undefined || status < 500)) throw err;
      if (i === attempts - 1) throw err;

      // Jitter matters: without it, a fleet of workers retries in lockstep
      // and immediately re-trips the limit.
      const delay = 2 ** i * 1000 + Math.random() * 300;
      console.warn(`${status} — retrying in ${Math.round(delay)}ms (attempt ${i + 1}/${attempts})`);
      await new Promise((r) => setTimeout(r, delay));
    }
  }
}

async function rateLimitAwareCall() {
  const data = await withRetry(() =>
    hubspotFetch(`/crm/objects/${API_VERSION}/contacts?limit=1`),
  );
  console.log("OK —", data.results.length, "record(s)");
}

// ====================================================================
// 9. INSPECT PROPERTIES
// ====================================================================
// The API uses INTERNAL property names, not the labels in the UI.
// "First Name" in the UI is "firstname" here. Run this when a write
// silently does nothing — usually the property name is wrong.

async function listContactProperties() {
  const response = await hubspot.crm.properties.coreApi.getAll("contacts");

  response.results
    .filter((p) => !p.hidden)
    .slice(0, 25)
    .forEach((p) => console.log(`${p.name.padEnd(32)} ${p.label}  (${p.type})`));

  console.log(`\n${response.results.length} properties in total.`);
}

// ====================================================================
// 10. LEADS — pipeline stages, and creating one against a contact
// ====================================================================
// The `leads` object is separate from contacts and deals. The contact is
// the person; the lead is the work item a rep moves through a pipeline.
// One contact can have several leads over time.
//
// Two rules: stage IDs are per-portal and opaque, so read them rather
// than hard-coding them; and `leads` is permission-gated more tightly
// than contacts or deals — a 403 here is usually the key's scopes or the
// authorising seat, not a wrong path.

async function listLeadPipelineStages() {
  const data = await hubspotFetch("/crm/v3/pipelines/leads");

  for (const pipeline of data.results) {
    console.log(`\n${pipeline.label}  (${pipeline.id})`);
    [...pipeline.stages]
      .sort((a, b) => a.displayOrder - b.displayOrder)
      .forEach((s) => console.log(`  ${String(s.id).padEnd(24)} ${s.label}`));
  }
}

async function createLeadForContact(contactId, stageId) {
  // Association type IDs are not guessable and differ per pair of object
  // types. Look yours up instead of copying a number out of a blog post.
  const labels = await hubspotFetch("/crm/v4/associations/leads/contacts/labels");
  const typeId = labels.results[0].typeId;

  const lead = await hubspotFetch(`/crm/objects/${API_VERSION}/leads`, {
    method: "POST",
    body: JSON.stringify({
      properties: {
        hs_lead_name: "Website enquiry",
        hs_pipeline_stage: stageId,   // from listLeadPipelineStages()
        hs_lead_label: "WARM",        // HOT | WARM | COLD
      },
      associations: [
        {
          to: { id: contactId },
          types: [{ associationCategory: "HUBSPOT_DEFINED", associationTypeId: typeId }],
        },
      ],
    }),
  });

  console.log("Created lead", lead.id, "for contact", contactId);
}

// ====================================================================
// 11. WEBHOOK RECEIVER (Express) — reference only
// ====================================================================
/*
  npm install express

  import express from "express";
  import crypto from "node:crypto";

  const app = express();
  // Signature validation needs the RAW body, not the parsed object.
  app.use(express.raw({ type: "application/json" }));

  app.post("/hubspot/webhook", (req, res) => {
    // 1. Validate the signature BEFORE trusting anything in the body.
    const signature = req.get("X-HubSpot-Signature-v3");
    const timestamp = req.get("X-HubSpot-Request-Timestamp");
    const rawBody = req.body.toString("utf8");

    const source = `POST${process.env.WEBHOOK_URL}${rawBody}${timestamp}`;
    const expected = crypto
      .createHmac("sha256", process.env.HUBSPOT_CLIENT_SECRET)
      .update(source)
      .digest("base64");

    if (signature !== expected) return res.sendStatus(401);

    // 2. Respond FAST — well under 5 seconds. Slow endpoints get
    //    throttled and eventually unsubscribed.
    res.sendStatus(200);

    // 3. Then do the work. Events arrive as an ARRAY, delivery is
    //    at-least-once and unordered, so handlers must be idempotent.
    const events = JSON.parse(rawBody);
    for (const event of events) {
      queue.push(event);
    }
  });

  app.listen(3000, () => console.log("Webhook receiver on port 3000"));

  Note: webhooks require a project-based app. A service key cannot
  subscribe to them.
*/

// ====================================================================
// MAIN — Uncomment the example you want to run
// ====================================================================
async function main() {
  console.log("=".repeat(60));
  console.log("  AI Phoenix — HubSpot SDK Template (JS)  v1.0.0");
  console.log("  Last Updated: 30 July 2026");
  console.log("=".repeat(60));
  console.log();

  // Uncomment ONE of these to test:

  await listContacts();
  // await listAllContacts();
  // await createContact();
  // await searchRecentContacts();
  // await batchCreateContacts();
  // await associateContactWithCompany("CONTACT_ID", "COMPANY_ID");
  // await listContactsDateVersioned();
  // await rateLimitAwareCall();
  // await listContactProperties();
  // await listLeadPipelineStages();
  // await createLeadForContact("CONTACT_ID", "STAGE_ID");
}

main().catch((err) => {
  console.error("Failed:", err.message);
  process.exit(1);
});
