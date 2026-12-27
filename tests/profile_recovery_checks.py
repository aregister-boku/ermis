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

    def load(raw):
        p.evaluate("raw => localStorage.setItem(KEY,raw)", raw)
        p.reload()
        assert p.evaluate("localStorage.getItem(KEY)") == raw
        expect(p.locator("#restore")).to_be_disabled()
        expect(p.locator("#recoveryPanel")).to_be_visible()

    def download(raw):
        with p.expect_download() as pending:
            p.locator("#downloadOriginal").click()
        assert pending.value.path().read_bytes() == raw.encode()

    load('{"events":[')
    expect(repair).to_be_hidden()
    download('{"events":[')
    load(damaged)
    expect(repair).to_be_disabled()
    expect(p.locator("#recoverySummary")).to_contain_text("518 → 517")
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
        assert p.evaluate("localStorage.getItem(KEY)") == damaged
        p.reload()
    download(damaged)
    p.evaluate("localStorage.setItem(KEY,'newer')")
    repair.click()
    expect(p.locator("#recoveryStatus")).to_contain_text("another tab")
    assert p.evaluate("localStorage.getItem(KEY)") == "newer"

    conflict = dict(profile["events"][0], grade="incorrect")
    load(json.dumps(dict(profile, events=[*profile["events"], conflict], lessons=[dict(lesson, privateNote=42)])))
    expect(p.locator("#recoverySummary")).to_contain_text("518 → 516")
    expect(p.locator("#recoverySummary")).to_contain_text("only in the original: 3")
    load(damaged)
    download(damaged)
    with p.expect_navigation():
        repair.click()
    expect(p.locator("#recoveryPanel")).to_be_hidden()
    value = p.evaluate("JSON.parse(localStorage.getItem(KEY))")
    assert value["recoveryOriginals"] == [damaged]
    assert value["events"] == profile["events"]
    assert value["lessons"] == [dict(lesson, privateNote="")]
    assert len(value["earnedBadges"]) == 9 and {"course", "home"} <= set(value["earnedBadges"])
    assert p.evaluate("mergedBackup(S,defaultState()).result.recoveryOriginals") == [damaged]
    p.evaluate("raw => localStorage.setItem(KEY,raw)", json.dumps(dict(profile, lessons=[lesson])))
    p.reload()
    assert p.evaluate("JSON.parse(localStorage.getItem(KEY)).lessons") == [dict(lesson, privateNote="")]
    assert not errors, errors
    context.close()
    print("PASS B1 protected restore, download, quota, stale write, conflict, awards and legacy lessons")
