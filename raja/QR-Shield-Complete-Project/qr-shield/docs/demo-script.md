# 7–10 Minute Demo Script

## Before the demo
- Start app and verify `http://127.0.0.1:5000`.
- Prepare harmless sample QR codes using `python scripts/generate_sample_qr.py` after installing `qrcode[pil]`.
- Confirm camera permission and have image-upload fallback ready.
- Keep API key unset for a deterministic offline demo, or explain the optional provider behavior.
- Do not use real malicious QR codes.

## Demo
1. (1 min) Explain QR phishing and why users should inspect QR destinations.
2. (1 min) Show the dashboard and the two scanning methods.
3. (2 min) Upload a sample HTTPS QR image and explain decoded content.
4. (2 min) Upload an HTTP sample and show the warning indicators.
5. (1 min) Demonstrate live camera scanning with a harmless sample.
6. (1 min) Show history and JSON report.
7. (1 min) Explain threat intelligence, privacy, false positives and limitations.

## Backup plan
If camera support fails, use image upload. If the network is unavailable, run offline mode. If a sample image cannot decode, generate another QR image locally. Never claim an untested feature worked.
