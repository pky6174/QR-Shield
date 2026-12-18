from src.analyzer import analyze_content, normalize_url

def test_https_url_has_no_basic_warning():
    result = analyze_content("https://example.com")
    assert result["content_type"] == "url"
    assert result["domain"] == "example.com"
    assert result["risk_level"] == "No basic warning"

def test_http_url_gets_warning():
    result = analyze_content("http://example.com")
    assert any("HTTPS" in item["title"] for item in result["findings"])

def test_non_url_is_text():
    result = analyze_content("Hello from QR Shield")
    assert result["content_type"] == "text"
    assert result["normalized_url"] is None

def test_invalid_scheme_is_not_web_url():
    assert normalize_url("javascript:alert(1)") is None

def test_url_with_userinfo_gets_warning():
    result = analyze_content("https://trusted.example@evil.example/login")
    assert any(item["severity"] == "high" for item in result["findings"])
