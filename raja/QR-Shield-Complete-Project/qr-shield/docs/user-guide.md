# User Guide

## Start the app
Activate your virtual environment, install `requirements.txt`, configure `.env`, then run `python app.py`. Open `http://127.0.0.1:5000`.

## Scan an image
1. Choose a QR image in the upload panel.
2. Select Analyze uploaded QR.
3. Read the extracted content and findings.
4. Do not visit the URL just because the result is low risk.

## Scan with camera
1. Open the app on localhost in a supported browser.
2. Select Start camera.
3. Grant camera permission when prompted.
4. Point the camera at a QR code.
5. Review the result. Select Stop to close the camera.

## Understand the result
- Known Malicious: a configured provider returned a malicious reputation finding.
- High / Medium / Low: local heuristic indicators, not a malware verdict.
- No basic warning: local rules found no warning; this is not proof of safety.
- No record / not checked: threat intelligence could not confirm a reputation.

## Scan history and reports
Use Scan history in the navigation. Open a record and download its JSON report.

## Privacy
Camera frames are processed in the browser and are not recorded. Image uploads are processed in memory. Scan content is saved in local SQLite history. If VirusTotal is configured, URL lookups are sent to that provider.
