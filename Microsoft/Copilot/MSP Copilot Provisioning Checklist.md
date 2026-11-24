# MSP Provisioning Checklist

## Microsoft 365 Copilot analytics access

**Internal reference | Dixon AI Ltd**

This is our standing ask for any engagement where we need to read a client's Copilot usage data and their environment is managed by an MSP. Work through it in order. Parts A and B happen before you contact the MSP, Part C is the ask itself.

---

## Part A: Establish with the client first

Don't approach the MSP until you have these. An MSP will not action a request they can't trace back to their customer's authority, and going in without it costs you a round trip.

**1. The correct tenant ID.** Get it from the client, not from an existing config file. Consenting in the wrong tenant produces a working integration that reads the wrong organisation's data.

**2. Who holds Global Administrator.** Often it's the MSP, sometimes the client retains it, occasionally it's split. This determines who can actually grant consent.

**3. Named authorisation for identifiable reporting.** If we need to see who is and isn't using Copilot, we need identifiable user data, and someone at the client has to sign that off by name. Record who and when. The MSP will ask, and enabling it is a logged event in the Purview audit log.

**4. Jurisdictional footprint.** If the client has employees in Germany, the Netherlands, or France, works council consultation may apply to usage monitoring. Establish this early. It can add weeks, and it's much worse to discover it after we've built something.

**5. Data processing agreement.** We're a processor the moment client user data reaches our systems. Confirm the DPA is signed and that our stated purpose covers what we're actually going to do.

**6. What Copilot licensing exists.** Full Microsoft 365 Copilot seats and unlicensed Copilot Chat use produce data in entirely different reports. Ask which they have, and how many. This changes what we can promise.

---

## Part B: Decide the integration shape

**App registration location.** Register a multi-tenant app in the Dixon AI tenant and have each client consent to it. This is reusable across engagements and keeps configuration in our control. Creating a single-tenant app inside each client tenant works, but it leaves the registration under MSP control and you'll be back asking for changes every time.

**Credential type.** A certificate is preferable to a client secret. Secrets are capped at 24 months and expire silently, usually at the least convenient moment. Whichever you use, put the expiry date in the shared calendar the day you create it.

---

## Part C: The ask to the MSP

Send this as a numbered list. Be specific about the app and the permission type, because ambiguity here is what causes most of the failures in Part E.

### 1. Application permissions

On the app registration, configured as **Application** permissions, not Delegated:

| Permission | What it gives us |
|---|---|
| `Organization.Read.All` | Tenant profile, needed for the initial handshake |
| `Reports.Read.All` | All Microsoft 365 usage reports, including Copilot usage |
| `User.Read.All` | Resolving user IDs to names, and licence assignment detail |
| `ReportSettings.Read.All` | Lets us verify the concealment setting ourselves |

The last one is optional, but it's worth asking for. Without it you're emailing the MSP every time you need to check whether a setting changed.

### 2. Admin consent

Ask them to grant tenant-wide admin consent. Requires Global Administrator or Privileged Role Administrator. Adding permissions without granting consent is the single most common failure, and the portal looks almost identical either way.

Direct consent URL, which is one click for whoever holds the role:

```
https://login.microsoftonline.com/{tenant-id}/adminconsent?client_id={our-app-id}
```

Worth saying explicitly in the email: **admin consent is not elevated access for us.** It authorises one named application to read specific things, it's fully auditable, and they can revoke it from Enterprise applications at any time. MSPs often push back because they've read the request as a demand for privileged credentials.

### 3. Report name concealment

Ask them to disable it: Settings, then Org Settings, then Services, then Reports, then uncheck "Conceal user, group, and site names in all reports".

With this left on, every user row returns as a GUID and we can't tell adopters from non-adopters. Name the client contact who authorised it. It's a Global Admin action, it applies to Graph and Power BI as well as the admin centre, and it can take a few hours to propagate.

### 4. Confirm the tenant

Ask them to confirm the tenant ID the app is being consented in. Cheap to ask, expensive to get wrong.

---

## Part D: What we explicitly do not need

State this in the email. It closes off a conversation that otherwise eats days.

**No Entra directory roles.** Not Global Reader, not Reports Reader, not Global Administrator. We authenticate app-only with no signed-in user, so directory roles are never evaluated. Assigning one changes nothing about our token.

**No delegated permissions.** They produce a token with no `roles` claim, which fails identically to having no permissions at all.

**No standing admin account for our team.** If an MSP offers one, decline it. We don't want it, and refusing makes the rest of the conversation easier.

---

## Part E: Verification protocol

Run this yourself before telling the client we're live. Don't rely on the MSP confirming they've done it.

**Step 1. Request a token.**

```
printf 'Secret: '; read -s SECRET; echo
```

```
curl -s -X POST "https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token" -d "grant_type=client_credentials" -d "client_id={app-id}" -d "client_secret=$SECRET" -d "scope=https://graph.microsoft.com/.default"
```

Run `unset SECRET` afterwards.

**Step 2. Decode the token** at jwt.ms and check the `roles` claim lists every permission you asked for. This is the definitive test. If `roles` is absent or short, consent hasn't been granted properly.

Ignore the `wids` claim. Every service principal carries a default Directory Readers entry that grants nothing.

**Step 3. Test a directory call** against `/organization`. This fails first if `Organization.Read.All` is missing.

**Step 4. Test a reports call** and confirm rows come back.

**Step 5. Check one user row** shows a real UPN rather than a GUID. If it's a GUID, concealment is still on or hasn't propagated yet.

---

## Part F: Failure modes and what they look like

| Symptom | Cause | Fix |
|---|---|---|
| Token issued, no `roles` claim | Consent not granted, or permissions added as Delegated | Grant admin consent, check permission type |
| `Insufficient privileges` on every call | Same as above | As above |
| 400 at the token endpoint with `AADSTS7000222` | Client secret expired | Rotate the secret |
| 400 with `AADSTS7000215` | Wrong secret value, often the secret ID pasted instead | Re-copy the value |
| 400 with `AADSTS700016` | No service principal in that tenant, consent never granted there | Grant consent in the correct tenant |
| 400 on scope | Individual scopes passed instead of `.default` | Client credentials only accepts `.default` |
| Data returns, but all GUIDs | Concealment still enabled | Disable it, then wait a few hours |
| Worked before, stopped | Secret expired, or new permissions added without re-consent | Consent doesn't extend automatically to new permissions |
| Data returns, but it's the wrong organisation | Consented in our tenant rather than the client's | Check the `tid` claim in the token |

---

## Part G: What the data actually gives us

Set expectations with the client at proposal stage, not after provisioning. Copilot reporting is thinner than people assume.

**Available:**

- Copilot usage per user: last activity date per app, active user counts
- Copilot Chat usage: prompt counts, but only for users without a Copilot licence
- Copilot readiness: which users are technically eligible
- Agent usage and Copilot Credits: only where metered pay-as-you-go billing is configured

**Not available:**

- Token consumption per user. Microsoft 365 Copilot is licensed per seat, not metered, so there's no token API. If a client asks for token usage, they usually mean adoption intensity, and prompt counts are the closest honest answer.
- Prompt content, without a separate permission and a separate conversation. `AiEnterpriseInteraction.Read.All` returns actual prompts and responses. Treat that as its own authorisation exercise with a DPIA, not an add-on to this checklist.

Most of what a client wants from "help us improve our AI usage" is answerable from metadata alone. Who has stalled, which apps are untouched, where training would land. Push for that scope first. It's faster to provision, easier for an MSP to approve, and it avoids a privacy conversation you don't need to have yet.

---

## Quick reference: the email

Everything above condenses to five lines. Everything else is context.

1. Configure `Organization.Read.All`, `Reports.Read.All`, `User.Read.All` and `ReportSettings.Read.All` as Application permissions on app `{app-id}`.
2. Grant tenant-wide admin consent.
3. Disable report name concealment, authorised by `{client contact}`.
4. Confirm the tenant ID.
5. No directory role assignment is required.

---

*Dixon AI Ltd | People. Education. Change.*
