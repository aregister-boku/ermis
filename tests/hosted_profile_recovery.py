"""Published bundle verification with isolated synthetic profiles and GET/HEAD only."""
import hashlib
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from profile_recovery_checks import check_profile_recovery

root = Path(__file__).resolve().parents[1]
origin = "https://aregister-boku.github.io"
targets = ["", "staging/independent/"]
with sync_playwright() as pw:
    browser = getattr(pw, os.environ.get("ERMIS_BROWSER", "chromium")).launch()
    for target in targets:
        base = origin + "/ermis/" + target
        ctx = browser.new_context(service_workers="block")
        ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) and r.request.method in ("GET","HEAD") else r.abort())
        for path in ["index.html","conversation/index.html","conversation/ui.mjs","real-life.js"]:
            expected = (root / target / path).read_bytes()
            digest = hashlib.sha256(expected).hexdigest()
            url = base + ("" if path=="index.html" else path)
            for address in (url, url+"?verify="+digest[:12]):
                response = ctx.request.get(address, max_redirects=0)
                actual = response.body()
                print(address, response.status, hashlib.sha256(actual).hexdigest(), "expected", digest, flush=True)
                assert response.status == 200 and actual == expected, "Wait for Pages deployment and rerun"
        page = ctx.new_page()
        page.goto(base)
        print(page.locator(".release-version").inner_text(),flush=True)
        expect(page.locator(".release-version")).to_contain_text("Production baseline v1.26.3" if target else "v1.26.3 · Independent curriculum")
        expect(page.locator("#tab-dashboard")).to_have_accessible_name("Progress")
        expect(page.locator("#help #releaseNotes")).to_contain_text("v1.26.3")
        page.goto(base+"conversation/index.html")
        page.get_by_role("button",name="Start conversation").click()
        for _ in range(4):
            page.locator("#skip").click()
        expect(page.locator("#reviewStats")).to_contain_text("0 of 4 turns answered · 4 skipped")
        ctx.close()
        check_profile_recovery(browser, origin, base)
        print("PASS published",base,flush=True)
    browser.close()
