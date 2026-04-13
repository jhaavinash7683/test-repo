"""
BetterEnrich API Client
Docs: https://betterenrich.readme.io/reference/
"""

import os
import requests

BETTERENRICH_API_KEY = os.getenv("BETTERENRICH_API_KEY", "")
BASE_URL = "https://app.betterenrich.com/api/v1"


def _headers():
    api_key = BETTERENRICH_API_KEY
    if not api_key:
        raise ValueError("BETTERENRICH_API_KEY is not set")
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }


def find_work_email(first_name: str, last_name: str, company_domain: str) -> dict:
    """Find a work email via waterfall lookup."""
    payload = {
        "first_name": first_name,
        "last_name": last_name,
        "company_domain": company_domain,
    }
    response = requests.post(f"{BASE_URL}/find-work-email", json=payload, headers=_headers())
    response.raise_for_status()
    return response.json()


def find_phone_number(first_name: str, last_name: str, company_domain: str) -> dict:
    """Find a phone number via waterfall lookup."""
    payload = {
        "first_name": first_name,
        "last_name": last_name,
        "company_domain": company_domain,
    }
    response = requests.post(f"{BASE_URL}/find-phone-number", json=payload, headers=_headers())
    response.raise_for_status()
    return response.json()


def find_linkedin_profile_by_email(email: str) -> dict:
    """Find a LinkedIn profile URL from a work email."""
    response = requests.post(
        f"{BASE_URL}/find-linkedin-profile-url-by-email",
        json={"email": email},
        headers=_headers(),
    )
    response.raise_for_status()
    return response.json()


def check_linkedin_ads(domain: str) -> dict:
    """Check if a company domain is running LinkedIn Ads."""
    response = requests.post(
        f"{BASE_URL}/check-linkedin-ads",
        json={"domain": domain},
        headers=_headers(),
    )
    response.raise_for_status()
    return response.json()


def normalize_company_name(company_name: str) -> dict:
    """Normalize a company name (strip legal suffixes, fix casing)."""
    response = requests.post(
        f"{BASE_URL}/normalize-company-name",
        json={"company_name": company_name},
        headers=_headers(),
    )
    response.raise_for_status()
    return response.json()


def normalize_person_name(full_name: str) -> dict:
    """Normalize a person's name (remove emojis, honorifics, pronouns, etc.)."""
    response = requests.post(
        f"{BASE_URL}/normalize-person-name",
        json={"full_name": full_name},
        headers=_headers(),
    )
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    import json

    # Quick connection test using normalize-company-name (lightest endpoint)
    print("Testing BetterEnrich API connection...")
    result = normalize_company_name("Anthropic, Inc.")
    print(json.dumps(result, indent=2))
