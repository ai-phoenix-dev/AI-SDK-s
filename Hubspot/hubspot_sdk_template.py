"""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║   ██████╗ ██╗  ██╗ ██████╗ ███████╗███╗   ██╗██╗██╗  ██╗       ║
║   ██╔══██╗██║  ██║██╔═══██╗██╔════╝████╗  ██║██║╚██╗██╔╝       ║
║   ██████╔╝███████║██║   ██║█████╗  ██╔██╗ ██║██║ ╚███╔╝        ║
║   ██╔═══╝ ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║██║ ██╔██╗        ║
║   ██║     ██║  ██║╚██████╔╝███████╗██║ ╚████║██║██╔╝ ██╗       ║
║   ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝╚═╝  ╚═╝       ║
║                                                                  ║
║   AI Phoenix — HubSpot SDK Template (Python)                     ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   Version:      1.0.0                                            ║
║   Last Updated: 30 July 2026                                     ║
║   Author:       AI Phoenix                                       ║
║   License:      Internal Use                                     ║
║                                                                  ║
║   Description:                                                   ║
║   Reference implementations of the most common HubSpot CRM API   ║
║   calls in Python, using raw httpx against the date-versioned    ║
║   endpoints. SDK equivalents are shown alongside.                ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   Setup                                                          ║
║   ─────                                                          ║
║   1. Install:   pip install httpx                                ║
║                 pip install --pre hubspot-sdk   (optional, beta) ║
║   2. Create a service key in HubSpot:                            ║
║        Development → Keys → Service keys → Create service key    ║
║        Grant only the scopes you need, then Show → Copy.         ║
║   3. Set env variable:                                           ║
║        $env:HUBSPOT_ACCESS_TOKEN = "pat-na1-..."   (PowerShell)  ║
║        export HUBSPOT_ACCESS_TOKEN="pat-na1-..."   (bash)        ║
║                                                                  ║
║   Which Python SDK?                                              ║
║   ─────────────────                                              ║
║   hubspot-sdk         — new, date-versioned, httpx, sync+async,  ║
║                         fully typed. PRE-RELEASE — pin it.       ║
║   hubspot-api-client  — established, v3-shaped, stable. Use for  ║
║                         anything that must not break.            ║
║   This template uses httpx directly so it runs with neither.     ║
║                                                                  ║
║   Docs: https://developers.hubspot.com/docs/api/overview         ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""

import os
import random
import sys
import time
from typing import Any, Iterator

import httpx

# ====================================================================
# CONFIG
# ====================================================================

ACCESS_TOKEN = os.environ.get("HUBSPOT_ACCESS_TOKEN")

# "2026-03" is a LITERAL version string, not today's date. Never build it
# dynamically. Keep it in config so migrating is one variable, not a grep.
API_VERSION = os.environ.get("HUBSPOT_API_VERSION", "2026-03")
BASE_URL = "https://api.hubapi.com"

if not ACCESS_TOKEN:
    print("HUBSPOT_ACCESS_TOKEN is not set. See the setup block above.")
    sys.exit(1)

HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json",
}


def client() -> httpx.Client:
    return httpx.Client(base_url=BASE_URL, headers=HEADERS, timeout=30.0)


# ====================================================================
# 1. READ — list contacts
# ====================================================================
# You only get the properties you ASK for. A bare call returns a small
# default set, not the whole record.

def list_contacts() -> None:
    with client() as http:
        response = http.get(
            f"/crm/objects/{API_VERSION}/contacts",
            params={
                "limit": 10,
                "properties": "email,firstname,lastname,lifecyclestage",
                "archived": "false",
            },
        )
        response.raise_for_status()
        data = response.json()

    for contact in data["results"]:
        props = contact["properties"]
        name = f"{props.get('firstname') or ''} {props.get('lastname') or ''}".strip()
        print(f"{contact['id']}  {name or '(no name)'}  <{props.get('email') or 'no email'}>")

    # Cursor-based paging. There are no offsets.
    cursor = data.get("paging", {}).get("next", {}).get("after")
    print("next cursor:", cursor or "(end of results)")


# ====================================================================
# 2. READ — every contact, auto-paginated
# ====================================================================

def iter_all_contacts(properties: str = "email,firstname,lastname") -> Iterator[dict[str, Any]]:
    after: str | None = None

    with client() as http:
        while True:
            params: dict[str, Any] = {"limit": 100, "properties": properties}
            if after:
                params["after"] = after

            response = http.get(f"/crm/objects/{API_VERSION}/contacts", params=params)
            response.raise_for_status()
            data = response.json()

            yield from data["results"]

            after = data.get("paging", {}).get("next", {}).get("after")
            if not after:
                return


def list_all_contacts() -> None:
    contacts = list(iter_all_contacts())
    print(f"Fetched {len(contacts)} contacts.")


# ====================================================================
# 3. CREATE and UPDATE
# ====================================================================

def create_contact() -> str:
    with client() as http:
        response = http.post(
            f"/crm/objects/{API_VERSION}/contacts",
            json={
                "properties": {
                    "email": f"test.{int(time.time())}@aiphoenix.com",
                    "firstname": "Test",
                    "lastname": "Contact",
                    "lifecyclestage": "lead",
                }
            },
        )
        response.raise_for_status()
        contact_id = response.json()["id"]
        print("Created contact", contact_id)

        # PATCH semantics — only the properties you send are changed.
        response = http.patch(
            f"/crm/objects/{API_VERSION}/contacts/{contact_id}",
            json={"properties": {"lifecyclestage": "marketingqualifiedlead"}},
        )
        response.raise_for_status()
        print("Now at stage:", response.json()["properties"]["lifecyclestage"])

    return contact_id


# ====================================================================
# 4. SEARCH
# ====================================================================
# Filters inside a group are AND. Separate groups are OR.
# Search is limited to roughly 4 requests/second and lags writes by a few
# seconds — it is NOT read-your-writes. Create then fetch by returned ID.

def search_recent_contacts() -> None:
    # HubSpot timestamps are Unix MILLISECONDS.
    thirty_days_ago = int((time.time() - 30 * 24 * 60 * 60) * 1000)

    with client() as http:
        response = http.post(
            f"/crm/objects/{API_VERSION}/contacts/search",
            json={
                "filterGroups": [
                    {
                        "filters": [
                            {
                                "propertyName": "createdate",
                                "operator": "GTE",
                                "value": str(thirty_days_ago),
                            }
                        ]
                    }
                ],
                "sorts": [{"propertyName": "createdate", "direction": "DESCENDING"}],
                "properties": ["email", "firstname", "createdate"],
                "limit": 100,
            },
        )
        response.raise_for_status()
        data = response.json()

    print(f"{data['total']} contacts created in the last 30 days.")
    for contact in data["results"]:
        print(" -", contact["properties"].get("email"))


# ====================================================================
# 5. BATCH — the single biggest performance lever
# ====================================================================
# Up to 100 records per call, and the whole call counts as ONE request
# against the rate limit. Never loop single creates.

def batch_create_contacts() -> None:
    stamp = int(time.time())
    inputs = [
        {
            "properties": {
                "email": f"batch.{stamp}.{i}@aiphoenix.com",
                "firstname": "Batch",
                "lastname": f"Contact {i}",
            }
        }
        for i in range(3)
    ]

    with client() as http:
        response = http.post(
            f"/crm/objects/{API_VERSION}/contacts/batch/create",
            json={"inputs": inputs},
        )

    # A batch can PARTIALLY succeed — HTTP 207 MULTI_STATUS. Check the
    # body, not just the status code.
    if response.status_code == 207:
        print("Partial success:")
        for error in response.json().get("errors", []):
            print(" ! ", error.get("message"))
    else:
        response.raise_for_status()

    for result in response.json().get("results", []):
        print("created", result["id"])


def batch_read_contacts(contact_ids: list[str]) -> None:
    with client() as http:
        response = http.post(
            f"/crm/objects/{API_VERSION}/contacts/batch/read",
            json={
                "properties": ["email", "firstname", "lastname"],
                "inputs": [{"id": cid} for cid in contact_ids],
            },
        )
        response.raise_for_status()

    for contact in response.json()["results"]:
        print(contact["id"], contact["properties"].get("email"))


# ====================================================================
# 6. RATE LIMITS — retry with backoff and jitter
# ====================================================================
# Limits: 100 req/10s on Free & Starter, 190 on Pro & Enterprise, 250 with
# the limit-increase add-on. Daily 250k / 625k / 1M. Exceeding one returns
# 429 with a policyName saying which. Useful response headers:
#   X-HubSpot-RateLimit-Remaining
#   X-HubSpot-RateLimit-Daily-Remaining

def with_retry(fn, attempts: int = 5):
    for attempt in range(attempts):
        try:
            return fn()
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code

            # Don't retry genuine client errors — a 400 will always be a 400.
            if status != 429 and status < 500:
                raise
            if attempt == attempts - 1:
                raise

            # Jitter matters: without it, a fleet of workers retries in
            # lockstep and immediately re-trips the limit.
            delay = 2**attempt + random.random() * 0.3
            print(f"{status} — retrying in {delay:.1f}s (attempt {attempt + 1}/{attempts})")
            time.sleep(delay)


def rate_limit_aware_call() -> None:
    def call():
        with client() as http:
            response = http.get(
                f"/crm/objects/{API_VERSION}/contacts", params={"limit": 1}
            )
            response.raise_for_status()

            remaining = response.headers.get("X-HubSpot-RateLimit-Remaining")
            daily = response.headers.get("X-HubSpot-RateLimit-Daily-Remaining")
            print(f"OK — {remaining} left in window, {daily} left today")
            return response.json()

    with_retry(call)


# ====================================================================
# 7. INSPECT PROPERTIES
# ====================================================================
# The API uses INTERNAL property names, not the labels in the UI.
# "First Name" in the UI is "firstname" here. Run this when a write
# silently does nothing — usually the property name is wrong.

def list_contact_properties() -> None:
    with client() as http:
        response = http.get(f"/crm/properties/{API_VERSION}/contacts")
        response.raise_for_status()
        results = response.json()["results"]

    for prop in [p for p in results if not p.get("hidden")][:25]:
        print(f"{prop['name']:<32} {prop['label']}  ({prop['type']})")

    print(f"\n{len(results)} properties in total.")


# ====================================================================
# 8. LEADS — pipeline stages, and creating one against a contact
# ====================================================================
# The `leads` object is separate from contacts and deals. The contact is
# the person; the lead is the work item a rep moves through a pipeline.
# One contact can have several leads over time.
#
# Two rules: stage IDs are per-portal and opaque, so read them rather
# than hard-coding them; and `leads` is permission-gated more tightly
# than contacts or deals — a 403 here is usually the key's scopes or the
# authorising seat, not a wrong path.

def list_lead_pipeline_stages() -> None:
    with client() as http:
        response = http.get("/crm/v3/pipelines/leads")
        response.raise_for_status()
        pipelines = response.json()["results"]

    for pipeline in pipelines:
        print(f"\n{pipeline['label']}  ({pipeline['id']})")
        for stage in sorted(pipeline["stages"], key=lambda s: s["displayOrder"]):
            print(f"  {stage['id']:<24} {stage['label']}")


def create_lead_for_contact(contact_id: str, stage_id: str) -> None:
    with client() as http:
        # Association type IDs are not guessable and differ per pair of
        # object types. Look yours up rather than copying a number out of
        # a blog post.
        labels = http.get("/crm/v4/associations/leads/contacts/labels")
        labels.raise_for_status()
        type_id = labels.json()["results"][0]["typeId"]

        response = http.post(
            f"/crm/objects/{API_VERSION}/leads",
            json={
                "properties": {
                    "hs_lead_name": "Website enquiry",
                    "hs_pipeline_stage": stage_id,   # from list_lead_pipeline_stages()
                    "hs_lead_label": "WARM",         # HOT | WARM | COLD
                },
                "associations": [
                    {
                        "to": {"id": contact_id},
                        "types": [
                            {
                                "associationCategory": "HUBSPOT_DEFINED",
                                "associationTypeId": type_id,
                            }
                        ],
                    }
                ],
            },
        )
        response.raise_for_status()

    print(f"Created lead {response.json()['id']} for contact {contact_id}")


# ====================================================================
# 9. THE OFFICIAL SDK — reference only
# ====================================================================
# pip install --pre hubspot-sdk
#
#   from hubspot_sdk import HubSpot
#
#   client = HubSpot(access_token=os.environ["HUBSPOT_ACCESS_TOKEN"])
#
#   contact = client.crm.objects.contacts.get(contact_id="12345")
#   print(contact.id)
#
#   # Auto-paginating iterator — no cursor handling needed.
#   for contact in client.crm.objects.contacts.list(limit=100):
#       ...
#
# Async — same API, AsyncHubSpot instead of HubSpot:
#
#   import asyncio
#   from hubspot_sdk import AsyncHubSpot
#
#   client = AsyncHubSpot(access_token=os.environ["HUBSPOT_ACCESS_TOKEN"])
#
#   async def main() -> None:
#       result = await client.crm.objects.contacts.get(contact_id="12345")
#       print(result.id)
#
#   asyncio.run(main())
#
# Errors:
#
#   import hubspot_sdk
#   try:
#       ...
#   except hubspot_sdk.RateLimitError:
#       ...   # 429 — back off
#   except hubspot_sdk.APIStatusError as e:
#       print(e.status_code)
#   except hubspot_sdk.APIConnectionError:
#       ...   # network failure
#
# hubspot-sdk is PRE-RELEASE (0.1.0aN). Pin the exact version and test
# before production. For stability, use hubspot-api-client instead.


# ====================================================================
# MAIN — Uncomment the example you want to run
# ====================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  AI Phoenix — HubSpot SDK Template (Python)  v1.0.0")
    print("  Last Updated: 30 July 2026")
    print("=" * 60)
    print()

    # Uncomment ONE of these to test:

    list_contacts()
    # list_all_contacts()
    # create_contact()
    # search_recent_contacts()
    # batch_create_contacts()
    # batch_read_contacts(["CONTACT_ID_1", "CONTACT_ID_2"])
    # rate_limit_aware_call()
    # list_contact_properties()
    # list_lead_pipeline_stages()
    # create_lead_for_contact("CONTACT_ID", "STAGE_ID")
