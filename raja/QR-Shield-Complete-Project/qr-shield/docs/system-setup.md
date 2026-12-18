# System Setup

## Hardware
- Windows, macOS or Linux computer.
- 4 GB RAM recommended.
- Webcam or phone camera for live scanning (optional; image upload still works).

## Software
- Python 3.11 or newer.
- Git.
- VS Code or another editor.
- Modern browser with BarcodeDetector support for live scanning (Chromium-based browsers are a practical choice).
- Docker Desktop (optional).

## Windows installation
1. Install Python from https://www.python.org/downloads/ and enable PATH.
2. Open this repository in VS Code.
3. In PowerShell: `py -m venv .venv`
4. Activate: `.venv\Scripts\Activate.ps1`
5. Install: `python -m pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and set a long random `QR_SHIELD_SECRET`.
7. Run: `python app.py`
8. Visit `http://127.0.0.1:5000`.

If PowerShell blocks activation, use Command Prompt and run `.venv\Scripts\activate.bat`.

## macOS / Linux
1. Install Python 3.11+ and Git.
2. Run `python3 -m venv .venv`
3. Activate: `source .venv/bin/activate`
4. Install: `python -m pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and set a random secret.
6. Run: `python app.py`
7. Visit `http://127.0.0.1:5000`.

## Camera notes
Camera access is normally allowed on localhost and HTTPS pages. The live scanner uses the browser BarcodeDetector API, which is not supported in every browser. Use a supported Chromium browser; otherwise use image upload. The app does not record video and stops camera tracks when leaving the page.

## Optional VirusTotal setup
Set `VIRUSTOTAL_API_KEY` in `.env`. QR Shield only looks up an existing URL record; it does not submit the URL for scanning. The provider still receives the URL identifier request and can associate the lookup with your account. Review provider terms and privacy before enabling.

## Verify
- `python -m pytest -q`
- `python -m compileall -q app.py src`
- Open the home page and scan a generated sample QR image.
