import io

def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    # The brand renders as "QR <b>SHIELD</b>" in the template; check for the
    # wrapping tag rather than the plain-text concatenation which never appears.
    assert b"<b>SHIELD</b>" in response.data

def test_scan_text_requires_content(client):
    response = client.post("/api/scan-text", json={"content": ""})
    assert response.status_code == 400

def test_scan_text_analyzes_url(client, monkeypatch):
    import app as app_module
    monkeypatch.setattr(app_module, "check_url_reputation", lambda _url: {
        "provider": "Offline mode", "verdict": "not_checked",
        "details": "No key configured."
    })
    response = client.post("/api/scan-text", json={"content": "https://example.com"})
    assert response.status_code == 200
    assert response.json["domain"] == "example.com"
    assert isinstance(response.json["scan_id"], int)
    assert response.json["scan_id"] >= 1

def test_rejects_unsupported_upload(client):
    response = client.post("/api/upload", data={
        "qr_image": (io.BytesIO(b"not an image"), "payload.exe")
    }, content_type="multipart/form-data", follow_redirects=True)
    assert response.status_code == 200
    assert b"Unsupported image type" in response.data

def test_history_page_loads(client):
    assert client.get("/history").status_code == 200
