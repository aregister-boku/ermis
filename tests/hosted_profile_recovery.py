"""Exercise B1 on the published independent candidate. Only disposable browser profiles."""
import hashlib
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from profile_recovery_checks import check_profile_recovery

origin = "https://aregister-boku.github.io"
base = origin + "/ermis/staging/independent/"
expected = (Path(__file__).resolve().parents[1] / "staging/independent/index.html").read_bytes()
digest = hashlib.sha256(expected).hexdigest()
with sync_playwright() as pw:
    browser = getattr(pw, os.environ.get("ERMIS_BROWSER", "chromium")).launch()
    for url in (base, base + "?b1=" + digest[:12]):
        response = browser.new_context().request.get(url, max_redirects=0)
        actual = response.body()
        print(url, response.status, hashlib.sha256(actual).hexdigest(), "expected", digest, flush=True)
        assert response.status == 200 and actual == expected, "Wait for independent Pages deployment and rerun"
    check_profile_recovery(browser, origin, base)
    browser.close()
