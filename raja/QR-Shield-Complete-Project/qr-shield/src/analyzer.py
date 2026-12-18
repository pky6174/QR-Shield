import ipaddress
import re
from urllib.parse import urlsplit, urlunsplit

SHORTENER_DOMAINS = frozenset({
    "bit.ly", "tinyurl.com", "t.co", "is.gd", "cutt.ly", "ow.ly", "rb.gy"
})
SUSPICIOUS_TLDS = frozenset({".zip", ".mov"})  # Contextual signals only; not proof of abuse.
URL_RE = re.compile(r"^https?://", re.IGNORECASE)

def normalize_url(value):
    value = value.strip()
    if not URL_RE.match(value):
        return None
    try:
        parts = urlsplit(value)
        if not parts.hostname:
            return None
        # Reject malformed ports and invalid host parsing.
        _ = parts.port
        host = parts.hostname.encode("idna").decode("ascii").lower()
        if any(ch.isspace() for ch in host):
            return None
        netloc = host
        if parts.port:
            netloc += f":{parts.port}"
        if parts.username or parts.password:
            # Preserve userinfo only for analysis; flag it below.
            userinfo = parts.netloc.rsplit("@", 1)[0] + "@"
            netloc = userinfo + netloc
        return urlunsplit((parts.scheme.lower(), netloc, parts.path or "/", parts.query, parts.fragment))
    except (ValueError, UnicodeError):
        return None

_MAX_CONTENT = 4096

def analyze_content(content):
    content = str(content).strip()[:_MAX_CONTENT]
    findings = []
    normalized = normalize_url(content)
    if not normalized:
        return {
            "content_type": "text", "original_content": content[:4096],
            "normalized_url": None, "domain": None, "risk_score": 0,
            "risk_level": "Not a URL", "findings": [{
                "severity": "info", "title": "QR contains text, not a web URL",
                "detail": "The decoded content was not an HTTP or HTTPS URL. Do not treat it as a link."
            }]
        }

    parts = urlsplit(normalized)
    host = parts.hostname or ""
    score = 0
    if parts.scheme != "https":
        score += 15
        findings.append({"severity": "medium", "title": "No HTTPS",
                         "detail": "The URL uses HTTP. Data sent to the site may not be protected in transit."})
    if "@" in parts.netloc:
        score += 25
        findings.append({"severity": "high", "title": "User information in URL",
                         "detail": "The URL contains an @ symbol in its authority section, which can make the destination confusing."})
    try:
        ipaddress.ip_address(host)
        score += 25
        findings.append({"severity": "high", "title": "IP address used as host",
                         "detail": "The web address uses a raw IP address instead of a domain name."})
    except ValueError:
        pass
    if host in SHORTENER_DOMAINS:
        score += 15
        findings.append({"severity": "medium", "title": "URL shortener",
                         "detail": "The destination is hidden behind a URL-shortening service."})
    if len(normalized) > 120:
        score += 10
        findings.append({"severity": "low", "title": "Unusually long URL",
                         "detail": "Long URLs can be difficult to inspect. Length alone does not prove maliciousness."})
    if host.count("-") >= 3:
        score += 10
        findings.append({"severity": "low", "title": "Many hyphens in domain",
                         "detail": "The domain contains several hyphens. This is only a weak warning signal."})
    if any(host.endswith(tld) for tld in SUSPICIOUS_TLDS):
        score += 5
        findings.append({"severity": "low", "title": "Unusual top-level domain",
                         "detail": "This top-level domain is sometimes abused, but can also be legitimate."})
    if not findings:
        findings.append({"severity": "info", "title": "No basic warning detected",
                         "detail": "The simple local checks did not identify a warning. This does not guarantee safety."})

    score = min(score, 85)
    if score >= 50:
        level = "High"
    elif score >= 25:
        level = "Medium"
    elif score > 0:
        level = "Low"
    else:
        level = "No basic warning"
    return {
        "content_type": "url", "original_content": content[:4096],
        "normalized_url": normalized, "domain": host,
        "risk_score": score, "risk_level": level, "findings": findings
    }
