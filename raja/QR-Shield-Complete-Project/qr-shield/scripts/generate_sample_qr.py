from pathlib import Path
import qrcode

out = Path("samples")
out.mkdir(exist_ok=True)
samples = {
    "sample-https.png": "https://example.com/security-awareness",
    "sample-http.png": "http://example.com/demo",
    "sample-text.png": "QR Shield educational sample",
}
for filename, content in samples.items():
    image = qrcode.make(content)
    image.save(out / filename)
    print(f"Created {out / filename}")
