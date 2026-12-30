"""cdp.py - a Chrome DevTools Protocol client in the standard library, no pip install.

The HTML render core (skills/html-render-core) needs one clock and a frame-addressable page:
the renderer asks the page to move to time t, then photographs it. That is two CDP calls per
frame over a websocket, and the repository already promises "clone it, install two python
packages" (README). A node/puppeteer dependency would break that promise and would also make
the frame a function of the npm tree rather than of this repository, so the socket, the
handshake and the framing are written here instead.

Only what a render needs: launch, wait for the page, evaluate, screenshot. Nothing else.
"""
import base64
import json
import os
import secrets
import shutil
import socket
import struct
import subprocess
import tempfile
import time
import urllib.request

CHROME_CANDIDATES = [
    "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/opt/google/chrome/chrome",
]

# Flags that make two runs of the same page produce the same pixels. --disable-gpu keeps the
# compositor on the software path (the same path on both runs), --force-device-scale-factor=1
# pins the device pixel ratio, --font-render-hinting=none stops the hinting from depending on
# the session, and the rest remove first-run and background behaviour that would otherwise
# change the timing of the first frame.
FLAGS = [
    "--headless=new",
    "--no-sandbox",
    "--disable-gpu",
    "--hide-scrollbars",
    "--force-device-scale-factor=1",
    "--font-render-hinting=none",
    "--disable-lcd-text",
    "--disable-extensions",
    "--disable-background-networking",
    "--disable-default-apps",
    "--disable-sync",
    "--no-first-run",
    "--no-default-browser-check",
    "--disable-dev-shm-usage",
    "--mute-audio",
    "--run-all-compositor-stages-before-draw",
    "--disable-checker-imaging",
]


def find_chrome():
    for p in CHROME_CANDIDATES:
        if os.path.exists(p):
            return p
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    raise RuntimeError(
        "no Chrome/Chromium found; the HTML render core needs one. Looked for "
        + ", ".join(CHROME_CANDIDATES)
    )


class WebSocket:
    """The smallest client that can carry CDP: one text frame in, one text frame out."""

    def __init__(self, url, timeout=30.0):
        assert url.startswith("ws://"), url
        rest = url[len("ws://"):]
        hostport, path = rest.split("/", 1)
        path = "/" + path
        host, _, port = hostport.partition(":")
        self.sock = socket.create_connection((host, int(port or 80)), timeout=timeout)
        self.sock.settimeout(timeout)
        key = base64.b64encode(secrets.token_bytes(16)).decode()
        req = (
            f"GET {path} HTTP/1.1\r\nHost: {hostport}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("chrome closed the socket during the websocket handshake")
            buf += chunk
        head, _, self._rest = buf.partition(b"\r\n\r\n")
        if b"101" not in head.split(b"\r\n")[0]:
            raise RuntimeError("websocket handshake refused: " + head.decode("latin-1")[:200])

    def _read(self, n):
        while len(self._rest) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise RuntimeError("chrome closed the websocket")
            self._rest += chunk
        out, self._rest = self._rest[:n], self._rest[n:]
        return out

    def send(self, text):
        payload = text.encode("utf-8")
        mask = secrets.token_bytes(4)
        header = bytearray([0x81])
        n = len(payload)
        if n < 126:
            header.append(0x80 | n)
        elif n < 65536:
            header.append(0x80 | 126)
            header += struct.pack(">H", n)
        else:
            header.append(0x80 | 127)
            header += struct.pack(">Q", n)
        header += mask
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(bytes(header) + masked)

    def recv(self):
        b1, b2 = self._read(2)
        opcode = b1 & 0x0F
        n = b2 & 0x7F
        if n == 126:
            n = struct.unpack(">H", self._read(2))[0]
        elif n == 127:
            n = struct.unpack(">Q", self._read(8))[0]
        data = self._read(n)
        if opcode == 0x8:
            raise RuntimeError("chrome closed the websocket")
        if opcode == 0x9:                      # ping -> pong, so a long render does not time out
            self.sock.sendall(bytes([0x8A, 0x80]) + secrets.token_bytes(4))
            return self.recv()
        return data.decode("utf-8")

    def close(self):
        try:
            self.sock.close()
        except Exception:
            pass


class Chrome:
    """A headless Chrome with one page, addressable by time."""

    def __init__(self, width, height, timeout=60.0):
        self.width, self.height = width, height
        self.profile = tempfile.mkdtemp(prefix="mg-chrome-")
        self.binary = find_chrome()
        self.proc = subprocess.Popen(
            [self.binary] + FLAGS + [
                "--user-data-dir=" + self.profile,
                "--remote-debugging-port=0",
                f"--window-size={width},{height}",
                "about:blank",
            ],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        port = self._wait_port(timeout)
        info = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=10).read())
        page = next((t for t in info if t.get("type") == "page"), info[0])
        self.ws = WebSocket(page["webSocketDebuggerUrl"])
        self._id = 0
        self.call("Page.enable")
        self.call("Emulation.setDeviceMetricsOverride", {
            "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False,
        })
        self.call("Emulation.setDefaultBackgroundColorOverride",
                  {"color": {"r": 0, "g": 0, "b": 0, "a": 0}})

    def _wait_port(self, timeout):
        path = os.path.join(self.profile, "DevToolsActivePort")
        t0 = time.time()
        while time.time() - t0 < timeout:
            if os.path.exists(path):
                lines = open(path).read().split("\n")
                if lines and lines[0].strip():
                    return int(lines[0].strip())
            if self.proc.poll() is not None:
                raise RuntimeError("chrome exited before it opened a debugging port")
            time.sleep(0.05)
        raise RuntimeError("chrome did not open a debugging port in %.0fs" % timeout)

    def call(self, method, params=None):
        self._id += 1
        msg_id = self._id
        self.ws.send(json.dumps({"id": msg_id, "method": method, "params": params or {}}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == msg_id:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error'].get('message')}")
                return msg.get("result", {})

    def goto(self, path):
        url = "file://" + os.path.abspath(path)
        self.call("Page.navigate", {"url": url})
        # The page is ready when it says so: timeline.py sets window.MG_READY after the first
        # seek, and this waits for that flag rather than for a wall-clock guess.
        t0 = time.time()
        while time.time() - t0 < 30:
            r = self.call("Runtime.evaluate", {"expression": "window.MG_READY === true",
                                               "returnByValue": True})
            if r.get("result", {}).get("value") is True:
                return
            time.sleep(0.02)
        raise RuntimeError("the page never set MG_READY")

    def seek(self, t):
        """Move the page to t and wait for the paint that follows it.

        The wait is the renderer's, not the page's: MG.seek is still a pure function of t, and the
        engine still has no timer. Without it the screenshot occasionally caught the compositor
        mid-update and two frames of the same render differed by a few hundred pixels (measured
        30 Dec 2026: frames 127 and 133 of mg1, 203 and 853 pixels of 2,073,600). Waiting one
        animation frame after the seek makes the capture read a finished frame.
        """
        self.call("Runtime.evaluate", {
            "expression": f"window.MG.seek({t!r})", "returnByValue": True,
        })
        self.call("Runtime.evaluate", {
            "expression": "new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(1))))",
            "awaitPromise": True, "returnByValue": True,
        })

    def shot(self, fmt="jpeg", quality=94):
        """One frame. JPEG by default: a 1080x1920 PNG costs about 100 ms to encode inside Chrome
        and about 1.3 MB on disk, which is most of a render's wall time; the JPEG is 5x smaller and
        the encode is deterministic, so the frame hash still identifies the frame."""
        params = {"format": fmt, "captureBeyondViewport": False, "fromSurface": True}
        if fmt == "jpeg":
            params["quality"] = quality
        else:
            params["optimizeForSpeed"] = True
        r = self.call("Page.captureScreenshot", params)
        return base64.b64decode(r["data"])

    def close(self):
        try:
            self.ws.close()
        finally:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=10)
            except Exception:
                try:
                    self.proc.kill()
                except Exception:
                    pass
            shutil.rmtree(self.profile, ignore_errors=True)
