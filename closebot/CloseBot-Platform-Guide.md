# 🧭 CloseBot Platform Guide

> **🏢 AI Phoenix Ltd** — Internal Reference Documentation
> Prepared by the AI Phoenix team · 29 June 2026
> Last updated: 29 June 2026

*A hands-on walkthrough of the CloseBot V2 **no-code platform** — the dashboard, personas, job flows and objective builder used to create AI booking bots without writing code. This is the companion to the developer-facing [CloseBot Starterpack](./CloseBot-Starterpack.md), which covers the REST API. Note: CloseBot is a third-party product, not an Anthropic or AI Phoenix service. Verify details against the official docs at https://docs.closebot.com — the UI evolves quickly and some features noted below were marked "coming soon" at the time of writing.*

---

## Table of Contents

- [🧭 CloseBot Platform Guide](#-closebot-platform-guide)
  - [Table of Contents](#table-of-contents)
  - [🤖 What CloseBot Is (in plain terms)](#-what-closebot-is-in-plain-terms)
  - [🆚 Why CloseBot Alongside Your CRM](#-why-closebot-alongside-your-crm)
  - [🖥️ The Dashboard & Navigation](#️-the-dashboard--navigation)
  - [🔌 Connecting a Source (CRM)](#-connecting-a-source-crm)
  - [🎭 Personas: the Bot's Personality](#-personas-the-bots-personality)
  - [⚙️ Bot-Level Settings](#️-bot-level-settings)
  - [🛡️ Detection, Tags & Bot Hand-off](#️-detection-tags--bot-hand-off)
  - [🧩 Job Flows: the Conversation Builder](#-job-flows-the-conversation-builder)
  - [🎯 Objectives Explained](#-objectives-explained)
  - [🔀 Branches & Switches](#-branches--switches)
  - [🏷️ Integrations & Actions](#️-integrations--actions)
  - [📚 Knowledge Storage (RAG)](#-knowledge-storage-rag)
  - [🔁 Smart Follow-ups](#-smart-follow-ups)
  - [🧪 Testing & Publishing](#-testing--publishing)
  - [👜 A Worked Example: Tennis Club Booking Bot](#-a-worked-example-tennis-club-booking-bot)
  - [💡 Build Tips & Gotchas](#-build-tips--gotchas)
  - [🗺️ How the UI Maps to the API](#️-how-the-ui-maps-to-the-api)
  - [🧠 The Main Idea](#-the-main-idea)

---

## 🤖 What CloseBot Is (in plain terms)

CloseBot V2 is an **AI-powered conversation builder** that qualifies leads, books appointments, and updates your CRM automatically — "a virtual assistant that never sleeps, but way more advanced." It is widely regarded in the GoHighLevel community as a leading AI booking bot (the platform reports **over 50,000 appointments booked** to date) and works across channels: SMS, web chat widget, WhatsApp, Facebook Messenger, Instagram, GMB and email.

The thing that sets it apart from older bot builders is its **multi-objective** model and a **drag-and-drop** canvas: rather than one giant prompt, you give the bot a series of small objectives to work through, and it fills CRM custom fields as it goes — naturally, in a back-and-forth conversation rather than a rigid "What is your name? What is your email?" script.

---

## 🆚 Why CloseBot Alongside Your CRM

CloseBot is the **front end of the conversation**; your CRM handles the **back end**. You use it *with* a CRM (GoHighLevel, HubSpot, etc.), not instead of one.

If you already use GoHighLevel, why not just use its native automations? Because:

| GoHighLevel automations | CloseBot |
|---|---|
| Powerful but **rigid** — great for form logic and static, deterministic automations | **Conversational** — handles back-and-forth, asks follow-up questions, adapts in real time |
| Fires triggers; doesn't "talk" | Feels like a natural human conversation |
| A vague answer ("I'm not sure yet") may **stop the automation** or fire the **wrong trigger** | Can dig deeper or re-route the lead automatically, reducing drop-offs |

The honest summary: GoHighLevel is excellent at structured, rule-based work; CloseBot adds the smart, human-feeling conversation layer on top.

---

## 🖥️ The Dashboard & Navigation

A new account opens on a compact dashboard. The top-left navigation has these areas:

| Area | Purpose |
|---|---|
| **Dashboard** | Overall stats — responses sent, contacts engaged, meetings booked, credit/billing usage, and (on paid plans) daily metrics. Deliberately short and focused. |
| **Agents** | Two parts: **Personas** (the bot's personality) and **Job Flows** (the conversation workflows). |
| **Sources** | Where you link bots to your CRM (GoHighLevel sub-account, HubSpot, webhook). |
| **Users** | Team/user management. |
| **Knowledge / Library** | Knowledge storage — uploaded text, files and web-scrapes the bot can reference. |
| **Conversations** | The live and historical conversations the bot has had across channels. |

> The dashboard shows **credits used, responses, follow-ups and appointments set**, plus benchmark indicators — a quick health read rather than a deep analytics suite.

---

## 🔌 Connecting a Source (CRM)

A **source** is the CRM connection your bot reads from and writes to. Under **Sources → Add new source** you can choose:

- **GoHighLevel sub-account** (connect a specific connected sub-account) — the primary, fully supported option
- **HubSpot** *(coming soon at time of writing)*
- **Webhook** *(coming soon at time of writing)*

**To connect a GoHighLevel sub-account:** choose *Sub-account → Connect → Next*, sign in to GoHighLevel (easiest if you're already logged into GHL in the same browser), install the CloseBot app to your GHL account, then pick which sub-account to attach. When done, the source status reads **Connected**.

> 💡 The moment you connect, CloseBot **automatically installs its tags** into the GoHighLevel sub-account — you don't need to import a snapshot. These tags drive detection and bot on/off behaviour (see below).

---

## 🎭 Personas: the Bot's Personality

A **persona** is the personality/attitude your bot is trained on when responding. You can build several personas and attach different ones to different job flows so each bot sounds like a different brand.

Accounts come with a persona **pre-populated**, and you add more via the **+** button. Creating one walks through:

1. **Name & description** — a title so you know each bot's purpose (e.g. "Ben's Tennis Club Assistant").
2. **How to respond** — a starter prompt is pre-populated so you don't face a blank page. Edit it to taste.
3. **Tone** — pick voice words such as *concise, relaxed, friendly, professional*.
4. **Advanced settings:**
   - **Response delay** — `0` = immediate; raise it (e.g. 30 s) to feel more human.
   - **Frequency of AI typos** — how often the bot makes (and then corrects) spelling mistakes to seem human. Keep at **0%** for professional contexts (e.g. a doctor's office); nudge up for relaxed brands. 100% is never wise.
5. **AI provider** — choose what powers the bot.

> The system prompt area is for the **personality and a little key business context** (~1500 characters) — *why* the conversation is happening and a few important business facts. It is **not** where you dump all your business data; that belongs in **Knowledge Storage**. Things like "don't overuse the person's name," "never reveal it's a bot," or "never mention pricing" go in the *how to respond* section.

---

## ⚙️ Bot-Level Settings

When you modify a bot you also get general settings, including:

- **AI provider / model choice** — use CloseBot-bundled credits (OpenAI **or** Anthropic) with no key of your own, **or** bring your own OpenAI / Anthropic API key (cheaper). The prompting is identical either way. *(Anthropic = Claude; for Claude-specific guidance see the [Claude API Starterpack](../Anthropic/Claude-API-Starterpack.md).)*
- **Leave conversation as unread**
- **Multi-objective handling**
- **Conversation rescheduling**
- **Always aware**
- **Bot off on manual reply** *(see next section)*
- Bot **name/label**, active hours/usage windows, **response delay**, and **AI typo frequency**.

---

## 🛡️ Detection, Tags & Bot Hand-off

A standout feature is **Bot off on manual reply**: if a human jumps into a conversation from GoHighLevel and replies, CloseBot is smart enough to **shut the AI off automatically (via a tag)**, so the bot doesn't keep talking over the human. You can toggle this off if you'd rather it stay on.

CloseBot also ships **detection options** that set tags automatically when it spots a situation:

- Contact is becoming **aggressive**
- Contact is **saying goodbye**
- Contact is a **spammer / phishing**
- Contact is **likely another bot**
- Contact has **reached the end of the objectives**

You can add **custom scenarios** too, and decide whether each detection should turn the bot off. All the driving tags are installed into GoHighLevel automatically on connection.

---

## 🧩 Job Flows: the Conversation Builder

A **job flow** is the workflow your bot runs — conceptually like a GoHighLevel workflow, but far more advanced and conversational. Create one with the **+** button under Agents → Job Flows:

1. **Name** it (e.g. "Tennis Club Slot Booking").
2. Optionally place it in a **group** (a folder).
3. Choose the **source type** (which CRM it's attached to). ⚠️ **This cannot be changed after creation.**
4. **Filter by tags** *(optional but powerful):* set tags the contact **must have** (green check) and tags they **must not have** (red). Example: only fire if the contact has a `response` tag **and** does **not** have a `handoff` tag.
5. Pick the **channels**: WhatsApp, GMB, Live Chat, SMS, Email, Facebook, Instagram or Custom.
6. Choose a **starting point:**
   - **Start from scratch**
   - **Choose from a template**
   - **Build via AI prompting** *(in repair at time of writing)*
   - **Marketplace** — import other builders' job flows *(coming soon)*

You then land on an **open canvas**. A **Start** element marks the entry point, and the right-hand panel groups draggable actions: **Say something** (objectives), **Branch**, **Delay**, **Integrations**, plus **Other** and **Scenario**. You build by dragging actions onto the canvas and **connecting the dots** between them. You can build objectives out without connecting them yet, then wire the flow together when ready.

---

## 🎯 Objectives Explained

An **objective** is the core "say something" action — a thing you want to **find out from the lead** (or get them to do) before moving on. Each objective has:

| Field | What it does |
|---|---|
| **Output variable** | The CRM custom field this answer fills (last name, full name, email, phone, or any custom field). Leave empty if you haven't created the field yet. |
| **Title** | A label for the objective (e.g. "Active Membership"). |
| **Short description** | The killer feature: instead of writing a long prompt, give a plain instruction (e.g. *"Ask if the client has an active membership or not"*) and the bot is trained to phrase the perfect response itself. |
| **Extra prompt** *(optional)* | Additional steering if you want it. |
| **Max attempts** | How many times the bot will try (e.g. 3) before giving up / moving on. Useful so a booking objective doesn't nag forever. |
| **Sensitivity** | Finer control over how persistently it pursues the objective (advanced). |
| **Skip if field not blank** | If the target field already has a value (e.g. you already have the name), the bot **skips** that question rather than asking redundantly. |

Crucially, objectives run as a **natural conversation**. Asking name → email → service feels organic and back-and-forth, not like a rigid form. The bot also handles deflection: if a lead replies "Why do you need it?" to an email request, it explains ("I need your email to verify your account") and continues.

As the bot completes objectives, it **writes the collected values into GoHighLevel custom fields automatically**, and once it has enough (e.g. name + email) it **creates/saves the contact** in the CRM with no extra steps.

---

## 🔀 Branches & Switches

To make the flow adapt, add a **Branch** or **Switch**:

- Give the switch a **title** (e.g. "Active").
- Toggle **Use AI to power the decision** — the AI reads the conversation to decide which path applies.
- Define **case names** — e.g. *"has an active membership"* vs *"does not have an active membership"* — each with a short description, optionally referencing a custom field (e.g. *"`{{contact.first_name}}` has an active membership"*).

Each case output connects onward to different objectives/actions, so leads are routed by buyer type, answer, service interest or urgency.

---

## 🏷️ Integrations & Actions

From the **Integrations** group on the canvas you can drag in actions such as:

- **Modify Tag** — add/remove a GoHighLevel tag (e.g. tag `active` on one branch, `not active` on the other) so downstream automations and reporting know the lead's state.
- **GoHighLevel Booking** — book an appointment on a calendar. Give it a title and short description (e.g. *"Book a 60-minute tennis slot"*) and **select the calendar**. If the calendar doesn't appear in the dropdown, use the **Calendar ID** instead.

> **Finding a GoHighLevel Calendar ID:** in your GHL sub-account go to **Calendars → Calendar Settings**, and under the desired calendar copy its **ID**, then paste it into the booking action.

Other action types on the canvas include **Delay** (waits) and **Scenario** steps.

---

## 📚 Knowledge Storage (RAG)

Under **Knowledge / Knowledge Storage** you give the bot reference material so it answers accurately about your business, products and services. Three ways to load it:

- **Upload text** — paste a block of text and upload.
- **Upload a file** — an existing document.
- **Web scraper** — enter a website domain and CloseBot scrapes the site's pages into the knowledge base.

Then, when configuring a bot, open **Knowledge** and **select which knowledge source(s)** the bot should draw from (e.g. the "Wise Bear" website scrape). **Always hit Save.** During a conversation an objective can search the knowledge base to confirm whether you offer a requested service before continuing.

---

## 🔁 Smart Follow-ups

Two kinds of follow-up, available on channels that support outbound messaging (SMS, Facebook, email — **not** live chat):

1. **Scheduled follow-ups** — under a job flow's **Follow-ups**, *Enable follow-up → Add follow-up* and set intervals (e.g. follow up after **1 hour**, then again in **2 days**). This replaces having to build separate follow-up sequences inside GoHighLevel workflows.
2. **Smart Follow-up** *(newer)* — if a lead says "follow up with me on 12 December," the AI **automatically queues a follow-up for that date** based on the conversation, with no workflow wiring and no tag juggling.

---

## 🧪 Testing & Publishing

**Publishing:** click **Needs Publishing**. If you haven't attached a persona, an error appears — fix it under **Settings → select persona → Save and close**, then **Publish**.

> ⚠️ On the **free/demo plan you're limited to five actions** per flow, so trim tags/extra steps and ensure all actions are connected before publishing.

**Testing — two ways:**

1. **In-app test session** — click **Test → Start new session** and chat with the bot directly, then go back and modify as needed.
2. **In the real channel** — e.g. drop the GoHighLevel chat widget on a website and message it; CloseBot runs it in the back end. *(Recommended: always test through the actual channel you connected it to.)*

When the bot books an appointment in a test, the booking appears on the connected **GoHighLevel calendar** at the chosen time, confirming the end-to-end loop.

---

## 👜 A Worked Example: Tennis Club Booking Bot

The goal: qualify the lead and get them to book a slot on the tennis club calendar. The published flow:

1. **Start.**
2. **Objective — Active membership:** ask whether they currently have an active membership (output → custom field).
3. **Switch (AI-powered):** "has active membership" vs "does not."
4. **Modify Tag** on each branch: `active` / `not active`.
5. **Objective — First name:** collect the first name (skips if already known).
6. **Objective — Email:** collect the email (handles "Why do you need it?" gracefully).
7. **GoHighLevel Booking:** book a 60-minute tennis slot on the selected calendar.

A sample live run on the chat widget:

> **Lead:** Hi there
> **Bot:** Do you currently have an active membership with us?
> **Lead:** Yes I do
> **Bot:** *(collects first name)* …
> **Lead:** Why do you need it? *(re: email)*
> **Bot:** Good question — I need your email to verify your account.
> **Bot:** Thanks, Benjamin. What time today would you like to book your 60-minute tennis slot? We have availability from 8:00 a.m. to 7:30 p.m. …
> **Lead:** 8:00 a.m.
> **Bot:** Got it. I've reserved the 8 a.m. tennis slot for you. You'll get a confirmation email shortly. …

The booking then shows up automatically on the GoHighLevel calendar — **no code written**. The same pattern fits a dentist taking patient appointments, a gym offering free trials, a coach qualifying leads before a discovery call, or a salon booking services.

---

## 💡 Build Tips & Gotchas

- **Source type is permanent.** You cannot change a job flow's attached CRM after creation — pick correctly up front.
- **Free plan caps you at five actions.** Keep demo flows lean; remove non-essential tags/steps.
- **Always Save** before publishing, and **Save** after selecting a knowledge source.
- **Attach a persona** or publishing fails.
- **Use "skip if not blank"** on objectives to avoid asking for data you already hold.
- **Keep the persona prompt small** — personality + key context only; bulk facts go in Knowledge Storage (the persona field is ~1500 characters).
- **Don't max out AI typos** if you want to look professional; 0% is fine for most B2B.
- **Test through the real channel**, not just the in-app tester, before going live.
- **Tag filtering** (`must have` / `must not have`) is the clean way to stop a flow firing when a human has taken over (e.g. exclude a `handoff` tag).

---

## 🗺️ How the UI Maps to the API

Everything above has a programmatic equivalent in the REST API (see the [CloseBot Starterpack](./CloseBot-Starterpack.md)):

| Platform UI concept | API equivalent |
|---|---|
| Source (connect a CRM) | **Source** endpoints — `POST /source`, list calendars/channels/fields/tags |
| Persona | **Persona** endpoints — create/list/update/delete |
| Job flow / canvas | **Bot** endpoints — create, save, **validate-flow**, publish, node descriptors |
| Objectives / nodes | Bot **steps** & node descriptors (`GET /bot/{id}/steps`) |
| Knowledge Storage | **Library** endpoints — upload, web-scrape, attach to source |
| Smart FAQ | **Smart FAQ** endpoints |
| In-app test session | **Bot Testing** endpoints — create session, send message, listen, rollback |
| Conversations & leads | **Lead** endpoints — list/search, send message, AI toggle, update fields |
| Detection tags / hand-off | Lead **AI toggle** + source **tags** |
| Dashboard stats | **Bot Metrics** endpoints |
| Credits / billing | **Billing** & **Agency usage** endpoints |

---

## 🧠 The Main Idea

CloseBot V2 turns lead qualification and appointment booking into a **no-code, drag-and-drop conversation**. You connect a **source** (your CRM), give the bot a **persona** (personality + a little context), and build a **job flow** out of **objectives** — small, plainly-described goals the AI pursues in natural back-and-forth, filling CRM fields and branching on what it learns. Add **knowledge** for accurate answers, **tags and detection** to route leads and hand off to humans, **booking actions** to seal appointments, and **smart follow-ups** to chase replies — then **test through the real channel and publish**. The result is a bot that books appointments, collects the right information, and updates your CRM automatically, built in minutes rather than weeks.
