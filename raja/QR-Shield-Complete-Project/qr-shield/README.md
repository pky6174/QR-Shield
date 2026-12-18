<div align="center">

# 🛡️ QR Shield

### *Scan first. Trust carefully.*

QR Shield is a defensive web application that decodes QR codes and helps users **inspect embedded URLs before visiting them**. It supports image upload and live browser camera scanning, explainable URL warning checks, optional threat-intelligence lookup, local scan history and JSON reports.

[![Status](https://img.shields.io/badge/status-educational%20MVP-blue?style=for-the-badge)](https://github.com)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/flask-web%20app-black?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-pytest-orange?style=for-the-badge&logo=pytest&logoColor=white)](tests/)

</div>

---

## 📋 Table of Contents

| Section | Description |
|---|---|
| [🚨 Problem](#-problem) | Why QR phishing is dangerous |
| [✨ Features](#-features) | What QR Shield can do |
| [🏗️ Architecture](#️-architecture) | System flow diagram |
| [🛠️ Tech Stack](#️-tech-stack) | Technologies used |
| [📁 Folder Structure](#-folder-structure) | Project layout |
| [⚡ Quick Start](#-quick-start) | Get running in minutes |
| [🧪 Testing](#-testing) | Run the test suite |
| [🎬 Usage Demo](#-usage-demo) | Step-by-step walkthrough |
| [🔍 Optional Threat Intelligence](#-optional-threat-intelligence) | VirusTotal integration |
| [🤖 IBM Granite Helper](#-ibm-granite-code-review-helper) | Local AI code review |
| [⚠️ Limitations](#️-limitations) | Known constraints |
| [🔮 Future Scope](#-future-scope) | Roadmap ideas |
| [🤝 Ethical Use](#-ethical-use) | Responsible usage |

---

## 🚨 Problem

QR codes can **conceal destinations** that users cannot inspect before scanning.

> **QR phishing (quishing)** uses QR codes to direct people to deceptive websites. QR Shield makes the destination visible and provides warning indicators before the user chooses what to do.

---

## ✨ Features

<details>
<summary><strong>📤 Input Methods</strong></summary>

- Upload **PNG, JPG, JPEG, WEBP or BMP** QR images (5 MB maximum)
- **Live QR scanning** using a supported browser camera API

</details>

<details>
<summary><strong>🔎 Analysis & Reporting</strong></summary>

- Extract QR text and HTTP/HTTPS URLs
- Analyze URL structure and **explain warning signals**
- Optional **VirusTotal** lookup of an existing URL reputation record
- **Offline mode** works without an API key
- SQLite scan history and downloadable **JSON reports**

</details>

<details>
<summary><strong>🔒 Safety First</strong></summary>

- **Does not automatically open** scanned links
- Heuristic indicators explained in plain language
- All threat lookups are read-only (no URL submission)

</details>

---

## 🏗️ Architecture

```mermaid
flowchart TD
  U[👤 User] --> B[🌐 Browser: Upload or Camera]
  B --> D[📷 QR Decoder]
  D --> A[🔎 URL Analyzer]
  A --> T{🔑 Threat API configured?}
  T -->|Yes| V[🦠 VirusTotal existing URL lookup]
  T -->|No| O[📴 Offline mode]
  V --> R[📄 Report]
  O --> R
  R --> S[(🗄️ SQLite history)]
  R --> B
```

> 📖 See [docs/architecture.md](docs/architecture.md) for detailed notes.

---

## 🛠️ Tech Stack

| Area | Technology | Purpose |
|---|---|---|
| **Backend** | Python, Flask | Web server and routing |
| **QR image decoding** | OpenCV, Pillow | Decode QR from uploaded images |
| **Live camera** | JavaScript MediaDevices + BarcodeDetector APIs | Real-time QR scanning |
| **URL analysis** | Python standard library | Heuristic URL inspection |
| **Threat intelligence** | VirusTotal API *(optional)* | Existing-record reputation lookup |
| **Database** | SQLite | Local scan history |
| **Tests** | pytest | Unit and integration testing |
| **Packaging** | Docker, GitHub Actions | Containerisation and CI |

---

## 📁 Folder Structure

<details>
<summary><strong>Click to expand project layout</strong></summary>

```text
qr-shield/
├── app.py                   # Application entry point
├── run.py                   # Runner helper
├── src/                     # Analyzer, QR decoder, database and threat lookup
├── templates/               # Flask HTML pages
├── static/                  # CSS and browser JavaScript
├── tests/                   # Unit and integration tests
├── scripts/                 # Sample QR generation and Granite review helper
├── samples/                 # Safe sample-data instructions
├── docs/                    # Plan, requirements, architecture, security and demo docs
├── .github/workflows/       # CI pipeline
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── SECURITY.md
└── LICENSE
```

</details>

---

## ⚡ Quick Start

> **Prerequisites:** Python 3.11+

<details>
<summary><strong>🪟 Windows (PowerShell)</strong></summary>

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

</details>

<details>
<summary><strong>🍎 macOS / 🐧 Linux (bash)</strong></summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

</details>

<details>
<summary><strong>🐳 Docker</strong></summary>

```bash
docker-compose up --build
```

</details>

### Configure `.env`

After copying `.env.example`:

| Variable | Required | Description |
|---|---|---|
| `QR_SHIELD_SECRET` | ✅ Yes | Long random secret key for Flask sessions |
| `VIRUSTOTAL_API_KEY` | ❌ Optional | Leave empty for offline mode |

### Run

```bash
python app.py
```

Then open **http://127.0.0.1:5000** in your browser. 🚀

---

## 🧪 Testing

```bash
# Run all tests
python -m pytest -q

# Compile check
python -m compileall -q app.py src
```

---

## 🎬 Usage Demo

> Step-by-step walkthrough of the main workflow

```
1. 🌐  Open the dashboard at http://127.0.0.1:5000
       │
2. 📤  Upload a QR image  ──OR──  📷 Start live camera scanning
       │
3. 🔎  Review extracted content and warning indicators
       │
4. 🗂️  Open Scan History to inspect saved records
       │
5. 📥  Download a JSON report
```

### Generate Safe Sample QR Codes

```bash
pip install "qrcode[pil]"
python scripts/generate_sample_qr.py
```

> Generated examples use `example.com` and educational text — safe for testing.

### Screenshots

<details>
<summary><strong>📸 Screenshot guide (capture your own)</strong></summary>

Save screenshots under `docs/screenshots/`:

| Filename | Description |
|---|---|
| `dashboard.png` | Initial dashboard |
| `upload-result.png` | Image upload report |
| `live-camera.png` | Camera active with a harmless sample QR |
| `history.png` | Scan history page |

> No screenshots are bundled — capture them after running the app.

</details>

---

## 🔍 Optional Threat Intelligence

<details>
<summary><strong>VirusTotal Integration Details</strong></summary>

Set `VIRUSTOTAL_API_KEY` in `.env` to enable an existing-record URL lookup.

| Behaviour | Detail |
|---|---|
| **Lookup type** | Existing-record only — QR Shield **does not submit** URLs for scanning |
| **Privacy note** | A lookup still shares the URL identifier with VirusTotal |
| **Confidential URLs** | ⚠️ Do not use this option for private or confidential URLs |
| **Default** | Offline mode (no API key needed) |

</details>

---

## 🤖 IBM Granite Code Review Helper

<details>
<summary><strong>Setup and usage instructions</strong></summary>

Install and start [Ollama](https://ollama.com) separately, pull a compatible IBM Granite model, then run:

```bash
python scripts/granite_review.py src/analyzer.py
```

| Setting | Value |
|---|---|
| Default model tag | `granite4:latest` |
| Override env var | `OLLAMA_MODEL` |

> ⚠️ Review the file before running. **Never include secrets.** `docs/granite-report.md` is a blank template — no Granite output is claimed in this repo.

</details>

---

## ⚠️ Limitations

<details>
<summary><strong>Known constraints and caveats</strong></summary>

- Heuristic indicators are **not proof of maliciousness**
- A low score or no provider record does **not** mean a URL is safe
- Threat intelligence may be incomplete, stale, rate-limited or unavailable
- The app does **not** inspect website content, redirects or downloaded files
- Live scanning depends on browser **BarcodeDetector** support and camera permission
- Local SQLite history is **not** designed for multi-user production deployment
- This educational MVP has **not** undergone an independent security audit

</details>

---

## 🔮 Future Scope

<details>
<summary><strong>Roadmap ideas</strong></summary>

- [ ] More QR decoding fallback libraries
- [ ] Internationalized domain and lookalike-domain warnings
- [ ] Additional reputation providers
- [ ] User-configurable retention and history deletion
- [ ] Accessibility and localization improvements
- [ ] Production-grade authentication, rate limiting and deployment hardening

</details>

---

## 🤝 Ethical Use

> **Use QR Shield for defensive education and QR codes you are authorized to inspect.**

- ❌ Never use it to access unauthorized systems
- ❌ Do not automatically visit suspicious URLs
- ✅ This tool is designed for education and authorized defensive inspection
- ⚠️ This tool **cannot guarantee** that any destination is safe

---

## 🤖 AI Tools Used

| Tool | Usage |
|---|---|
| **ChatGPT** | Project planning, code scaffolding, documentation and test design |
| **IBM Granite via Ollama** | Optional local code review/troubleshooting helper *(no results claimed unless you run it)* |

---

## 📜 License

MIT — see [LICENSE](LICENSE).

---

<div align="center">

Made with 🛡️ for safer QR scanning

</div>
