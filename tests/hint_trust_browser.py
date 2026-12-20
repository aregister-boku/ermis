"""ERM-081 browser regression: synthetic fixtures only, no external traffic."""
import functools,http.server,threading,os
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"
try:
 with sync_playwright() as p:
  browser=getattr(p,os.getenv("ERMIS_BROWSER","chromium")).launch()
  context=browser.new_context(viewport={"width":360,"height":800} if os.getenv("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
  context.route("**/*",lambda r:r.continue_() if r.request.url.startswith(origin+"/") and r.request.method in ("GET","HEAD") else r.abort())
  page=context.new_page();errors=[]
  page.on("pageerror",lambda e:errors.append(str(e)))
  page.goto(origin+("/" if os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1" else "/staging/independent/"))
  page.locator('[data-length="5"]').click()
  page.locator("#dashboardStart").click();page.wait_for_function("!!session && !!current && !startingPractice")
  # Missing hints, even on a stale/nonvisible attempted dispatch, cannot count as help.
  for value in [None,"","   "]:
   page.evaluate("(v)=>{current.q={...current.q,hint:v};renderQuestion(false)}",value)
   expect(page.locator("#answerHint")).to_have_count(0)
   page.evaluate("hint()")
   assert page.evaluate("help==='' && S.events.length===0")
   expect(page.locator("#answerReveal")).to_be_visible()
  # Grade missing-hint fixture unassisted; the bank itself is unmodified.
  page.locator("#answer").fill(page.evaluate("current.q.answers[0]"))
  page.locator("#submitAnswer").click();page.wait_for_function("checked")
  assert page.evaluate("S.events.length===1 && !S.events[0].help && S.events[0].grade==='correct'")
  expect(page.locator("#feedback")).not_to_contain_text("Hint used")
  page.locator('#feedback [data-practice-action="next"]').click()
  page.wait_for_function("!checked && !!current")
  expected=page.evaluate("current.q.hint.trim()")
  page.locator("#answerHint").click();expect(page.locator("#hintText")).to_be_visible()
  expect(page.locator("#hintText")).to_have_text("Hint: "+expected)
  expect(page.locator("#hintText")).to_be_in_viewport()
  expect(page.locator("#hintText")).to_have_attribute("role","status")
  page.locator("#answerHint").click()
  assert page.evaluate("help==='hint' && S.events.length===1")
  page.locator("#answer").fill("synthetic hint draft")
  page.reload();page.locator("#homeContinue").click()
  expect(page.locator("#hintText")).to_have_text("Hint: "+expected)
  expect(page.locator("#answer")).to_have_value("synthetic hint draft")
  page.locator("#answer").fill(page.evaluate("current.q.answers[0]"))
  page.locator("#submitAnswer").click();page.wait_for_function("checked")
  assert page.evaluate("S.events.length===2 && S.events[1].help==='hint' && !S.events[0].help")
  expect(page.locator("#feedback")).to_contain_text("Hint used")
  page.evaluate("finish(true)")
  page.get_by_role("button",name="Home",exact=True).click()
  page.get_by_role("button",name="Practice",exact=True).click()
  page.locator("#mode").select_option("checkpoint");page.locator("#sessionStart").click()
  page.wait_for_function("!!session && !!current && !startingPractice")
  expect(page.locator("#answerHint")).to_have_count(0)
  page.evaluate("hint()")
  assert page.evaluate("help==='' && S.events.length===2")
  assert not errors,errors
  browser.close()
 print("PASS ERM-081: missing hints unassisted, visible hints, repeated clicks, draft refresh, checkpoint isolation")
finally:
 server.shutdown()
