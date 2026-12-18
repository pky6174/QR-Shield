import io
import os
from pathlib import Path

from dotenv import load_dotenv
from flask import (
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    send_file,
    url_for,
)
from PIL import Image, UnidentifiedImageError
from werkzeug.utils import secure_filename

load_dotenv()

from src.analyzer import analyze_content
from src.database import get_scan, init_db, list_scans, save_scan
from src.qr_decoder import decode_qr_image
from src.threat_intel import check_url_reputation

BASE_DIR = Path(__file__).resolve().parent
ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
MAX_UPLOAD_BYTES = 5 * 1024 * 1024

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ.get("QR_SHIELD_SECRET", "dev-only-change-this-secret"),
        DATABASE=os.environ.get(
            "DATABASE", str(BASE_DIR / "instance" / "qr_shield.sqlite3")
        ),
        MAX_CONTENT_LENGTH=MAX_UPLOAD_BYTES,
        TESTING=False,
    )
    if test_config:
        app.config.update(test_config)

    Path(app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    init_db(app.config["DATABASE"])

    @app.after_request
    def security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Permissions-Policy"] = "camera=self"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; img-src 'self' data:; style-src 'self'; "
            "script-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
        )
        return response

    def process_content(content, source):
        result = analyze_content(content)
        reputation = None
        if result["content_type"] == "url" and result["normalized_url"]:
            reputation = check_url_reputation(result["normalized_url"])
            result["threat_intelligence"] = reputation
            if reputation.get("verdict") == "known_malicious":
                result["risk_level"] = "Known Malicious"
                result["risk_score"] = max(result["risk_score"], 95)
                result["findings"].append({
                    "severity": "critical",
                    "title": "Threat intelligence match",
                    "detail": "The URL has a known malicious reputation record."
                })
        else:
            result["threat_intelligence"] = {
                "provider": "Not checked", "verdict": "not_applicable",
                "details": "Threat lookup is only performed for valid web URLs."
            }
        scan_id = save_scan(
            app.config["DATABASE"], source, content, result,
            reputation.get("verdict", "not_checked") if reputation else "not_checked"
        )
        result["scan_id"] = scan_id
        return result

    @app.get("/")
    def index():
        return render_template("index.html", recent=list_scans(app.config["DATABASE"], limit=5))

    @app.post("/api/scan-text")
    def scan_text():
        payload = request.get_json(silent=True) or {}
        content = payload.get("content", "")
        if not isinstance(content, str) or not content.strip() or len(content) > 4096:
            return jsonify({"error": "Enter QR content up to 4,096 characters."}), 400
        try:
            return jsonify(process_content(content.strip(), "camera"))
        except Exception:
            app.logger.exception("Camera scan analysis failed")
            return jsonify({"error": "The scan could not be analyzed. Try again."}), 500

    @app.post("/api/upload")
    def upload():
        uploaded = request.files.get("qr_image")
        if not uploaded or not uploaded.filename:
            flash("Choose a QR image first.", "error")
            return redirect(url_for("index"))
        suffix = Path(secure_filename(uploaded.filename)).suffix.lower()
        if suffix not in ALLOWED_EXTENSIONS:
            flash("Unsupported image type. Use PNG, JPG, JPEG, WEBP or BMP.", "error")
            return redirect(url_for("index"))
        try:
            raw = uploaded.read(MAX_UPLOAD_BYTES + 1)
            if len(raw) > MAX_UPLOAD_BYTES:
                flash("Image is too large. Maximum size is 5 MB.", "error")
                return redirect(url_for("index"))
            image = Image.open(io.BytesIO(raw))
            image.verify()
            image = Image.open(io.BytesIO(raw)).convert("RGB")
            if image.width > 5000 or image.height > 5000:
                flash("Image dimensions are too large.", "error")
                return redirect(url_for("index"))
            content = decode_qr_image(image)
            if not content:
                flash("No QR code was detected in that image.", "error")
                return redirect(url_for("index"))
            result = process_content(content, "image_upload")
            return render_template("result.html", result=result)
        except (UnidentifiedImageError, OSError, ValueError):
            flash("The uploaded file is not a valid supported image.", "error")
            return redirect(url_for("index"))
        except Exception:
            app.logger.exception("Image scan failed")
            flash("The image could not be processed. Try another image.", "error")
            return redirect(url_for("index"))

    @app.get("/history")
    def history():
        return render_template("history.html", scans=list_scans(app.config["DATABASE"], limit=100))

    @app.get("/scan/<int:scan_id>")
    def scan_detail(scan_id):
        record = get_scan(app.config["DATABASE"], scan_id)
        if not record:
            return render_template("not_found.html"), 404
        return render_template("history_detail.html", record=record)

    @app.get("/certificate/<int:scan_id>")
    def certificate(scan_id):
        record = get_scan(app.config["DATABASE"], scan_id)
        if not record:
            return render_template("not_found.html"), 404
        return render_template("certificate.html", record=record)

    @app.get("/report/<int:scan_id>.json")
    def download_report(scan_id):
        record = get_scan(app.config["DATABASE"], scan_id)
        if not record:
            return jsonify({"error": "Report not found."}), 404
        report = {
            "scan_id": record["id"], "created_at": record["created_at"],
            "source": record["source"], "content": record["content"],
            "result": record["result"]
        }
        data = io.BytesIO(json_bytes(report))
        return send_file(data, mimetype="application/json", as_attachment=True,
                         download_name=f"qr-shield-report-{scan_id}.json")

    @app.errorhandler(413)
    def too_large(_error):
        flash("Image is too large. Maximum size is 5 MB.", "error")
        return redirect(url_for("index"))

    return app

def json_bytes(value):
    import json
    return json.dumps(value, indent=2, ensure_ascii=False).encode("utf-8")

app = create_app()

if __name__ == "__main__":
    # Local development only. Do not expose Flask's development server to the internet.
    app.run(host="127.0.0.1", port=5000, debug=False)
