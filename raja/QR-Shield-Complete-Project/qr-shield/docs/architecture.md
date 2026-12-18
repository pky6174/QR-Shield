# Architecture

## Overview
The browser provides image upload or camera decoding. Uploaded images are validated and decoded by OpenCV. Camera-decoded text is sent to Flask. Both paths share the same analysis function. Optional threat intelligence checks an existing URL record only. SQLite stores the report.

## System diagram
```mermaid
flowchart TD
  U[User] --> UI[Browser UI]
  UI -->|Image upload| V[Image validation]
  V --> D[OpenCV QR decoder]
  UI -->|Camera QR text| API[Flask API]
  D --> A[URL and content analyzer]
  API --> A
  A --> TI{Threat lookup configured?}
  TI -->|Yes| VT[VirusTotal existing-record lookup]
  TI -->|No| OFF[Offline mode]
  VT --> R[Risk and findings report]
  OFF --> R
  R --> DB[(SQLite history)]
  R --> UI
```

## Sequence diagram
```mermaid
sequenceDiagram
  actor User
  participant Browser
  participant Flask
  participant Decoder
  participant Analyzer
  participant Intel as Threat Intelligence
  participant DB as SQLite
  User->>Browser: Upload QR image
  Browser->>Flask: POST image
  Flask->>Flask: Validate size, extension and image
  Flask->>Decoder: Decode QR contents
  Decoder-->>Flask: Text or URL
  Flask->>Analyzer: Analyze content
  Analyzer-->>Flask: URL signals and score
  Flask->>Intel: Optional existing-record lookup
  Intel-->>Flask: Reputation or unavailable
  Flask->>DB: Store result
  Flask-->>Browser: Render report
```

## Components
- `app.py`: Flask routes, upload validation and response orchestration.
- `src/qr_decoder.py`: image-to-text QR decoding.
- `src/analyzer.py`: URL normalization and explainable heuristics.
- `src/threat_intel.py`: optional VirusTotal URL record lookup.
- `src/database.py`: SQLite persistence.
- `static/app.js`: browser camera capture and scan request.

## Data model
`scans(id, created_at, source, content, risk_level, risk_score, threat_verdict, result_json)`

All SQL uses parameterized values. Content is length-limited. The database is local and excluded from Git.

## API design
- `POST /api/scan-text`: JSON `{ "content": "..." }`; used by camera flow.
- `POST /api/upload`: multipart `qr_image`; returns rendered report.
- `GET /history`: recent scan list.
- `GET /scan/<id>`: stored report view.
- `GET /report/<id>.json`: JSON report download.

## Trust boundaries
- Browser to Flask request boundary.
- Uploaded file to image decoder boundary.
- Flask to third-party threat intelligence boundary.
- Application to local SQLite boundary.

The application does not fetch arbitrary URLs, reducing SSRF risk.
