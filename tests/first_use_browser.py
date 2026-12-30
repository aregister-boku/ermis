"""ERM-071: independent staging, isolated local browser, no external traffic."""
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
  nav=lambda label:page.get_by_role("button",name=label,exact=True).click()
  length=lambda n:page.locator(f'[data-length="{n}"]')
  expect(page.locator("#homePracticeTitle")).to_have_text("Your first review")
  initial=10 if os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1" else 5
  expect(length(initial)).to_have_attribute("aria-pressed","true")
  nav("Practice")
  expect(page.locator("#limit")).to_have_value(str(initial))
  assert page.locator("#limit option").all_text_contents()==["5","10","20"]
  page.locator("#limit").select_option("20")
  nav("Home")
  expect(length(20)).to_have_attribute("aria-pressed","true")
  page.reload();expect(length(20)).to_have_attribute("aria-pressed","true")
  length(5).click();nav("Practice");expect(page.locator("#limit")).to_have_value("5")
  page.reload();expect(length(5)).to_have_attribute("aria-pressed","true")
  page.locator("#dashboardStart").click();page.wait_for_function("!!session && !!current")
  assert page.evaluate("session.target===5 && S.events.length===0")
  page.locator("#answer").fill("test draft")
  nav("Home")
  expect(page.locator("#homeContinue")).to_be_visible()
  expect(page.locator("#homeLengthLabel")).to_have_text("Questions in your next set")
  length(20).click()
  page.reload();expect(length(20)).to_have_attribute("aria-pressed","true")
  page.locator("#homeContinue").click()
  expect(page.locator("#answer")).to_have_value("test draft")
  assert page.evaluate("session.target===5 && S.events.length===0")
  # Finish without grading to ensure chosen preference is still 20.
  page.evaluate("finish(true)")
  expect(page.locator("#limit")).to_have_value("20")
  nav("Home");expect(length(20)).to_have_attribute("aria-pressed","true")
  # Exact focused practice deliberately caps at five but must not alter preference.
  if page.locator("#moreButton").count(): page.locator("#moreButton").click()
  nav("Reference");page.locator("#referenceQuery").fill("to eat")
  page.locator("button[data-ref-index]").first.click()
  page.wait_for_function("!!session && !!current")
  assert page.evaluate("session.target<=5 && preferredPracticeLength()===20")
  page.evaluate("finish(true)");nav("Home");expect(length(20)).to_have_attribute("aria-pressed","true")
  page.reload();expect(length(20)).to_have_attribute("aria-pressed","true")
  assert page.evaluate("S.events.length===0 && document.documentElement.scrollWidth<=innerWidth+1")
  assert not errors,errors
  browser.close()
 print("ERM-071 first-use and shared preference checks passed")
finally:
 server.shutdown()
