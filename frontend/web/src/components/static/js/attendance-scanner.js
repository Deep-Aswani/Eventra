(() => {
  const video = document.querySelector("#ticket-camera");
  const start = document.querySelector("#start-camera");
  const stop = document.querySelector("#stop-camera");
  const cameraStatus = document.querySelector("#camera-status");
  const result = document.querySelector("#scan-result");
  const csrf = document.querySelector("#csrf-source input[name=csrfmiddlewaretoken]").value;
  let stream;
  let detector;
  let active = false;
  let busy = false;

  function showResult(data) {
    result.className = `scanner-result ${data.ok ? "result-success" : data.code === "VERIFYING" ? "result-pending" : "result-error"}`;
    result.replaceChildren();
    const heading = document.createElement("h2");
    heading.textContent = data.code;
    const message = document.createElement("p");
    message.textContent = data.message;
    result.append(heading, message);
  }

  async function submitCode(code) {
    if (busy) return;
    busy = true;
    showResult({ok: false, code: "VERIFYING", message: "Checking ticket and event details..."});
    try {
      const response = await fetch(window.location.pathname + "verify/", {
        method: "POST",
        headers: {"Content-Type": "application/json", "X-CSRFToken": csrf},
        body: JSON.stringify({code}),
        credentials: "same-origin",
      });
      const data = await response.json();
      showResult(data);
      if (data.ok) stopCamera();
    } catch {
      showResult({ok: false, code: "ERROR", message: "Could not contact the server. Check your connection and try again."});
    } finally {
      busy = false;
    }
  }

  async function scanFrame() {
    if (!active) return;
    if (!busy && video.readyState >= HTMLMediaElement.HAVE_CURRENT_DATA) {
      try {
        const codes = await detector.detect(video);
        if (codes.length) await submitCode(codes[0].rawValue);
      } catch {
        cameraStatus.textContent = "Could not read this frame. Keep the QR code steady or use manual verification.";
      }
    }
    if (active) window.setTimeout(scanFrame, 250);
  }

  async function startCamera() {
    if (!("BarcodeDetector" in window)) {
      cameraStatus.textContent = "QR scanning is not supported by this browser. Use manual verification.";
      return;
    }
    if (!navigator.mediaDevices?.getUserMedia) {
      cameraStatus.textContent = "Camera access is unavailable. Open this page over HTTPS or use manual verification.";
      return;
    }
    try {
      detector = new BarcodeDetector({formats: ["qr_code"]});
      stream = await navigator.mediaDevices.getUserMedia({video: {facingMode: {ideal: "environment"}}, audio: false});
      video.srcObject = stream;
      await video.play();
      active = true;
      start.disabled = true;
      stop.disabled = false;
      cameraStatus.textContent = "Camera ready. Hold a ticket QR code in view.";
      scanFrame();
    } catch (error) {
      cameraStatus.textContent = error.name === "NotAllowedError" ? "Camera permission was denied. Allow camera access in browser settings, or use manual verification." : "Could not start the camera. Check browser permissions or use manual verification.";
      stopCamera();
    }
  }

  function stopCamera() {
    active = false;
    stream?.getTracks().forEach(track => track.stop());
    stream = null;
    video.srcObject = null;
    start.disabled = false;
    stop.disabled = true;
  }

  start.addEventListener("click", startCamera);
  stop.addEventListener("click", stopCamera);
  window.addEventListener("pagehide", stopCamera);
})();
