#!/usr/bin/env python3
"""
List Aimfox campaigns using the Aimfox Public API.
Usage: python list_campaigns.py
"""

import json
import urllib.request
import urllib.error

API_KEY = "2db9b68a-d77c-44b6-9f03-074294745b47"
BASE_URL = "https://api.aimfox.com"


def make_request(url, headers):
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            body = response.read().decode("utf-8")
            return response.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8")
        return e.code, body
    except Exception as e:
        return None, str(e)


def list_campaigns():
    # Aimfox API uses Authorization: <api-key> header (no "Bearer" prefix)
    # per their public docs at docs.aimfox.com
    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json",
    }

    url = f"{BASE_URL}/api/v1/campaigns"
    print(f"GET {url}")
    status, data = make_request(url, headers)

    if status == 200:
        print_campaigns(data)
    else:
        # Fallback: try with Bearer prefix
        headers_bearer = dict(headers)
        headers_bearer["Authorization"] = f"Bearer {API_KEY}"
        print(f"\nRetrying with Bearer token...")
        status, data = make_request(url, headers_bearer)
        if status == 200:
            print_campaigns(data)
        else:
            print(f"Status: {status}")
            print(f"Response: {json.dumps(data, indent=2) if isinstance(data, dict) else data}")


def print_campaigns(data):
    campaigns = data if isinstance(data, list) else data.get("campaigns") or data.get("data") or data.get("items") or []

    if not campaigns:
        print("No campaigns found (or unexpected response format).")
        print("Raw response:", json.dumps(data, indent=2))
        return

    print(f"\nFound {len(campaigns)} campaign(s):\n")
    for i, campaign in enumerate(campaigns, 1):
        name = campaign.get("name") or campaign.get("title") or "(unnamed)"
        status = campaign.get("status") or campaign.get("state") or "unknown"
        cid = campaign.get("id") or campaign.get("campaign_id") or ""
        print(f"  {i}. {name}")
        print(f"     ID: {cid}")
        print(f"     Status: {status}")
        print()


if __name__ == "__main__":
    list_campaigns()
