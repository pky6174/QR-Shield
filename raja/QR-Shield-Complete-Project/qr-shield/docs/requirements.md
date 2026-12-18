# Requirements

## Users
Students, educators and users who want to inspect QR destinations before visiting them.

## Functional requirements
- FR-01: The app shall accept PNG, JPG, JPEG, WEBP and BMP QR images up to 5 MB.
- FR-02: The app shall decode QR contents without executing or opening them.
- FR-03: The browser shall offer live QR scanning after explicit camera permission.
- FR-04: The app shall validate HTTP/HTTPS URL structure.
- FR-05: The app shall show explainable heuristic findings.
- FR-06: The app may query an existing VirusTotal URL record when configured.
- FR-07: The app shall work without an API key.
- FR-08: The app shall store scan history in a local SQLite database.
- FR-09: The app shall offer a JSON report download.
- FR-10: The app shall never automatically navigate to a decoded URL.

## Non-functional requirements
- NFR-01: Simple interface that works on desktop and mobile layouts.
- NFR-02: Local setup should use Python 3.11+.
- NFR-03: Uploads must be size-limited and image-validated.
- NFR-04: API secrets must not be placed in source code or frontend assets.
- NFR-05: Errors shown to users must not reveal stack traces.
- NFR-06: The project must document detection limitations and privacy implications.

## Acceptance criteria
- Home page loads.
- Supported image uploads are decoded when a QR code is present.
- Unsupported and invalid uploads are rejected.
- Camera scanning posts decoded text to the analysis endpoint.
- Analyzer tests pass.
- History and JSON report routes work.
- Offline mode operates without third-party services.
