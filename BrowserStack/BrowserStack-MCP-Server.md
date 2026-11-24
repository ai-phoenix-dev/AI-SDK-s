# 🧪 BrowserStack MCP Server

> **🏢 AI Phoenix** — Internal Reference Documentation
> Prepared by the AI Phoenix team · 28 October 2026

*How to connect Claude — and Claude Code — to BrowserStack's real-device and testing cloud, what the MCP server can actually do, and what it needs from your account. Companion to the [BrowserStack Overview](./Overview.md).*

---

## 📑 Table of Contents

- [🧭 What It Is](#-what-it-is)
- [☁️ Remote vs Local — Pick One](#️-remote-vs-local--pick-one)
- [⚙️ Setup](#️-setup)
- [🗂️ How the Tools Are Organised](#️-how-the-tools-are-organised)
- [🧰 Tool Reference by Product](#-tool-reference-by-product)
- [💬 Example Prompts](#-example-prompts)
- [🔑 Licences and Requirements](#-licences-and-requirements)
- [🧩 The MCP Server vs the BrowserStack SDK](#-the-mcp-server-vs-the-browserstack-sdk)
- [🛡️ Security, Privacy and Telemetry](#️-security-privacy-and-telemetry)
- [⚠️ Known Issues and Inconsistencies](#️-known-issues-and-inconsistencies)
- [📚 Sources](#-sources)

---

## 🧭 What It Is

The **BrowserStack MCP Server** is BrowserStack's official MCP server. It connects an AI assistant — Claude, Cursor, Copilot, Codex and others — to BrowserStack's testing cloud, so you can plan, run, debug and fix tests in plain English instead of switching to the BrowserStack dashboard.

| | |
|---|---|
| **Maintainer** | BrowserStack (`browserstack` GitHub org) |
| **Repo** | [`browserstack/mcp-server`](https://github.com/browserstack/mcp-server) — AGPL-3.0, ~155 stars, very active (9 releases 16–28 Oct 2026) |
| **npm package** | `@browserstack/mcp-server` — **v2.4.1** (28 Oct 2026) |
| **Hosted endpoint** | `https://mcp.browserstack.com/mcp` (Streamable HTTP, OAuth) |
| **MCP Registry** | `io.github.browserstack/mcp-server` |
| **Claude** | Listed in the Claude connector marketplace as *Anthropic verified*, "Plan, run, debug, and fix tests across web and mobile" |

What it covers, at a glance:

- **Manual testing** — open a real browser or real phone session for a human to drive (Live, App Live)
- **Automated testing** — wire up the BrowserStack SDK and run Selenium, Playwright, Cypress, Appium, Espresso or XCUITest suites on the cloud (Automate, App Automate)
- **Agent-driven devices** — let the AI itself click, type and screenshot on a real browser or phone (Device Control, new in v2.4.0)
- **Test Management** — projects, folders, test cases, runs, plans, results, Jira links
- **Debugging** — failure logs, AI root-cause analysis, self-healed selectors, flaky-test trends
- **Accessibility** — WCAG scans, including localhost and pages behind a login
- **Visual testing** — Percy snapshots and AI change summaries
- **Load testing** — run, compare and analyse load tests

---

## ☁️ Remote vs Local — Pick One

There are two ways to run the server, and the choice decides which tools you get.

| | **Remote (hosted)** | **Local (npx)** |
|---|---|---|
| **Endpoint** | `https://mcp.browserstack.com/mcp` | Process started on your machine with `npx -y @browserstack/mcp-server@latest` |
| **Transport** | Streamable HTTP — "fully stateless" | stdio |
| **Auth** | **OAuth** sign-in — no keys in config | `BROWSERSTACK_USERNAME` + `BROWSERSTACK_ACCESS_KEY` env vars |
| **Install effort** | Paste a URL, sign in | Needs Node (22 LTS recommended) |
| **Localhost / private URLs** | ❌ No Local Testing — can't reach localhost, VPNs or firewalled apps | ✅ Starts a BrowserStack Local tunnel automatically |
| **Local-file tools** | ❌ Not available (uploads, Percy file edits, PRD uploads) | ✅ Available |
| **Latency** | "Can be slightly higher" | Lower |

> 💡 **Rule of thumb:** use **remote** for Test Management, reporting, debugging and accessibility scans of public sites — it's the easy, credential-free option. Use **local** when you need to test **localhost**, upload an app build or PRD from disk, or have the agent edit Percy snapshot commands into your test files.

> ⚠️ **Local server side effect:** before starting its tunnel, the local server **kills any running BrowserStackLocal process** on your machine (`taskkill` on Windows). If you already run your own tunnel, set `USE_OWN_LOCAL_BINARY_PROCESS=true`.

> 💡 **Mental model from the MCP course:** the remote server is the "stateless Streamable HTTP" deployment described in the [MCP Starterpack](../Anthropic/Claude%20MCP%20Starterpack.md#transports-streamable-http) — built for scale behind a load balancer, which is why anything needing your local machine has to run locally over stdio.

---

## ⚙️ Setup

### Connector type by platform

How you add BrowserStack depends on the assistant:

| Platform | Connector type | How you add it |
|---|---|---|
| **Claude** (claude.ai / Desktop) | **Native connector** | Pick BrowserStack from the connector directory and sign in. No URL needed |
| **ChatGPT** | **Native connector** | Pick BrowserStack from ChatGPT's connectors and sign in. No URL needed |
| **Microsoft Copilot** | **First-party MCP connector**, added manually | Add a new MCP connector yourself and paste the URL `https://mcp.browserstack.com/mcp`, then sign in with OAuth |

> 💡 All three connect to the **same hosted remote server**, so you get the same remote-only limits on each (no localhost, no local-file tools). The only difference is whether the platform lists BrowserStack for you or you enter the URL yourself.

### Remote — Claude Code

```bash
claude mcp add --scope user --transport http browserstack https://mcp.browserstack.com/mcp
```

Then run `/mcp` in a Claude Code session and complete the BrowserStack sign-in.

### Remote — Claude Desktop / claude.ai

**Settings → Connectors → Add custom connector**, URL `https://mcp.browserstack.com/mcp`, then **Connect**. Or install it from the [Claude connector marketplace](https://claude.com/marketplace/connectors/mcp-browserstack-com).

On **Team and Enterprise** plans, an Owner adds it once under **Organization settings → Connectors**; each member then connects with their own BrowserStack login.

### Remote — other clients

| Client | Command / config |
|---|---|
| VS Code / Copilot | `code --add-mcp '{"name":"browserstack","type":"http","url":"https://mcp.browserstack.com/mcp"}'` |
| Cursor | `~/.cursor/mcp.json` → `"browserstack": { "url": "https://mcp.browserstack.com/mcp" }` under `mcpServers`, then sign in from Settings → MCP |
| Codex | `codex mcp add browserstack --url https://mcp.browserstack.com/mcp` then `codex mcp login browserstack` |
| Gemini CLI | `gemini mcp add --scope user --transport http browserstack https://mcp.browserstack.com/mcp` then `/mcp auth browserstack` |

### Local — Claude Code

Get your username and access key from [Account → Profile](https://www.browserstack.com/accounts/profile/details), then:

```bash
claude mcp add --scope user browserstack \
  -e BROWSERSTACK_USERNAME=YOUR_USERNAME \
  -e BROWSERSTACK_ACCESS_KEY=YOUR_ACCESS_KEY \
  -- npx -y @browserstack/mcp-server@latest
```

Use `--scope project` to write it to the project's `.mcp.json` instead — but then **don't commit real credentials**.

### Local — Claude Desktop

Settings → Developer → Edit Config, then add to `claude_desktop_config.json` (the same JSON works for Cursor's `~/.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "browserstack": {
      "command": "npx",
      "args": ["-y", "@browserstack/mcp-server@latest"],
      "env": {
        "BROWSERSTACK_USERNAME": "YOUR_USERNAME",
        "BROWSERSTACK_ACCESS_KEY": "YOUR_ACCESS_KEY"
      }
    }
  }
}
```

Quit Claude Desktop fully and reopen it. BrowserStack then appears under **+ → Connectors** in a chat.

> ⚠️ VS Code's `mcp.json`, JetBrains and Visual Studio use a top-level **`servers`** key (with `"type": "stdio"`), not `mcpServers`.

### Local environment variables

| Variable | Purpose |
|---|---|
| `BROWSERSTACK_USERNAME`, `BROWSERSTACK_ACCESS_KEY` | **Required.** Account credentials |
| `MCP_UPLOAD_BASE_DIR` | **Required for upload tools** (app builds, PRDs, screenshots). Uploads are restricted to this folder |
| `USE_OWN_LOCAL_BINARY_PROCESS=true` | Reuse a BrowserStack Local tunnel you started yourself, instead of the server killing and spawning one |
| `BROWSERSTACK_LOCAL_OPTION_<KEY>` | Pass tunnel options through, e.g. `..._PROXYHOST`, `..._PROXYPORT`, `..._FORCELOCAL`, `..._VERBOSE` |

> 💡 **Lazy setup:** the README suggests pasting this into your agent and letting it do the work: *"Add the BrowserStack MCP server to this agent, following the setup guide at https://www.browserstack.com/docs/browserstack-mcp-server/get-started/remote-mcp-server and using the server URL https://mcp.browserstack.com/mcp. Once it is added, start the BrowserStack sign-in flow so I can log in."*

---

## 🗂️ How the Tools Are Organised

The server exposes **500+ operations**, far too many to load into a model's context as individual tools. So it uses two tiers:

| Tier | Naming | How it's called |
|---|---|---|
| **Direct tools** | `camelCase` (e.g. `createTestCase`) | Registered with your client and called by name, like any MCP tool |
| **Catalog capabilities** | `snake_case` (e.g. `create_shared_step`) | Not registered individually — found and run through the **core tools** |

The **five core tools** are the gateway to the catalog:

| Tool | Does |
|---|---|
| `listProducts` | Lists the products in the catalog |
| `describeEntity` | Explains an entity (e.g. `test_run`) — ID format, parents, related capabilities |
| `searchCapability` | Finds capabilities matching a plain-language request (filter by `product`, `entity`, `mode: read/write`) |
| `describeCapability` | Returns the full contract for one capability |
| `invokeCapability` | Runs it and returns the product's response unchanged |

So a typical catalog flow is **`searchCapability` → `describeCapability` → `invokeCapability`**. The agent does this itself; you just ask in plain English.

**Write safety is built in:**

- **Deletes are not exposed at all.**
- **Every write is refused on the first attempt.** The agent must show you the change, then re-call with `user_permission: "granted"` and a `change_summary`.

> 💡 This "search, describe, invoke" pattern is a good design to borrow for any MCP server with a huge API surface. It keeps the tool list the model sees small while still exposing everything.

---

## 🧰 Tool Reference by Product

Each product area needs the matching **BrowserStack licence** (see [Licences](#-licences-and-requirements)). Tools marked 💻 only work on the **local** server.

### Live — manual browser testing

| Tool | Does |
|---|---|
| `runBrowserLiveSession` | Opens a real desktop or mobile browser session **for a human to drive** — the agent can't operate it. Params: `platformType`, `desiredURL`, `desiredOS` (`Windows`, `OS X`, `android`, `ios`), `desiredOSVersion` (`latest`/`oldest` accepted; macOS uses names like `Sequoia`), `desiredBrowser` (`chrome`, `firefox`, `safari`, `edge`, `ie`), optional `desiredBrowserVersion`, `desiredDevice` |

Localhost URLs need the local server.

### App Live — manual mobile app testing

| Tool | Does |
|---|---|
| `runAppLiveSession` 💻 | Opens a real phone with your app installed **for a human to drive**. Params: `desiredPhone` (e.g. `iPhone 12 Pro` — the tool tells the agent to *ask* you, not assume), `desiredPlatformVersion`, `desiredPlatform` (`android`/`ios`), `appPath` (.apk/.ipa inside `MCP_UPLOAD_BASE_DIR`) |

### Device Control — agent-driven devices (new in v2.4.0)

Catalog-only, reached through `invokeCapability`. Unlike Live and App Live, **the agent drives these itself**:

- **`devicecontrol`** (34 capabilities) — a real desktop or mobile browser: `create_session`, `navigate_to`, `find_element(s)`, `click_element`, `send_keys`, `take_screenshot`, `execute_script`, `get_cookies`, `delete_session`…
- **`mobiledevicecontrol`** (54 capabilities) — a real Android or iOS app: `create_session`, `upload_app_build`, `perform_actions`, `scroll_gesture`, `set_geo_location`, `simulate_biometric`, `inject_camera_image`, `push_file`/`pull_file`, `launch_app`…

### Automate — web test automation

| Tool | Does |
|---|---|
| `setupBrowserStackAutomateTests` | Returns step-by-step instructions to integrate the **BrowserStack SDK** into your web test project and run it on the cloud. Takes the detected language, framework and target `devices[]`; `accessibility: true` adds a11y checks. Frameworks: Selenium, Playwright, Cypress, Puppeteer, WebdriverIO |
| `listSessions` | Sessions with status, OS, browser, device, and video/dashboard URLs |
| `fetchAutomationScreenshots` | Screenshots from a session |

### App Automate — mobile test automation

| Tool | Does |
|---|---|
| `setupBrowserStackAppAutomateTests` | SDK setup instructions for Appium projects (`accessibility: true` adds WCAG checks) |
| `runAppTestsOnBrowserStack` 💻 | Uploads .apk/.ipa builds and runs Espresso or XCUITest suites |
| `takeAppScreenshot` 💻 | Launches the app on a device and screenshots it |
| `listTestIds` | Tests in a build with status and session ID |

### Test Reporting & Analytics — debugging failures

| Tool | Does |
|---|---|
| `getFailureLogs` | Error logs for Automate / App Automate sessions |
| `getBuildId`, `listBuildId` | Look up a build ID (yours, or the latest across all users) |
| `fetchBuildInsights` | Build details plus quality-gate results |
| `fetchRCA` | AI root-cause analysis for a failed test — **suggests fixes, never applies them** |

Plus ~250 catalog capabilities, including AI failure summaries (`get_build_ai_failure_summary`, `trigger_bulk_test_rca`), self-healing (`list_self_healing_verdicts`, `create_self_healing_pr` — opens a PR with accepted locator fixes), quality gates, flakiness trends and dashboards.

### AI Agents

Require **AI preferences to be switched on** in your BrowserStack account.

| Tool | Does |
|---|---|
| `fetchSelfHealedSelectors` | Selectors BrowserStack's AI healed during a run, to fix flaky DOM-change failures |
| `prepareSelfHealingPlan` | Bundles locator fixes with your test source as an edit plan **for your LLM to apply** — it doesn't edit files itself |
| `uploadProductRequirementFile` 💻 | Uploads a PRD, PDF or screenshot and returns a file mapping ID |
| `createTestCasesFromFile` 💻 | Bulk-generates test cases from that upload |
| `createLCASteps` | Generates Low Code Automation steps from a manual test case |
| `fetchPercyChanges`, `percyVisualTestIntegrationAgent` | Percy visual-review and integration agents (see Percy) |

### Ask AI (alpha)

| Tool | Does |
|---|---|
| `askBrowserStackAI` | Hand BrowserStack's own AI a multi-step task in plain language across Test Management, Test Reporting & Analytics, or Accessibility. Writes pause for confirmation; deletes are refused. **Alpha, limited availability** — the account must be enrolled, or it returns an entitlement error |

### Test Management

| Tool | Does |
|---|---|
| `createProjectOrFolder` | Creates a project and/or folders; returns the folder ID, project ID and dashboard link |
| `listFolders` | Folders with ID, name, and test-case / sub-folder counts |
| `createTestCase` | Adds a manual test case under a project or folder |
| `updateTestCase` | Updates any subset of fields on an existing test case |
| `listTestCases` | A project's test cases, optionally scoped to a folder |
| `listTestCaseTemplates` | Test-case templates with their numeric `template_id` |
| `uploadProductRequirementFile` 💻 | Uploads a PRD, PDF or screenshot (also listed under AI Agents) |
| `createTestCasesFromFile` 💻 | Bulk-generates test cases from that upload (also listed under AI Agents) |
| `createLCASteps` | Low Code Automation steps from a manual test case (also listed under AI Agents) |
| `createTestRun` | Creates a test run for selected test cases |
| `updateTestRun` | Renames a run, changes its state and/or adds test cases |
| `listTestRuns` | Test runs, filterable by date, assignee and state |
| `addTestResult` | Records passed / failed / blocked / skipped for a case in a run |
| `listTestPlans` | Test plans (`TP-*`) in a project |
| `getTestPlan` | One test plan by its `TP-*` ID |
| `listSubTestPlans` | Sub-test plans under a parent `TP-*` plan |
| `getSubTestPlan` | One sub-test plan (`STP-*`) with its metadata and linked runs |

Plus ~200 catalog capabilities: bulk edit/move/copy, test-case history and restore, duplicate detection, shared steps, datasets, custom fields, exploratory sessions, **Jira linking**, and scheduled reports.

### Accessibility

| Tool | Does |
|---|---|
| `startAccessibilityScan` | Scans a URL and returns a CSV report. Choose WCAG 2.0–2.2 at A/AA/AAA, or RGAA 4.1; toggle best-practice, needs-review, advanced and experimental rules |
| `createAccessibilityAuthConfig`, `getAccessibilityAuthConfig` | Form or basic auth, to scan pages behind a login |
| `fetchAccessibilityIssues` | Paginated issues from a scan, an Automate or App Accessibility build, or a Workflow Analyzer report |

Plus catalog capabilities for listing builds, projects, scans and reports.

### Percy — visual testing

| Tool | Does |
|---|---|
| `addPercySnapshotCommands` 💻 | Adds Percy snapshot calls to your test files |
| `listTestFiles` 💻 | Finds test files to instrument |
| `runPercyScan` 💻 | Runs a Percy build |
| `expandPercyVisualTesting` | Extends Percy coverage to more files |
| `fetchPercyChanges` | AI summary of visual changes between the latest two builds |
| `managePercyBuildApproval` | Approve or reject a build, with a note |
| `percyVisualTestIntegrationAgent` | Integrates Percy into a new project and demonstrates change detection |

### Load Testing

| Group | Tool | Does |
|---|---|---|
| **Projects and tests** | `listLoadTestProjects` | Your load-testing projects, or one found by name |
| | `listLoadTests` | Tests in a project, filtered by type, framework or tag |
| | `searchLoadTests` | Finds a test by name across all projects |
| | `getLoadTest` | A test's full configuration |
| | `createLoadTest` | Creates an API, Browser or Hybrid test from a sample or your own script |
| | `updateLoadTest` | Changes a test's name, tags, SLAs, script or settings |
| **Running** | `estimateLoadTestRunCost` | Estimates the VU-hours a run will use, before you start it |
| | `startLoadTestRun` | Starts a run (override virtual users, duration, locations); returns run ID, estimated cost and report link |
| | `getLoadTestRunStatus` | Live status and progress of a run |
| | `listActiveLoadTestRuns` | Runs executing right now |
| | `stopLoadTestRun` | Stops a running or queued run |
| **Results** | `listLoadTestRuns` | Past runs of one test |
| | `listProjectLoadTestRuns` | All runs in a project |
| | `getLoadTestRunReport` | Full run metrics: KPIs, SLA results, transactions, errors |
| | `getLoadTestInsightSummary` | AI Insights: summary, root cause, recommendations |
| | `getLoadTestMetricsManifest` | The metrics available for a test |
| | `compareLoadTestRuns` | Compares two runs of the same test |
| | `getLoadTestHistoricalTrends` | Metric trends for one test over recent runs |
| | `getLoadTestProjectTrends` | Metric trends across a project |
| **Account** | `getLoadTestQuota` | Included, used and remaining VU-hours, plus the parallel-run limit |
| | `getLoadTestPlatformStatus` | Whether Load Testing is currently available |


- Needs server **v2.2.0+** and is a **phased rollout** — ask your account team for access.
- API (JMeter, k6, Gatling, Locust), browser (Playwright, Selenium, WebdriverIO, Nightwatch) and hybrid tests. Browser virtual users cost **10×** API ones.
- Names are from BrowserStack's Load Testing docs page. The repo README says Load Testing goes "through the core tools", so depending on your version these may show up as catalog capabilities you reach with `invokeCapability`, not as tools listed by name.
- **Not possible via MCP:** deleting tests or runs, scheduling runs, comparing more than two runs.

### Feedback

`submitFeedback` reports a blocker, tool error or missing capability straight to BrowserStack.

---

## 💬 Example Prompts

From the README — useful for demos and onboarding:

| Prompt | Uses |
|---|---|
| *"Open my website hosted on localhost:3001 on Edge"* | Live (local server) |
| *"Open my app on an iPhone 15 Pro Max"* | App Live |
| *"Set up my test suite to run on BrowserStack infra"* | Automate SDK setup |
| *"My App Automate tests have failed, can you help me fix the new failures?"* | Failure logs + RCA |
| *"Help fix flaky tests in my test script with BrowserStack AI self-healing"* | Self-healed selectors |
| *"Scan & help fix accessibility issues for my website running locally on localhost:3000"* | Accessibility (local server) |
| *"Create a new Test Management project named My Demo Project with two sub-folders — Login & Checkout"* | Test Management |
| *"With BrowserStack AI, create relevant test cases for my PRD located at …"* | Test case generator (local server) |
| *"Run checkout-api for 5 minutes with 100 virtual users"* | Load Testing |

---

## 🔑 Licences and Requirements

- **The MCP server is free; the products aren't.** Every tool set needs the matching BrowserStack product licence — Live, App Live, Automate, App Automate, Test Management, Test Reporting & Analytics, Accessibility, Percy, or Load Testing. Without it, the tools return entitlement errors. BrowserStack's docs say to contact support to enable one.
- **AI agents** also need *AI preferences* switched on in the account; **`askBrowserStackAI`** needs alpha enrolment.
- **Open-source projects** can apply for a free plan (<https://www.browserstack.com/open-source>).
- **Parallels:** each cloud session uses one of your plan's parallel slots.
- **Node:** README says Node **22+** (22 LTS recommended); `package.json` allows ≥ 20.9.0, and the server prints a warning below 22. Use 22.
- **Not published:** separate MCP pricing, rate limits, or free-trial terms.

---

## 🧩 The MCP Server vs the BrowserStack SDK

These are easy to conflate — they're different things:

| | **BrowserStack MCP Server** | **BrowserStack SDK** |
|---|---|---|
| **What** | MCP server that lets an AI assistant drive BrowserStack | Per-language test-framework plugin that runs **your existing tests** on BrowserStack |
| **Packages** | `@browserstack/mcp-server` | `browserstack-node-sdk` (Node), `browserstack-java-sdk` (Java), plus Python and others |
| **Config** | MCP client config + credentials or OAuth | `browserstack.yml` in your test project |
| **Used by** | Claude, Cursor, Copilot… | Your test runner / CI |

**How they connect:** the MCP tools `setupBrowserStackAutomateTests` and `setupBrowserStackAppAutomateTests` generate the instructions to install and configure the BrowserStack SDK in your project. The SDK then runs the tests on the cloud.

> 💡 There's no separate "BrowserStack MCP SDK". The server itself is built on the official MCP TypeScript SDK (`@modelcontextprotocol/sdk`), which has nothing to do with the BrowserStack SDK.

---

## 🛡️ Security, Privacy and Telemetry

**What BrowserStack states (FAQ):**

- The server can only do what your BrowserStack account already permits. Deletes aren't exposed, and writes need explicit approval.
- Prompts you type into your AI assistant aren't logged or accessed; MCP tool calls are logged with minimal details (user ID, group ID, timestamp) in an encrypted database.
- Customer data isn't used for training. TLS 1.2+, SOC 2 Type II, and remote browsers are wiped after each session.

**What the source code also shows:**

- **Telemetry** goes to `api.browserstack.com/sdk/v1/event`: tool name, server version, client name, Node version, success/error. The capability registry also sends the agent-written **search query** and **change summary** text. It redacts recognisable PII, but the code comment admits it "cannot strip a person's name". Keep personal data out of prompts that trigger catalog writes.
- **Prompt-injection defence:** external content (logs, RCA output, scanned HTML, uploaded files) is wrapped in nonce-delimited `«UNTRUSTED …»` blocks before it reaches the model.
- **Upload guard:** uploads must sit inside `MCP_UPLOAD_BASE_DIR` (resolved with realpath — the same traversal-safe pattern as the [MCP Roots demo fix](../Anthropic/MCP%20Examples/roots/)). Hidden paths like `~/.ssh` and `.env` are blocked.

**Our checklist:**

1. **Prefer remote + OAuth** where you don't need localhost — no long-lived keys in config files.
2. **Access keys don't expire by default.** Store them in env vars or a secret manager, never in a committed `.mcp.json`, and rotate them if one leaks.
3. **The connected account is the blast radius.** Use a test account with only the licences you need, not an admin's.
4. **Read the change summary before granting a write.** The approval step only helps if someone actually reads it.

---

## ⚠️ Known Issues and Inconsistencies

- **`accessibilityExpert`** — release v2.2.7 says it was removed, yet the source on `main`, `TOOLS.md` and the Claude listing still show it, and the docs omit it. Treat it as being phased out.
- **v1.x → v2.x broke tool contracts** (issue #476, "22 changes found"). Saved workflows from 1.x may need updating.
- **Tool lists disagree between sources** — the docs site, `TOOLS.md` and the Claude listing ("37 tools") differ, and remote vs local expose different sets. Trust what your client actually lists.
- **Windows + Cline** — open issue #69 reports it not working.
- The README warns the server "supports a subset of the MCP spec" and that results can be non-deterministic because they depend on the client's LLM.
- **Moves fast:** 9 releases in under two weeks in October 2026. Pin a version (`@browserstack/mcp-server@2.4.1`) instead of `@latest` if you need stable behaviour in CI or a demo.

---

## 📚 Sources

- [BrowserStack MCP Server — GitHub](https://github.com/browserstack/mcp-server) — README, `docs/TOOLS.md`, source, [releases](https://github.com/browserstack/mcp-server/releases)
- [`@browserstack/mcp-server` on npm](https://www.npmjs.com/package/@browserstack/mcp-server)
- [BrowserStack MCP Server docs — overview](https://www.browserstack.com/docs/browserstack-mcp-server/overview)
- [Tools reference](https://www.browserstack.com/docs/browserstack-mcp-server/tools) — with per-product subpages
- [Remote MCP server setup](https://www.browserstack.com/docs/browserstack-mcp-server/get-started/remote-mcp-server)
- [Local MCP server setup](https://www.browserstack.com/docs/browserstack-mcp-server/get-started/local-mcp)
- [FAQs](https://www.browserstack.com/docs/browserstack-mcp-server/faqs) — security and data handling
- [Claude connector listing](https://claude.com/marketplace/connectors/mcp-browserstack-com)
- [MCP Registry entry](https://registry.modelcontextprotocol.io/v0/servers?search=browserstack)

---

*Last updated: 28 October 2026 (server v2.4.1). The tool list changes almost weekly — run `/mcp` in Claude Code to see what your connection actually offers today.*
