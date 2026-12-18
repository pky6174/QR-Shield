# Threat Model

## Security objective
Help users inspect QR destinations without automatically visiting them. The tool is an educational aid, not a malware scanner or safety guarantee.

## Assets
- User-uploaded QR image bytes.
- Decoded QR content and URLs.
- Optional API key.
- Local scan history and reports.
- Application availability and integrity.

## Trust boundaries and entry points
- Browser upload form.
- Browser camera-decoded text endpoint.
- Flask routes.
- Optional VirusTotal API request.
- SQLite database file.

## STRIDE analysis
| Threat | Example | Mitigation |
|---|---|---|
| Spoofing | Misleading URL text or lookalike host | Display normalized destination and domain; warn about limits |
| Tampering | Malformed image upload | Extension allowlist, size cap, Pillow verification, safe decoder |
| Repudiation | User disputes a scan | UTC timestamp and local scan record; history is not tamper-proof |
| Information disclosure | API key leaked in frontend | Server-side environment variable; `.env` ignored |
| Denial of service | Huge image or repeated requests | 5 MB cap, image dimension cap, request timeout |
| Elevation of privilege | Uploaded content interpreted as executable | Decode as image only; never execute content |

## Abuse cases
- File extension does not match file signature.
- QR contains plain text rather than a URL.
- URL includes userinfo or a raw IP address.
- URL shortener hides the final destination.
- Threat service is unavailable or has no record.

## Framework mapping
- OWASP Top 10: A04 Insecure Design, A05 Security Misconfiguration, A08 Software and Data Integrity Failures, A10 SSRF (mitigated by not fetching destinations).
- CWE: CWE-20 Improper Input Validation; CWE-400 Uncontrolled Resource Consumption; CWE-522 Insufficiently Protected Credentials.
- NIST CSF 2.0: Protect (secure configuration), Detect (URL indicators), Respond (user warning/report).

## Limitations and error analysis
- Heuristics can produce false positives; unusual does not mean malicious.
- A clean result can be a false negative.
- Reputation providers may be incomplete or stale.
- No record is not proof of safety.
- The tool does not inspect page content, redirects or downloaded files.
- It does not detect every phishing page or QR-based social engineering attempt.

## Privacy
Threat intelligence lookup is disabled unless a key is configured. When enabled, the URL is sent to the provider as part of the lookup request. Avoid scanning private, internal or confidential URLs with third-party services.
