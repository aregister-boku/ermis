"""Published bundle verification with isolated synthetic profiles and GET/HEAD only."""
import hashlib
import time
import re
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
        files = ["index.html","conversation/index.html","conversation/ui.mjs","real-life.js"]
        if target:
            files += ["manifest.webmanifest", "ermis-180.png", "ermis-192.png", "ermis-512.png"]
        for path in files:
            expected = (root / target / path).read_bytes()
            digest = hashlib.sha256(expected).hexdigest()
            url = base + ("" if path=="index.html" else path)
            for address in (url+"?verify="+digest[:12], url):
                for attempt in range(12):
                    response = ctx.request.get(address, max_redirects=0)
                    actual = response.body()
                    print(address, response.status, hashlib.sha256(actual).hexdigest(), "expected", digest, "age", response.headers.get("age"), flush=True)
                    if response.status == 200 and actual == expected:
                        break
                    if attempt < 11:
                        time.sleep(25)
                assert response.status == 200 and actual == expected, "Wait for Pages deployment and rerun"
        page = ctx.new_page()
        page.goto(base)
        print(page.locator(".release-version").inner_text(),flush=True)
        label = re.search(r'<span class="release-version">([^<]+)</span>', (root / target / "index.html").read_text()).group(1)
        expect(page.locator(".release-version")).to_have_text(label)
        expect(page.locator("#tab-dashboard")).to_have_accessible_name("Progress")
        expect(page.locator("#help #releaseNotes")).to_contain_text("What’s new")
        if target:
            expect(page.locator('link[rel="manifest"]')).to_have_attribute("href", "manifest.webmanifest")
            page.locator("#iphoneTip").click()
            expect(page.locator("#iphoneGuide")).to_contain_text("Back up before switching")
            page.locator("#iphoneGuide button").click()
            expect(page.locator("#backupHeading")).to_be_focused()
            assert page.evaluate("badgeBackupReminder().includes('Back up progress')")
            print("PASS staging Home Screen tip, manifest, icons, backup controls",flush=True)
        else:
            expect(page.locator("#iphoneTip")).to_have_count(0)
            expect(page.locator('link[rel="manifest"]')).to_have_count(0)
        page.goto(base+"conversation/index.html")
        page.get_by_role("button",name="Start conversation").click()
        for _ in range(4):
            page.locator("#skip").click()
        expect(page.locator("#reviewStats")).to_contain_text("0 of 4 turns answered · 4 skipped")
        ctx.close()
        check_profile_recovery(browser, origin, base)
        print("PASS published",base,flush=True)
    browser.close()
