import base64
import os

import requests


def url_identifier(url):
    """VirusTotal URL identifier: URL-safe base64 without padding."""
    return base64.urlsafe_b64encode(url.encode("utf-8")).decode("ascii").rstrip("=")

def check_url_reputation(url):
    """
    Query an existing VirusTotal URL record only. This does not submit the URL.
    The URL is shared with the configured third-party provider when enabled.
    """
    api_key = os.environ.get("VIRUSTOTAL_API_KEY", "").strip()
    # VirusTotal API keys are 64 hex characters; reject obviously invalid values
    # to avoid leaking a malformed key in an authenticated request.
    if len(api_key) < 32:
        return {
            "provider": "Offline mode", "verdict": "not_checked",
            "details": "No API key configured. Local analysis was used; no URL was sent to a third party."
        }
    endpoint = f"https://www.virustotal.com/api/v3/urls/{url_identifier(url)}"
    try:
        response = requests.get(endpoint, headers={"x-apikey": api_key}, timeout=8)
        if response.status_code == 404:
            return {
                "provider": "VirusTotal", "verdict": "no_record",
                "details": "No existing URL reputation record was found. This is not proof that the URL is safe."
            }
        if response.status_code == 429:
            return {"provider": "VirusTotal", "verdict": "unavailable",
                    "details": "The provider rate limit was reached. Try again later."}
        response.raise_for_status()
        stats = response.json().get("data", {}).get("attributes", {}).get("last_analysis_stats", {})
        malicious = int(stats.get("malicious", 0))
        suspicious = int(stats.get("suspicious", 0))
        if malicious > 0:
            verdict = "known_malicious"
            details = f"Provider reports {malicious} malicious detection(s) and {suspicious} suspicious detection(s)."
        elif suspicious > 0:
            verdict = "suspicious"
            details = f"Provider reports {suspicious} suspicious detection(s)."
        else:
            verdict = "no_known_detection"
            details = "No malicious or suspicious detections were reported in the returned analysis."
        return {"provider": "VirusTotal", "verdict": verdict, "details": details,
                "stats": {"malicious": malicious, "suspicious": suspicious}}
    except requests.RequestException:
        return {"provider": "VirusTotal", "verdict": "unavailable",
                "details": "Threat intelligence service could not be reached. Local analysis remains available."}
