# Lab: Google Gemini Account Setup and API Key Generation

<img src="../logo.png" style="width:120px; float:right; margin:0 0 12px 12px;" alt="AI Phoenix logo"/>

| | |
|---|---|
| **Organisation** | AI Phoenix Ltd |
| **Author** | AI Phoenix Learning Team |
| **Last updated** | 3 June 2026 |
| **Estimated time** | 20 minutes |

---

## Table of Contents

1. [Introduction](#introduction)
2. [Important Notes](#important-notes)
3. [Learning Objectives](#learning-objectives)
4. [Task 1 — Access Google AI Studio](#task-1--access-google-ai-studio)
5. [Task 2 — Create Your First API Key](#task-2--create-your-first-api-key)
6. [Understanding Rate Limits and Pricing](#understanding-rate-limits-and-pricing)
7. [Understanding Tokens](#understanding-tokens)
8. [Paid Tier Pricing](#paid-tier-pricing-optional)
9. [Important Reminders](#important-reminders)

---

## Introduction

In this lab you'll learn how to access Google AI Studio, set up a project, and generate a Google Gemini API key for programmatic access to Google's flagship generative AI models.

> **Important:** Access to Google Gemini API key generation might not be available in all geographies or countries. Terms and conditions and token costs may also vary by geography or country.

---

## Important Notes

The Gemini API operates on a **freemium model** with a generous free tier:

- No payment method or upfront cost is required.
- The free tier is sufficient for completing this lab.
- A Google account is all you need to get started.
- An optional paid tier is available if higher rate limits are required.
- Generative AI technology is rapidly evolving — use these instructions as guidance for exploring the platform, as screens and processes will change over time.

---

## Learning Objectives

After completing this lab you should be able to:

- Access Google AI Studio with your Google account.
- Create or select a Google Cloud project.
- Generate and manage Gemini API keys.
- Understand API usage limits and pricing tiers.
- Test your API key with a sample request.

---

## Task 1 — Access Google AI Studio

> **Note:** Google AI Studio is separate from the Gemini chatbot interface. You must access Google AI Studio to generate API keys for programmatic access.

### Step 1: Navigate to Google AI Studio

> **Important:** Generative AI platforms are rapidly evolving. The images and processes documented here were current at the time of lab creation. Screens and processes will likely vary as Google enhances its API key offering. Use these instructions as high-level guidance and follow the updated processes Google provides to obtain your API key.

1. Visit [Google AI Studio](https://aistudio.google.com). If the link does not open in a new tab automatically, right-click and use your browser's option to open it in a new tab or window.
2. You'll see the Google AI Studio homepage with the Gemini logo and a call-to-action to get started.

### Step 2: Sign in with your Google account

Click **Sign in** or **Get started** in the top-right corner. You can sign in using:

- An existing Google/Gmail account
- A Google Workspace account
- A new Google account if needed

### Step 3A: [Optional] Accept the Terms of Service

On your first visit to Google AI Studio you may be prompted to accept the Terms of Service. This step is not visible to all users — your experience may vary based on your location.

1. Review the Generative AI Prohibited Use Policy.
2. Review the Terms of Service.
3. Select the checkbox to accept the Terms of Service.
4. (Optional) Select the checkbox to receive updates about Google AI.
5. Click **Continue**.

### Step 3B: [Optional] Select "Build with the Gemini API key"

If prompted, select **Get API key** to proceed to the API key management page.

### Step 4: Access the dashboard

After accepting the terms you'll be taken to the Google AI Studio dashboard.

### Step 5: Open the API Keys page

In the left sidebar (at the bottom), select **Get API key** (key icon).

Alternatively, navigate directly to: `https://aistudio.google.com/app/apikey`

---

## Task 2 — Create Your First API Key

### Step 6: Initiate API key creation

1. Click the **Create API key** button.
2. A dialog will appear with two options:
   - **Create API key in new project** *(recommended for beginners)*
   - **Create API key in existing project**

### Step 7: Choose a project option

**Option A — Create API key in new project (Recommended)**

The simplest option for first-time users:

1. Select **Create API key in new project**.
2. Name the project (a default name such as `generativelanguage-...` is provided).
3. Click **Create API key**.

**Option B — Create API key in existing project**

If you already have Google Cloud projects:

1. Select **Create API key in existing project**.
2. Choose your project from the dropdown list.
3. Click **Create API key**.

### Step 8: Copy and save your API key

> **Critical step** — complete this before closing the dialog.

1. Your API key will appear in a dialog box or list immediately after creation.
2. Click the **Copy** button to copy the key to your clipboard.
3. Store it securely in one of the following locations:
   - Password manager *(recommended)*
   - Secure notes application
   - Environment variables file *(for development)*
4. Click **Done** to close the dialog.

**Important notes:**

- Unlike some platforms, you *can* view your Gemini API key again later in Google AI Studio.
- It is still best practice to save it immediately.
- Never expose this key in client-side code or public repositories.

**Security best practices:**

| Practice | Detail |
|---|---|
| Never commit to version control | Do not include API keys in Git, GitHub, or any public repo |
| Use environment variables | Store keys as `GEMINI_API_KEY` or equivalent in your shell profile or `.env` file |
| Never share publicly | Treat the key like a password |
| Separate keys per project | Limits blast radius if a key is compromised |
| Regenerate if compromised | Rotate immediately via the API Keys page |

---

## Understanding Rate Limits and Pricing

> Google's rate limits and pricing vary by geography and country. The free tier benefits listed below may not be available in all locations.

### Free tier benefits

The Gemini API provides a generous free tier with **no payment method required**.

**Free tier rate limits (as of October 2025):**

| Model | RPM | TPM | RPD |
|---|---|---|---|
| **Gemini 2.5 Flash** *(most popular)* | 15 | 1,000,000 | 1,500 |
| **Gemini 2.5 Pro** *(advanced)* | 5 | 200,000 | 50 |
| **Gemini 2.5 Flash-Lite** *(lightweight)* | 15 | 4,000,000 | 1,500 |

*RPM = requests per minute · TPM = tokens per minute · RPD = requests per day*

---

## Understanding Tokens

Tokens are the units of text the model processes and are counted for both input (your prompt) and output (the model's response):

| Rule of thumb | Value |
|---|---|
| 1 token ≈ | 4 characters (including spaces) |
| 1 token ≈ | 0.75 words |
| "Hello, how are you?" ≈ | 6 tokens |

Both **input** (your prompt) and **output** (the model's response) count toward your token usage.

---

## Paid Tier Pricing (Optional)

If you need higher rate limits, you can enable billing on your Google Cloud project.

**Gemini 2.5 Flash** *(recommended for most applications)*

- Input: $0.10 per 1M tokens
- Output: $0.40 per 1M tokens
- Rate limit: 2,000 RPM, 4M TPM

**Gemini 2.5 Pro** *(advanced reasoning)*

| Context | Input | Output |
|---|---|---|
| ≤ 200K tokens | $1.25 per 1M | $10 per 1M |
| > 200K tokens | $2.50 per 1M | $15 per 1M |

**Gemini 2.5 Flash-Lite** *(high-volume, cost-effective)*

- Input: $0.02 per 1M tokens
- Output: $0.10 per 1M tokens

**Cost comparison example** — processing 100,000 words (≈ 133,000 tokens) with Gemini 2.5 Flash:

| Cost item | Amount |
|---|---|
| Input (133K tokens) | $0.013 |
| Output (50K tokens generated) | $0.020 |
| **Total** | **~$0.033** |

> **Tip:** Start with Gemini 2.5 Flash for the best balance of cost and performance. Use Flash-Lite for high-volume, simple tasks, and Pro only for complex reasoning tasks.

---

## Important Reminders

| Topic | Detail |
|---|---|
| **API vs Gemini Chat** | The Gemini API is separate from the Gemini web chat interface. You need separate accounts/keys if you want to use both services. |
| **Free tier** | Generous and suitable for development, testing, and small-scale applications. No payment method required. |
| **Security** | Treat your API key like a password. Never expose it in client-side code or public repositories. |
| **Rate limits** | Monitor your usage to stay within free tier limits. Limits reset daily. |
| **Data usage (free tier)** | Your prompts and responses may be used to improve Google's products. |
| **Data usage (paid tier)** | Your data is **not** used for model improvement. |

### Model selection guide

| Model | Best for |
|---|---|
| **Flash** | General use — fast, affordable, capable |
| **Pro** | Complex reasoning, mathematics, and coding |
| **Flash-Lite** | High-volume, simple tasks |
