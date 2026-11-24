# Google Cloud Setup Guide — AI Operations Dashboard

## Purpose

This document covers the complete setup process for connecting a Google Workspace + Gemini organisation to the DixonAI AI Operations dashboard. It was written from a live setup performed on DixonAI's own account (August 2026) and includes every gotcha encountered.

Use this as a step-by-step checklist when onboarding a new client.

---

## Prerequisites

Before starting, confirm with the client:

- They have a **Google Workspace** plan (Business Starter/Standard/Plus or Enterprise)
- They have **Gemini enabled** on their Workspace (check admin.google.com → Generative AI → Gemini reports)
- You have access to a **Workspace admin account** (or the client performs the admin console steps themselves)
- The client knows their **billing owner** for Google Cloud (needed to link billing)

---

## What you'll set up

| Component | Purpose | Auth method |
|---|---|---|
| GCP Project | Houses all API credentials and billing | Google account |
| Gemini API key | Call Gemini models, get per-request usage metadata | API key (AIza...) |
| Cloud Monitoring API | Query usage metrics over time (request count, latency, sizes) | gcloud ADC or service account |
| Admin SDK Directory API | List all Workspace users programmatically | gcloud ADC or service account + delegation |
| Admin SDK Reports API | Per-user usage reports (storage, Gemini adoption) | gcloud ADC or service account + delegation |
| Cloud Billing API | Project billing status and spend | gcloud ADC or service account |

---

## Step 1: Create a GCP project

1. Go to `console.cloud.google.com`
2. Click the project dropdown → **New Project**
3. Name: `{client-name}-ai-ops` (e.g. `dixonai-ai-ops`)
4. Set the organisation to the client's Google Workspace org if available
5. Click **Create**
6. Note the **Project ID** (may differ from the name)

**DixonAI reference:** Project `dixonai-ai-ops`, ID `dixonai-ai-ops`, number `158716132015`

---

## Step 2: Enable required APIs

In the Cloud Console, go to **APIs & Services → Library** and enable each of these:

| API to search for | Service name | Purpose |
|---|---|---|
| Generative Language API | `generativelanguage.googleapis.com` | Gemini model calls |
| Cloud Monitoring API | `monitoring.googleapis.com` | Usage metrics over time |
| Admin SDK API | `admin.googleapis.com` | User directory + reports |
| Cloud Billing API | `cloudbilling.googleapis.com` | Billing status |

**Alternative (CLI):**
```bash
gcloud services enable generativelanguage.googleapis.com --project={project-id}
gcloud services enable monitoring.googleapis.com --project={project-id}
gcloud services enable admin.googleapis.com --project={project-id}
gcloud services enable cloudbilling.googleapis.com --project={project-id}
```

**Gotcha:** The CLI may prompt for a password. If it loops or fails, do it through the browser console instead.

---

## Step 3: Link billing

1. In Cloud Console → **Billing**
2. Link the project to an active billing account
3. If no billing account exists, create one (requires a payment method)
4. Set a **budget alert** at a low threshold ($10-25) for testing

**Gotcha:** If the client's previous billing accounts are all closed, they'll see "No active billing accounts." They need to reopen an existing one or create a new one.

---

## Step 4: Create a Gemini API key

**Do NOT use Cloud Console → Credentials for this.** The Gemini API requires a service-account-bound key in the Cloud Console, which is unnecessarily complex.

Instead:

1. Go to `aistudio.google.com`
2. Sign in with the client's Google Workspace account
3. Click **Get API key** in the left sidebar
4. Click **Create API key**
5. Select the project you just created from the dropdown
6. Copy the key (starts with `AIza...`)

**Gotcha:** The project may appear under its project number rather than its name in AI Studio's dropdown. Match by number if the name doesn't show.

**Gotcha:** If the model name returns a 404, the model has been deprecated. Current models as of August 2026: `gemini-3.6-flash` (newest GA), `gemini-3.5-flash`, `gemini-3.5-flash-lite`.

**Quick test:**
```python
import requests
key = "AIza..."
resp = requests.post(
    f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent?key={key}",
    json={"contents": [{"parts": [{"text": "Say hello"}]}]}
)
print(resp.json().get("usageMetadata", {}))
```

Expected response includes: `promptTokenCount`, `candidatesTokenCount`, `thoughtsTokenCount`, `totalTokenCount`, `promptTokensDetails`, `serviceTier`.

---

## Step 5: Set up authentication for Cloud APIs

The Gemini API key only works for model calls. Cloud Monitoring, Admin SDK, and Billing APIs require OAuth2 credentials.

### Option A: gcloud CLI (for testing/development)

**Install gcloud CLI** if not already installed: `cloud.google.com/sdk/docs/install`

**Authenticate with all required scopes:**
```bash
gcloud auth application-default login --project={project-id} --scopes="openid,https://www.googleapis.com/auth/userinfo.email,https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/admin.directory.user.readonly,https://www.googleapis.com/auth/admin.reports.usage.readonly,https://www.googleapis.com/auth/admin.reports.audit.readonly"
```

**Set the quota project** (required for Admin SDK):
```bash
gcloud auth application-default set-quota-project {project-id}
```

This saves credentials to `~/.config/gcloud/application_default_credentials.json` (Linux/Mac) or `%APPDATA%\gcloud\application_default_credentials.json` (Windows).

**Gotcha: "This app is blocked" error.** The client's Workspace security settings may block the gcloud CLI from requesting admin scopes. Fix:

1. Go to `admin.google.com` → **Security → Access and data control → API controls**
2. Click **Configure new app**
3. Select **OAuth App Name or Client ID**
4. Paste the Google Cloud SDK client ID:
   ```
   764086051850-6qr4p6gpi6hn506pt8ejuq83di341hur.apps.googleusercontent.com
   ```
5. Search → select **Google Auth Library** (Verified, 500+ orgs)
6. Set access to **Trusted**
7. Save and retry the auth command

**Gotcha: "requires a quota project" error on Admin SDK calls.** Even after authentication, Admin SDK may reject calls if no quota project is set. Fix: run `gcloud auth application-default set-quota-project {project-id}` AND include the header `x-goog-user-project: {project-id}` in API requests.

### Option B: Service account (for production)

For Lambda or automated systems:

1. Cloud Console → **IAM & Admin → Service Accounts** → Create
2. Name: `{client}-dashboard`
3. Grant roles: **Monitoring Viewer**, **Service Usage Consumer**
4. Create a JSON key (if org policy allows) or use Workload Identity Federation

**For Admin SDK access (domain-wide delegation):**

1. On the service account, check **Enable domain-wide delegation**
2. Note the **Client ID** (numeric)
3. In `admin.google.com` → **Security → Access and data control → API controls → Domain-wide delegation**
4. Add the client ID with scopes:
   - `https://www.googleapis.com/auth/admin.directory.user.readonly`
   - `https://www.googleapis.com/auth/admin.reports.usage.readonly`
   - `https://www.googleapis.com/auth/admin.reports.audit.readonly`
5. The service account impersonates the admin user (e.g. `admin@client.com`)

**Gotcha: "Service account key creation is disabled" org policy.** Some Google orgs enforce `iam.disableServiceAccountKeyCreation`. In this case, use Workload Identity Federation instead of downloading a JSON key. For AWS Lambda, this means federating the Lambda execution role to Google via OIDC — the same pattern as OpenAI and Anthropic WIF.

---

## Step 6: Verify everything works

Run the probe scripts in order:

### 6a. Gemini API (API key)
```bash
python google_full_probe.py
```
**Expected:** 50 models listed, test calls succeed with usageMetadata, response headers show `X-Gemini-Service-Tier`.

### 6b. Cloud APIs (service account / ADC)
```bash
python google_service_probe.py
```
**Expected sections and what they confirm:**

| Section | Expected result | If it fails |
|---|---|---|
| 1. Project info | Project name, ID, org, lifecycle | Enable Cloud Resource Manager API |
| 2. Enabled APIs | List of 25+ APIs | — |
| 3. Metric descriptors | 19 serviceruntime metrics | Enable Monitoring API |
| 4. Request counts | Data from test calls | Wait 5 min after test calls |
| 5. All metrics | Request count, latency, sizes = DATA | Error/backend/quota = may need more traffic |
| 8. User directory | All users with names, admin, suspended | Enable Admin SDK + trust app + set quota project |
| 9. Usage reports | Per-user records | Use date 5+ days ago (reports lag) |
| 11. Billing info | billingEnabled: True | Enable Billing API |

---

## Data available after setup

### Via Gemini API key (per-request, real-time)

| Field | Type | Notes |
|---|---|---|
| `promptTokenCount` | int | Input tokens |
| `candidatesTokenCount` | int | Output tokens |
| `thoughtsTokenCount` | int | Reasoning tokens (90% of total on Flash). Not present on Flash-Lite. |
| `totalTokenCount` | int | Includes thinking — NOT simply input + output |
| `promptTokensDetails` | array | Per-modality: TEXT, IMAGE, AUDIO, VIDEO |
| `serviceTier` | string | standard / priority / batch |

**Critical:** Thinking tokens can be 10x the visible input+output. Dashboard MUST display these separately.

### Via Cloud Monitoring (time-series, aggregated)

| Metric | What it measures |
|---|---|
| `api/request_count` | Number of API calls (labels: response_code, protocol) |
| `api/request_latencies` | End-to-end latency distribution |
| `api/request_latencies_backend` | Backend processing time |
| `api/request_latencies_overhead` | Overhead time |
| `api/request_sizes` | Request payload sizes |
| `api/response_sizes` | Response payload sizes |
| `mcp/request_count` | MCP tool call counts (unique to Google) |
| `mcp/request_durations` | MCP tool call durations |
| `quota/*` | Rate limit usage, limits, exceeded flags |

### Via Admin SDK Directory (user management)

| Field | Type | Notes |
|---|---|---|
| `primaryEmail` | string | Join key for cross-platform identity |
| `name.fullName` | string | Display name |
| `isAdmin` | bool | Workspace admin status |
| `suspended` | bool | Account suspended |
| `lastLoginTime` | ISO timestamp | Last activity |
| `creationTime` | ISO timestamp | Account creation |

### Via Admin SDK Reports (per-user usage)

| Available data | Granularity |
|---|---|
| Account storage usage | Per user, per day |
| Gemini adoption level | Categorical (Zero/Low/Medium/High) — same as CSV export |
| Per-app breakdown | Gmail, Docs, Meet, etc. — categorical |

**Note:** Gemini-specific parameters in the Reports API need to be discovered per Workspace version. The CSV export from `admin.google.com → Generative AI → Gemini reports` remains the most reliable source for per-user Gemini adoption data until the exact API parameter names are confirmed.

---

## Environment variables

Add to the project's `.env` file:

```dotenv
# Google — Gemini API
GEMINI_API_KEY=AIza...

# Google — project
GOOGLE_PROJECT_ID={client}-ai-ops

# Google — service account (production only)
# Either a path to the JSON keyfile:
GOOGLE_APPLICATION_CREDENTIALS=./service-account-key.json
# Or use Workload Identity Federation (preferred, no stored key)
```

---

## Cost model

Google's cost structure is different from OpenAI and Anthropic:

| Component | Pricing model | How to track |
|---|---|---|
| Workspace seats | Flat rate per user per month (same regardless of Gemini usage) | Seat count × plan price |
| Gemini API calls | Per token (varies by model and token type) | Cloud Monitoring + per-request usageMetadata |
| Thinking tokens | May be billed at reduced rate — verify current pricing | `thoughtsTokenCount` in usageMetadata |
| Cloud Monitoring API | Free for most read queries | — |
| Admin SDK API | Free | — |

---

## Troubleshooting checklist

| Symptom | Cause | Fix |
|---|---|---|
| Gemini API 404 | Model name deprecated | Use current model: `gemini-3.6-flash` or `gemini-3.5-flash` |
| Gemini API "service account required" | Tried creating API key in Cloud Console Credentials | Use AI Studio (`aistudio.google.com`) instead |
| Cloud Monitoring 401 | Using API key instead of OAuth | Use gcloud ADC or service account |
| Admin SDK 403 "quota project" | Quota project not set | Run `gcloud auth application-default set-quota-project` + add `x-goog-user-project` header |
| Admin SDK 403 "app is blocked" | Workspace security blocks gcloud | Trust Google Auth Library in admin.google.com → API controls |
| Admin SDK "insufficient scopes" | ADC doesn't include admin scopes | Re-run `gcloud auth application-default login` with full scope list |
| Reports API 400 "date not available" | Reports lag 3-5 days | Use a date at least 5 days ago |
| Service account key creation disabled | Org policy `iam.disableServiceAccountKeyCreation` | Use Workload Identity Federation |
| Cloud Monitoring empty | No API traffic yet | Make test calls first, wait 5 min |

---

## Security notes

- **API keys** (`AIza...`) can call Gemini models but cannot access admin data. Lower risk.
- **gcloud ADC credentials** inherit the logged-in user's permissions. For testing only — do not use in production.
- **Service account JSON keys** are long-lived credentials. Store securely, rotate regularly, prefer WIF.
- **Domain-wide delegation** is powerful — the service account can impersonate any user in the domain. Scope it tightly.
- Add all credential files to `.gitignore`.
- For production Lambda deployment, use **Workload Identity Federation** (AWS IAM role → Google OIDC) to eliminate stored credentials entirely.

---

## Cross-platform comparison

| Capability | OpenAI | Anthropic | Google |
|---|---|---|---|
| Admin key type | `sk-admin-...` | `sk-ant-admin01-...` | Service account + IAM roles (no admin key concept) |
| Usage data lag | 48 hours (ChatGPT) | ~5 minutes | ~5 minutes (Cloud Monitoring) |
| Per-request tokens | Not from admin API | Not from admin API | Yes — `usageMetadata` on every call |
| Thinking token visibility | Not exposed | Not exposed | Yes — `thoughtsTokenCount` |
| Per-request latency | Not available | Not available | Yes — `Server-Timing` header + Cloud Monitoring |
| User directory API | API org only (not ChatGPT seats) | Org members only | Full Workspace directory (all users) |
| MCP metrics | Not available | Not available | Yes — `mcp/request_count` and `mcp/request_durations` |
| Setup complexity | Low (paste a key) | Low (paste a key) | Medium (project + APIs + scopes + trust) |

---

*Document created 2026-08-05 from live DixonAI setup. Review and update model names and API endpoints before each client onboarding — Google deprecates models frequently.*
