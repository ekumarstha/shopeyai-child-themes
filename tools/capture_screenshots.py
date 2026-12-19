#!/usr/bin/env python3
"""Capture real demo-store screenshots for the child themes.

Each template demo (https://<template>.shopeyai.com/) is rendered
headlessly at 1200x900 (WordPress theme screenshot size) and saved to
assets/screenshots/<theme-slug>.png; tools/generate.py copies it to
the theme's screenshot.png. Covers ALL 45 templates: the 44 child
themes in this repo plus Sports Modern (myecommercey-sports, own
repo — its capture is also copied to ../myecommercey-sports/
screenshot.png when that repo is present). Theme screenshots must
be real demo homepages, never palette placeholders, so the landing
/ theme picker shows the actual ready template.

Exact steps after the demo sites are created (and after any
header/design change):
    python3 tools/capture_screenshots.py --check   # what is missing
    python3 tools/capture_screenshots.py           # capture all 45
    SHOPEYAI_REQUIRE_REAL_SCREENSHOTS=1 python3 tools/generate.py
    # bump VERSION in tools/generate.py, repackage ZIPs, redeploy
    # (Sports: bump + package myecommercey-sports too)

--check needs no browser: it lists templates whose capture is
missing or whose theme screenshot.png is not the real capture
(palette placeholder still in place), and exits 1 if any remain.
Capture validates each demo: HTTP < 400, PNG >= 20 KB at 1200x900,
no placeholder/coming-soon text, non-blank image variance.

Requires playwright + chromium:
    pip install playwright && python -m playwright install chromium
Usage: python3 tools/capture_screenshots.py [--check] [slug ...]
"""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "screenshots")
UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


# Sports Modern lives in its own repo but is one of the 45 demos.
EXTRA_SLUGS = ["shopeyai-sports-modern"]
SPORTS_SCREENSHOT = os.path.join(
    os.path.dirname(ROOT), "myecommercey-sports", "screenshot.png"
)
PLACEHOLDER_MARKERS = ("coming soon", "placeholder", "lorem ipsum",
                       "under construction", "demo not available")


def all_slugs():
    slugs = sorted(
        d
        for d in os.listdir(ROOT)
        if d.startswith("shopeyai-") and os.path.isdir(os.path.join(ROOT, d))
    )
    return slugs + [s for s in EXTRA_SLUGS if s not in slugs]


def demo_url(slug):
    tid = slug.replace("shopeyai-", "", 1)
    return "https://" + tid.replace("-", "") + ".shopeyai.com/"


def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def check():
    """List templates without a real capture in place. Returns the
    number of problems (0 = all 45 real)."""
    problems = []
    for slug in all_slugs():
        capture = os.path.join(OUT, slug + ".png")
        if not os.path.isfile(capture):
            problems.append("%s: no capture (%s) — demo %s"
                            % (slug, capture, demo_url(slug)))
            continue
        if slug in EXTRA_SLUGS:
            target = SPORTS_SCREENSHOT
        else:
            target = os.path.join(ROOT, slug, "screenshot.png")
        if not os.path.isfile(target):
            problems.append("%s: capture exists but %s missing" % (slug, target))
        elif file_hash(capture) != file_hash(target):
            problems.append(
                "%s: screenshot.png is not the real capture "
                "(palette placeholder?) — regenerate" % slug)
    for problem in problems:
        print("MISSING", problem)
    print("real demo screenshots: %d/45" % (45 - len(problems)))
    return len(problems)


def validate_capture(path, title, body):
    """Return a failure reason or None."""
    if os.path.getsize(path) < 20000:
        return "png too small (%d bytes)" % os.path.getsize(path)
    text = (title + " " + body).lower()
    for marker in PLACEHOLDER_MARKERS:
        if marker in text:
            return "placeholder text %r on demo" % marker
    try:
        from PIL import Image

        img = Image.open(path).convert("L")
        if img.size != (1200, 900):
            return "wrong size %s" % (img.size,)
        pixels = list(img.resize((60, 45)).getdata())
        mean = sum(pixels) / len(pixels)
        variance = sum((p - mean) ** 2 for p in pixels) / len(pixels)
        if variance < 50:
            return "near-blank image (variance %.1f)" % variance
    except ImportError:
        pass  # PIL optional; size/status checks already applied
    return None


def start_chain_proxy(raw):
    """Local CONNECT/HTTP proxy forwarding to the env egress proxy
    with preemptive basic auth. Returns the local port."""
    import base64
    import socket
    import threading
    from urllib.parse import urlparse

    u = urlparse(raw)
    auth = base64.b64encode(
        ("%s:%s" % (u.username, u.password or "")).encode()
    ).decode()
    upstream = (socket.gethostbyname(u.hostname), u.port)

    def relay(a, b):
        try:
            while True:
                data = a.recv(65536)
                if not data:
                    break
                b.sendall(data)
        except OSError:
            pass
        finally:
            for sock in (a, b):
                try:
                    sock.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass

    def handle(client):
        try:
            data = b""
            while b"\r\n\r\n" not in data:
                chunk = client.recv(65536)
                if not chunk:
                    return
                data += chunk
            head, rest = data.split(b"\r\n\r\n", 1)
            lines = [
                line
                for line in head.split(b"\r\n")
                if not line.lower().startswith(b"proxy-authorization:")
            ]
            lines.append(("Proxy-Authorization: Basic " + auth).encode())
            up = socket.create_connection(upstream, timeout=20)
            up.sendall(b"\r\n".join(lines) + b"\r\n\r\n" + rest)
            threading.Thread(target=relay, args=(client, up), daemon=True).start()
            relay(up, client)
        except OSError:
            try:
                client.close()
            except OSError:
                pass

    srv = socket.socket()
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 0))
    srv.listen(50)

    def serve():
        while True:
            client, _ = srv.accept()
            threading.Thread(target=handle, args=(client,), daemon=True).start()

    threading.Thread(target=serve, daemon=True).start()
    return srv.getsockname()[1]


def main():
    if "--check" in sys.argv[1:]:
        sys.exit(1 if check() else 0)
    from playwright.sync_api import sync_playwright

    slugs = sys.argv[1:] or all_slugs()
    os.makedirs(OUT, exist_ok=True)
    failures = []
    # VM egress goes through an authenticated proxy (env) that
    # Chromium cannot auth to directly, so chain a tiny local proxy
    # that adds the Proxy-Authorization header preemptively.
    proxy = None
    raw = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
    if raw:
        proxy = {"server": "http://127.0.0.1:%d" % start_chain_proxy(raw)}
    # If the installed Playwright expects a different browser build
    # than the one in ~/.cache/ms-playwright, use the newest cached
    # Chromium binary directly instead of failing to launch.
    import glob

    exe = None
    candidates = sorted(
        glob.glob(
            os.path.expanduser(
                "~/.cache/ms-playwright/chromium_headless_shell-*/"
                "chrome-headless-shell-linux64/chrome-headless-shell"
            )
        )
        + glob.glob(
            os.path.expanduser(
                "~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome"
            )
        )
    )
    if candidates:
        exe = candidates[-1]
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(args=["--no-sandbox"], proxy=proxy)
        except Exception:
            if not exe:
                raise
            browser = pw.chromium.launch(
                args=["--no-sandbox"], proxy=proxy, executable_path=exe
            )
        ctx = browser.new_context(
            viewport={"width": 1200, "height": 900},
            device_scale_factor=1,
            user_agent=UA,
            ignore_https_errors=True,  # egress proxy TLS interception
        )
        page = ctx.new_page()
        for slug in slugs:
            url = demo_url(slug)
            path = os.path.join(OUT, slug + ".png")
            try:
                resp = None
                for attempt in range(3):
                    try:
                        resp = page.goto(url, wait_until="commit", timeout=60000)
                        break
                    except Exception:
                        if attempt == 2:
                            raise
                        page.wait_for_timeout(5000)
                try:
                    page.wait_for_load_state("domcontentloaded", timeout=30000)
                except Exception:
                    pass
                page.wait_for_timeout(4000)
                try:
                    page.wait_for_load_state("networkidle", timeout=8000)
                except Exception:
                    pass  # analytics/long-poll keeps network busy
                page.wait_for_timeout(1000)
                title = page.title()
                body = page.inner_text("body")[:400].replace("\n", " ")
                page.screenshot(path=path)
                size = os.path.getsize(path)
                print(
                    "%s %s status=%s bytes=%d title=%r"
                    % (slug, url, resp.status if resp else "?", size, title)
                )
                print("   body:", body[:160])
                reason = None
                if not resp or resp.status >= 400:
                    reason = "http status %s" % (resp.status if resp else "?")
                else:
                    reason = validate_capture(path, title, body)
                if reason:
                    print("   INVALID:", reason)
                    failures.append(slug)
                elif slug in EXTRA_SLUGS and os.path.isdir(
                    os.path.dirname(SPORTS_SCREENSHOT)
                ):
                    import shutil

                    shutil.copyfile(path, SPORTS_SCREENSHOT)
                    print("   copied to", SPORTS_SCREENSHOT)
            except Exception as exc:  # keep capturing the rest
                print(slug, url, "FAILED", exc)
                failures.append(slug)
        browser.close()
    if failures:
        print("FAILURES:", ", ".join(failures))
        sys.exit(1)
    print("captured:", len(slugs))


if __name__ == "__main__":
    main()
