import functools,http.server,threading,os
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"
try:
 with sync_playwright() as p:
  browser=getattr(p,os.getenv("ERMIS_BROWSER","chromium")).launch(**({"executable_path":os.environ["ERMIS_BROWSER_EXECUTABLE"]} if os.getenv("ERMIS_BROWSER_EXECUTABLE") else {}))
  context=browser.new_context(viewport={"width":390,"height":844} if os.getenv("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
  context.route("**/*",lambda r:r.continue_() if r.request.url.startswith(origin+"/") and r.request.method in ("GET","HEAD") else r.abort())
  page=context.new_page();errors=[]
  page.on("pageerror",lambda e:errors.append(str(e)))
  page.goto(origin+("/" if os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1" else "/staging/independent/"))
  if page.locator("#moreButton").count(): page.locator("#moreButton").click()
  page.get_by_role("button",name="Reference",exact=True).click()
  expect(page.locator("#referenceCount")).to_contain_text("entries")
  print(page.locator("#referenceCount").inner_text(),flush=True)
  assert page.evaluate("referenceEntries(S.bank).length>=110")
  assert page.evaluate("referenceEntries(S.bank).every(e=>e.ids.every(id=>S.bank.some(q=>q.id===id && !q.preview && q.topic===e.topic)))")
  assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
  assert page.evaluate("(()=>{const b=[...document.querySelectorAll('#nav button')];return b.length===(document.querySelector('#moreButton')?5:8)&&b.every(x=>Math.abs(x.getBoundingClientRect().top-b[0].getBoundingClientRect().top)<1)})()")
  if page.locator("#moreButton").count():
    assert page.locator("#nav button").all_text_contents()==["Home","Practice","Lessons","Progress","More"]
    assert page.locator("#moreNav button").all_text_contents()==["Talk to Ermis","Stories","Reference","Help"]
    expect(page.locator("#moreButton")).to_have_attribute("aria-expanded","false")
    page.locator("#moreButton").press("Enter")
    page.keyboard.press("Tab")
    expect(page.locator("#tab-hermes")).to_be_focused()
    page.keyboard.press("Escape")
    expect(page.locator("#moreButton")).to_be_focused()
    expect(page.locator("#moreNav")).to_be_hidden()
    assert page.evaluate("nav.scrollWidth<=nav.clientWidth+1")
  else:
    assert page.locator("#nav button").all_text_contents()==["Home","Practice","Lessons","Talk to Ermis","Stories","My Progress","Reference","Help"]
  query=page.get_by_label("Search Greek or English")
  query.fill("πινω");card=page.locator(".ref-card").first
  expect(card.get_by_role("heading")).to_have_text("πίνω")
  expect(card).to_contain_text("to drink");expect(card).to_contain_text("πίνουμε");expect(card).to_contain_text("Πίνω καφέ.")
  query.fill("πινεις");expect(card.get_by_role("heading")).to_have_text("πίνω")
  query.fill("drink");expect(card.get_by_role("heading")).to_have_text("πίνω")
  query.fill("hand");expect(card.get_by_role("heading")).to_have_text("το χέρι");expect(card).to_contain_text("τα χέρια")
  query.fill("χέρια");expect(card.get_by_role("heading")).to_have_text("το χέρι")
  query.fill("καλοί");expect(card.get_by_role("heading")).to_have_text("καλός")
  for term,greek in [("to eat","τρώω"),("eat","τρώω"),("I eat","τρώω"),("meat","το κρέας"),("to breathe","αναπνέω")]:
   query.fill(term);expect(page.locator(".ref-card")).to_have_count(1);expect(card.get_by_role("heading")).to_have_text(greek)
  query.fill("zzzzzz");expect(page.locator("#referenceCount")).to_contain_text("No matching entries")
  expect(page.get_by_text("Not in this reference yet")).to_be_visible()
  page.get_by_role("button",name="Clear",exact=True).click()
  page.get_by_label("Word type").select_option("verb");page.get_by_label("Topic",exact=True).select_option("food")
  expect(page.locator(".ref-card")).to_have_count(2)
  page.get_by_label("Search Greek or English").fill("eat")
  expect(card.get_by_role("heading")).to_have_text("τρώω")
  ids=page.evaluate("referenceEntries(S.bank).find(e=>e.greek==='τρώω').ids")
  assert page.evaluate("S.events.length===0")
  card.get_by_role("button",name="Practice this word").click()
  page.wait_for_function("!!session && !!current")
  assert page.evaluate("session.target===5 && [current,...session.queue].every(x=>x.q.lemma==='τρώω')")
  assert set(page.evaluate("[current,...session.queue].map(x=>x.q.id)")).issubset(set(ids))
  page.locator("#answer").fill("test draft")
  page.reload()
  page.get_by_role("button",name="Practice",exact=True).click()
  expect(page.locator("#answer")).to_have_value("test draft")
  if page.locator("#moreButton").count(): page.locator("#moreButton").click()
  page.get_by_role("button",name="Reference",exact=True).click()
  query.fill("drink");card.get_by_role("button",name="Practice this word").click()
  expect(page.locator("#referenceStatus")).to_contain_text("existing practice session")
  assert page.evaluate("S.events.length===0 && current.q.lemma==='τρώω'")
  assert not errors,errors
  print("PASS reference categories, accent-insensitive search, aliases/forms, unknown, exact practice, resume, active-session protection; no graded events from lookup",flush=True)
  browser.close()
finally:server.shutdown()
