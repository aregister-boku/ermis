"""B1 regression checks. Use a disposable profile and synthetic records only."""
import json
from playwright.sync_api import expect


def check_profile_recovery(browser, origin, base):
    context = browser.new_context(accept_downloads=True)
    context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(origin + "/") else r.abort())
    p = context.new_page()
    errors = []
    p.on("pageerror", lambda error: errors.append(str(error)))
    p.on("dialog", lambda dialog: dialog.accept())
    p.goto(base)
    profile = p.evaluate("""() => {
      const x = JSON.parse(localStorage.getItem(KEY));
      x.events = seed.filter(q=>!q.preview).map((q,i)=>({
        id:'test'+i, item:q.id, grade:'correct', phase:'independent', help:'',
        date:'2025-01-01', time:'2025-01-01T10:00:00Z'
      }));
      x.earnedBadges = ['course','home'];
      return x;
    }""")
    assert len(profile["events"]) == 517
    lesson = dict(id="lesson1", title="Αθήνα", topics="Travel", changes="", review="", skills=[], date="2025-01-01")
    damaged = json.dumps(dict(profile, events=profile["events"] + profile["events"][:1], lessons=[lesson]), ensure_ascii=False)
    repair = p.locator("#recoverProfile")
    candidate = "/staging/independent/" in base

    support = "mailto:register.andrea@gmail.com"
    if candidate:
        expect(p.locator("#supportHelp a")).to_have_attribute("href", support)
        expect(p.locator("#supportHelp a")).to_contain_text(support.removeprefix("mailto:"))

    def finish_recovery(count):
        if candidate:
            repair.click()
            expect(p.locator("#recoveryTitle")).to_have_text("Progress recovered")
            expect(p.locator("#recoveryTitle")).to_be_focused()
            expect(p.locator("#recoverySummary")).to_contain_text(f"Saved on this device: {count}")
            expect(repair).to_be_hidden()
            with p.expect_navigation():
                p.get_by_role("button", name="Continue to Ermis").click()
        else:
            with p.expect_navigation():
                repair.click()
        expect(p.locator("#recoveryPanel")).to_be_hidden()


    def load(raw):
        p.evaluate("raw => localStorage.setItem(KEY,raw)", raw)
        p.reload()
        assert p.evaluate("localStorage.getItem(KEY)") == raw
        expect(p.locator("#restore")).to_be_disabled()
        expect(p.locator("#recoveryPanel")).to_be_visible()
        expect(p.locator("#recoveryTitle")).not_to_have_text("Progress recovered")

    def download(raw):
        with p.expect_download() as pending:
            p.locator("#downloadOriginal").click()
        assert pending.value.path().read_bytes() == raw.encode()

    load('{"events":[')
    expect(repair).to_be_hidden()
    download('{"events":[')
    load(damaged)
    expect(repair).to_be_disabled()
    expect(p.locator("#recoverySummary")).to_contain_text("We can recover 517 answers, 1 lesson." if candidate else "518 → 517")
    p.evaluate("""async () => {
      const other = {...defaultState(), bank:[], events:[{id:'other',item:'x',date:'2025-01-01',grade:'correct'}]};
      await restoreBackup({target:{files:[{text:async()=>JSON.stringify(other)}]}});
    }""")
    assert p.evaluate("localStorage.getItem(KEY)") == damaged
    for stub in ("() => {throw new DOMException('Full','QuotaExceededError')}", "() => {}"):
        download(damaged)
        p.evaluate("() => { Storage.prototype.setItem = " + stub + "; }")
        repair.click()
        expect(p.locator("#recoveryStatus")).to_contain_text("could not be verified")
        expect(p.locator("#recoveryTitle")).not_to_have_text("Progress recovered")
        assert p.evaluate("localStorage.getItem(KEY)") == damaged
        p.reload()
    download(damaged)
    p.evaluate("localStorage.setItem(KEY,'newer')")
    repair.click()
    expect(p.locator("#recoveryStatus")).to_contain_text("another tab")
    assert p.evaluate("localStorage.getItem(KEY)") == "newer"

    conflict = dict(profile["events"][0], grade="incorrect")
    load(json.dumps(dict(profile, events=[*profile["events"], conflict], lessons=[dict(lesson, privateNote=42)])))
    expect(p.locator("#recoverySummary")).to_contain_text("We can recover 516 answers" if candidate else "518 → 516")
    expect(p.locator("#recoverySummary")).to_contain_text("3 invalid or conflicting records stay only in the original file." if candidate else "only in the original: 3")
    load(damaged)
    download(damaged)
    finish_recovery("517 answers")
    value = p.evaluate("JSON.parse(localStorage.getItem(KEY))")
    assert value["recoveryOriginals"] == [damaged]
    assert value["events"] == profile["events"]
    assert value["lessons"] == [dict(lesson, privateNote="")]
    assert len(value["earnedBadges"]) == 9 and {"course", "home"} <= set(value["earnedBadges"])
    assert p.evaluate("mergedBackup(S,defaultState()).result.recoveryOriginals") == [damaged]
    p.evaluate("raw => localStorage.setItem(KEY,raw)", json.dumps(dict(profile, lessons=[lesson])))
    p.reload()
    assert p.evaluate("JSON.parse(localStorage.getItem(KEY)).lessons") == [dict(lesson, privateNote="")]
    assert p.evaluate("JSON.parse(localStorage.getItem(KEY)).recoveryOriginals") == [json.dumps(dict(profile, lessons=[lesson]))]

    # Exercise real saved state generated by older releases. Only the synthetic
    # damage is injected. The hosted check never loads historical code.
    if origin.startswith("http://127.0.0.1:"):
        import subprocess
        from pathlib import Path
        for version, commit in (("1.18.1", "2a75b05489f743518ebbfb8f2037e27466e9002a"),
                                ("1.25.0", "41e2ea7f6cfa6dd2bb3137baf264c2fdb8ee6d8e")):
            html = subprocess.check_output(["git", "show", commit + ":index.html"],
                                           cwd=Path(__file__).resolve().parents[1])
            old = browser.new_page()
            url = origin + "/prior-production.html"
            old.route("**/*", lambda r: r.fulfill(content_type="text/html; charset=utf-8", body=html)
                      if r.request.url == url else r.abort())
            old.goto(url)
            expect(old.locator(".release-version")).to_contain_text("v" + version)
            old.evaluate("ermisAnalytics.choose(false)")
            old.get_by_role("button", name="Practice", exact=True).click()
            old.locator("#mode").select_option("topic-body")
            old.locator("#limit").select_option("5")
            old.locator("#sessionStart").click()
            old.wait_for_function("!!session && !!current && !startingPractice")
            old.locator("#answer").fill(old.evaluate("current.q.answers[0]"))
            old.locator("#submitAnswer").click()
            old.wait_for_function("checked")
            legacy = old.evaluate("JSON.parse(localStorage.getItem(KEY))")
            old.close()
            assert len(legacy["events"]) == 1

            for raw in (json.dumps(legacy)[:-5], json.dumps({k:v for k,v in legacy.items() if k != "sessions"})):
                load(raw)
                expect(repair).to_be_hidden()
                expect(p.locator("#recoveryHelp")).to_contain_text("private notes")
                expect(p.locator("#recoveryHelp a")).to_contain_text("Andrea Register")
                expect(p.locator("#recoveryHelp a")).to_have_attribute("href", support if candidate else "https://github.com/aregister-boku/ermis/issues/new?title=Progress%20recovery%20help")
                download(raw)
                assert p.evaluate("localStorage.getItem(KEY)") == raw
                expect(p.locator("#backupStatus")).to_be_empty()

            raw = json.dumps(dict(legacy, events=legacy["events"] * 2, lessons=[lesson]))
            load(raw)
            expect(p.locator("#recoverySummary")).to_contain_text("We can recover 1 answer, 1 lesson. One exact duplicate will be counted only once." if candidate else "Answers 2 → 1")
            download(raw)
            p.evaluate("() => { Storage.prototype.setItem = () => {}; }")
            repair.click()
            expect(p.locator("#recoveryStatus")).to_contain_text("could not be verified")
            expect(p.locator("#backupStatus")).to_be_empty()
            assert p.evaluate("localStorage.getItem(KEY)") == raw
            p.reload()
            download(raw)
            finish_recovery("1 answer, 1 lesson")
            fixed = p.evaluate("JSON.parse(localStorage.getItem(KEY))")
            assert fixed["events"] == legacy["events"] and fixed["sessions"] == legacy["sessions"]
            assert fixed["lessons"] == [dict(lesson, privateNote="")]
            assert fixed["recoveryOriginals"] == [raw]
            assert set(legacy.get("earnedBadges", [])) <= set(fixed["earnedBadges"])
            print(f"PASS v{version} → staging: duplicate, malformed JSON, missing fields, interrupted write and raw original")
    assert not errors, errors
    context.close()
    print("PASS B1 protected restore, download, quota, stale write, conflict, awards and legacy lessons")
