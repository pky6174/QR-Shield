# Project Plan

## Goal
Build a local-first QR code inspection web app for defensive awareness. It decodes QR images and live camera frames, analyzes URL warning signals, optionally checks existing threat intelligence records, and stores scan history locally.

## MVP scope
- Image upload and QR decoding.
- Browser live camera scanning.
- URL normalization and transparent heuristic findings.
- Optional VirusTotal lookup of an existing URL record only.
- SQLite scan history and JSON report download.
- Tests, documentation, Docker and GitHub Actions.

## Out of scope
- Automatically opening URLs.
- Fetching arbitrary destination websites or crawling them.
- Executing files or payloads.
- Claiming guaranteed safety or perfect detection.
- User accounts, multi-tenant hosting, paid integrations, mobile native apps.

## Suggested timeline
| Week | Work |
|---|---|
| 1 | Python environment, Flask skeleton, upload and QR decoding |
| 2 | Live camera flow, URL analysis and safe results UI |
| 3 | Threat intelligence, SQLite history and reports |
| 4 | Tests, documentation, Docker, CI and demo rehearsal |

## Risks and mitigations
- Browser camera API support varies: use localhost/HTTPS and keep image upload as fallback.
- QR decoder may miss blurry images: show a clear decode error and allow another image.
- Threat intelligence rate limits/outages: offline mode is the default fallback.
- False positives: show individual evidence and explain that heuristics are not proof.
- Privacy leakage: no automatic URL visits; third-party lookup is optional and disclosed.
- Secret exposure: environment variables, `.env` ignored by Git.

## Definition of done
A user can upload a sample QR image or scan via camera, see extracted content and a transparent report, inspect scan history, run tests, and start the app using the documented local setup.
