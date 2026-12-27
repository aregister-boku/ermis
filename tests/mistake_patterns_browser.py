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
  page.get_by_role("button",name=("My Progress" if os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1" else "Progress"),exact=True).click()
  expect(page.locator("#mistakePatterns")).to_contain_text("No recurring pattern yet")
  expected=page.evaluate("""()=>{
   const qs=seed.filter(q=>q.skill==='Adjective agreement').slice(0,2);
   const evt=(q,ago,n)=>({id:'pattern-fixture-'+n,origin:'local',applicationVersion:(location.pathname==='/'?'1.18.0':'1.11.8'),curriculumVersion:'2.0.0',scopeAtAttempt:'core',item:q.id,skill:q.skill,source:q.source,prompt:q.prompt,answer:'wrong',expected:q.answers[0],session:'pattern-fixture-'+n,date:addDays(today(),-ago),time:addDays(today(),-ago)+'T12:00:00Z',grade:'incorrect',originalGrade:'incorrect',phase:'independent',help:'',error:q.error,intervention:'explanation',gap:null,unseen:false,due:today(),seconds:1,overridden:false});
   S.events=[evt(qs[0],9,1),evt(qs[1],1,2)];save();return qs.map(q=>q.id);
  }""")
  page.get_by_role("button",name="Home",exact=True).click()
  page.get_by_role("button",name=("My Progress" if os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1" else "Progress"),exact=True).click()
  card=page.locator(".mistake-card")
  expect(card).to_have_count(1);expect(card.get_by_role("heading")).to_have_text("Adjective agreement")
  expect(card).to_contain_text("2 separate days");expect(card).to_contain_text("No repeat check after a week away yet")
  assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
  assert page.evaluate("S.events.length===2")
  card.get_by_role("button",name="Practice this pattern").click()
  page.wait_for_function("!!session && !!current")
  assert set(page.evaluate("[current,...session.queue].map(x=>x.q.id)"))==set(expected)
  assert page.evaluate("session.target===2 && S.events.length===2")
  page.locator("#answer").fill("pattern test draft")
  page.get_by_role("button",name=("My Progress" if os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1" else "Progress"),exact=True).click()
  card.get_by_role("button",name="Practice this pattern").click()
  expect(page.locator("#patternStatus")).to_contain_text("existing practice session")
  page.reload()
  page.get_by_role("button",name="Practice",exact=True).click()
  expect(page.locator("#answer")).to_have_value("pattern test draft")
  assert set(page.evaluate("[current,...session.queue].map(x=>x.q.id)"))==set(expected)
  assert page.evaluate("S.events.length===2")
  assert not errors,errors
  print("PASS recurring pattern panel, empty state, two-day evidence, focused IDs, no manufactured attempts, active session protection and refresh recovery")
  browser.close()
finally:server.shutdown()
