(() => {
  const video  = document.getElementById("camera");
  if (!video) return;                          // not on the scanner page

  const start  = document.getElementById("start-camera");
  const stop   = document.getElementById("stop-camera");
  const status = document.getElementById("camera-status");
  const output = document.getElementById("scan-result");

  let stream    = null;
  let detector  = null;   // BarcodeDetector instance (Chromium)
  let scanning  = false;
  let canvas    = null;   // off-screen canvas for jsQR path
  let ctx       = null;
  let lastValue = "";
  let lastSentAt = 0;

  // ── Status helper ──────────────────────────────────────────────────────────

  function setStatus(msg, isError) {
    status.textContent = msg;
    status.style.color = isError ? "#c0392b" : "";
  }

  // ── Stop camera & reset UI ─────────────────────────────────────────────────

  function stopCamera() {
    scanning = false;
    if (stream) stream.getTracks().forEach(t => t.stop());
    stream = null;
    video.srcObject = null;
    start.disabled = false;
    stop.disabled  = true;
    setStatus("Camera stopped. No video was recorded.");
  }

  // ── Send QR value to backend & render result ───────────────────────────────

  async function analyze(value) {
    const now = Date.now();
    // Debounce: skip if same value within 5 s
    if (value === lastValue && now - lastSentAt < 5000) return;
    lastValue  = value;
    lastSentAt = now;
    setStatus("QR detected — analyzing…");

    try {
      const res  = await fetch("/api/scan-text", {
        method:  "POST",
        headers: { "Content-Type": "application/json" },
        body:    JSON.stringify({ content: value }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Analysis failed.");

      output.classList.remove("hidden");
      output.innerHTML = "";

      const h = document.createElement("h2");
      h.textContent = `Result: ${data.risk_level}  (${data.risk_score}/100)`;

      const decoded = document.createElement("p");
      decoded.textContent = `Decoded: ${data.original_content}`;

      const ul = document.createElement("ul");
      (data.findings || []).forEach(f => {
        const li = document.createElement("li");
        li.textContent = `[${f.severity.toUpperCase()}] ${f.title} — ${f.detail}`;
        ul.appendChild(li);
      });

      const warn = document.createElement("p");
      warn.textContent = "Do not open the link unless you have independently verified it.";

      const a = document.createElement("a");
      a.href = `/scan/${data.scan_id}`;
      a.textContent = "View full report →";

      output.append(h, decoded, ul, warn, a);
      setStatus("Analysis complete. Camera still active.");
    } catch (err) {
      setStatus("Analysis error: " + err.message, true);
    }
  }

  // ── Scan loop: BarcodeDetector (Chrome / Edge) ─────────────────────────────

  async function loopNative() {
    if (!scanning) return;
    try {
      const codes = await detector.detect(video);
      if (codes.length && codes[0].rawValue) {
        await analyze(codes[0].rawValue);
      }
    } catch (_) { /* transient frame errors — continue */ }
    if (scanning) requestAnimationFrame(loopNative);
  }

  // ── Scan loop: jsQR canvas (Firefox / Safari / older Chromium) ────────────

  function loopCanvas() {
    if (!scanning) return;
    try {
      if (video.readyState >= video.HAVE_ENOUGH_DATA &&
          video.videoWidth > 0 && video.videoHeight > 0) {
        canvas.width  = video.videoWidth;
        canvas.height = video.videoHeight;
        ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
        const imgData = ctx.getImageData(0, 0, canvas.width, canvas.height);
        // Try normal orientation first, then inverted (white-on-black QR codes)
        const code =
          window.jsQR(imgData.data, imgData.width, imgData.height, { inversionAttempts: "attemptBoth" });
        if (code && code.data) {
          analyze(code.data).catch(() => {});
        }
      }
    } catch (_) { /* transient errors — continue */ }
    if (scanning) requestAnimationFrame(loopCanvas);
  }

  // ── Start camera ───────────────────────────────────────────────────────────

  start.addEventListener("click", async () => {

    // Secure-context guard (localhost counts as secure)
    if (!navigator.mediaDevices?.getUserMedia) {
      setStatus(
        "Camera unavailable. Open this page over localhost or HTTPS.",
        true
      );
      return;
    }

    setStatus("Requesting camera permission…");
    start.disabled = true;

    // 1. Get camera stream
    try {
      stream = await navigator.mediaDevices.getUserMedia({
        video: {
          facingMode: { ideal: "environment" },
          width:  { ideal: 1280 },
          height: { ideal: 720 },
        },
        audio: false,
      });
    } catch (err) {
      start.disabled = false;
      if (err.name === "NotAllowedError" || err.name === "PermissionDeniedError") {
        setStatus(
          "Permission denied. Click the camera icon in the address bar → Allow, then try again.",
          true
        );
      } else if (err.name === "NotFoundError" || err.name === "DevicesNotFoundError") {
        setStatus("No camera found on this device.", true);
      } else if (err.name === "NotReadableError" || err.name === "TrackStartError") {
        setStatus("Camera is in use by another app. Close it and try again.", true);
      } else {
        setStatus("Camera error: " + (err.message || err.name), true);
      }
      return;
    }

    // 2. Attach stream to <video> and play
    video.srcObject = stream;
    try {
      await video.play();
    } catch (err) {
      stopCamera();
      setStatus("Could not start video playback: " + err.message, true);
      return;
    }

    scanning = true;
    stop.disabled = false;

    // 3. Choose decode strategy
    if ("BarcodeDetector" in window) {
      try {
        const fmts = await BarcodeDetector.getSupportedFormats();
        if (fmts.includes("qr_code")) {
          detector = new BarcodeDetector({ formats: ["qr_code"] });
          setStatus("Camera active (native detector). Point at a QR code.");
          requestAnimationFrame(loopNative);
          return;
        }
      } catch (_) { /* fall through to jsQR */ }
    }

    // jsQR fallback — was loaded as a <script> tag in base.html
    if (typeof window.jsQR === "function") {
      canvas = document.createElement("canvas");
      ctx    = canvas.getContext("2d");
      setStatus("Camera active. Point it at a QR code.");
      requestAnimationFrame(loopCanvas);
      return;
    }

    // Neither strategy available
    stopCamera();
    setStatus(
      "QR scanning is not supported in this browser. Please upload a QR image instead.",
      true
    );
  });

  stop.addEventListener("click", stopCamera);

  // Release camera if user navigates away
  window.addEventListener("pagehide", stopCamera);
  window.addEventListener("beforeunload", stopCamera);
})();
