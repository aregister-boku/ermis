"""ERM-082 browser acceptance, synthetic local data and mocked telemetry only."""
import functools,http.server,threading,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"
try:
 with sync_playwright() as p:
  browser=getattr(p,os.getenv("ERMIS_BROWSER","chromium")).launch()
  for viewport in [{"width":1440,"height":900},{"width":360,"height":800},{"width":360,"height":440}]:
   context=browser.new_context(viewport=viewport)
   receipts=[];errors=[]
   def route(r):
    if r.request.url.startswith(origin+"/") and r.request.method in ("GET","HEAD"): r.continue_()
    elif r.request.url.startswith("https://us.i.posthog.com/"):
     if r.request.method=="POST": receipts.append(r.request.post_data)
     r.fulfill(status=200,body="{}",headers={"access-control-allow-origin":"*","access-control-allow-methods":"POST, OPTIONS","access-control-allow-headers":"content-type"})
    else: r.abort()
   context.route("**/*",route)
   page=context.new_page();page.on("pageerror",lambda e:errors.append(str(e)))
   page.goto(origin+("/" if os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1" else "/staging/independent/"))
   notice=page.locator("#ermisAnalyticsNotice")
   expect(notice).to_be_visible()
   expect(page.locator(".home-greeting")).to_be_in_viewport()
   expect(notice).not_to_contain_text("PostHog")
   expect(notice).not_to_contain_text("browser ID")
   yes=notice.get_by_role("button",name="Allow analytics",exact=True)
   no=notice.get_by_role("button",name="No thanks",exact=True)
   expect(yes).to_be_visible();expect(no).to_be_visible()
   a,b=yes.bounding_box(),no.bounding_box()
   assert abs(a["height"]-b["height"])<=1 and min(a["height"],b["height"])>=44,(a,b)
   box=notice.bounding_box()
   assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
   if viewport["height"]>480:
    assert abs(box["y"]+box["height"]-viewport["height"])<=2,box
    assert box["height"]<=230,box
   else:
    assert notice.evaluate("(el)=>getComputedStyle(el).position")=="static"
   assert page.evaluate("ermisAnalytics.read()===null") and not receipts
   # Regression: the undecided-consent banner must not obstruct footer legal links.
   page.get_by_role("button",name="Content & licensing",exact=True).click()
   expect(page.locator("#contentLicensingTitle")).to_be_visible()
   assert page.evaluate("ermisAnalytics.read()===null") and not receipts
   page.get_by_role("button",name="Home",exact=True).click()
   expect(notice).to_be_visible()
   notice.get_by_role("button",name="Privacy details").click()
   expect(page.locator("#analyticsPrivacyHeading")).to_be_focused()
   expect(page.locator("#ermisAnalyticsStatus")).to_contain_text("not yet enabled")
   expect(notice).not_to_be_visible()
   assert page.evaluate("ermisAnalytics.read()===null") and not receipts
   page.get_by_role("button",name="Home",exact=True).click()
   expect(notice).to_be_visible()
   page.locator('[data-length="5"]').click()
   page.locator("#dashboardStart").click()
   page.wait_for_function("!!session && !!current && !startingPractice")
   expect(notice).not_to_be_visible()
   expect(page.locator("#answer")).to_be_visible()
   page.locator("#answer").fill("synthetic draft")
   assert not receipts
   page.get_by_role("button",name="Home",exact=True).click()
   expect(page.locator("#homeContinue")).to_be_visible()
   if viewport["width"]>700 and os.getenv("ERMIS_PRODUCTION_CANDIDATE")!="1":
    expect(page.locator(".independent-topic>.text-action")).to_have_count(0)
    assert page.evaluate("""()=>{const box=s=>document.querySelector(s).getBoundingClientRect();
     const a=box('#homeContinue'),b=box('.chapter-primary'),c=box('#dashboardStart'),h=box('.independent-topic h3');
     return b.top>=h.bottom && b.height>=44 && c.top>=a.bottom && (a.right<=b.left || b.right<=a.left)}""")
   elif viewport["width"]>700:
    alignment=page.evaluate("""()=>{const a=document.querySelector('#homeContinue').getBoundingClientRect(),b=document.querySelector('.chapter-primary').getBoundingClientRect(),c=document.querySelector('#dashboardStart').getBoundingClientRect(),l=document.querySelector('.review-links').getBoundingClientRect(),r=document.querySelector('.independent-topic>.text-action').getBoundingClientRect();return [Math.abs(a.top-b.top),Math.abs(a.height-b.height),c.top-a.bottom,Math.abs(l.top-r.top)]}""")
    assert alignment[0]<=2 and alignment[1]<=2 and alignment[2]>=0 and alignment[3]<=2,alignment
   no.click()
   expect(notice).not_to_be_visible()
   expect(page.locator("#tab-home")).to_be_focused()
   assert page.evaluate("ermisAnalytics.read()==='no' && ermisAnalytics.pendingCount()===0") and not receipts
   page.reload();expect(notice).not_to_be_visible()
   page.locator("#homeContinue").click()
   expect(page.locator("#answer")).to_have_value("synthetic draft")
   if page.locator("#moreButton").count(): page.locator("#moreButton").click()
   page.get_by_role("button",name="Help",exact=True).click()
   page.locator("#help [data-ermis-analytics-choice=yes]").click()
   page.wait_for_function("ermisAnalytics.read()==='yes'")
   expect(page.locator("#ermisAnalyticsStatus")).to_contain_text("enabled")
   page.wait_for_function("ermisAnalytics.pendingCount()===0")
   assert receipts, "no mock opt-in receipt"
   expected_env="production" if os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1" else "staging"
   assert all(json.loads(x)["properties"]["environment"]==expected_env for x in receipts)
   if expected_env=="production":
    assert page.evaluate("typeof ermisDiagnostics === 'undefined'")
    assert all(json.loads(x)["properties"]["app_version"]=="1.26.6" for x in receipts)
   assert all("synthetic draft" not in (x or "") for x in receipts)
   page.locator("#help [data-ermis-analytics-choice=no]").click()
   expect(page.locator("#ermisAnalyticsStatus")).to_contain_text("disabled")
   before=len(receipts)
   page.get_by_role("button",name="Home",exact=True).click()
   expect(notice).not_to_be_visible()
   page.reload();expect(notice).not_to_be_visible()
   assert page.evaluate("ermisAnalytics.read()==='no' && ermisAnalytics.pendingCount()===0")
   assert len(receipts)==before and not errors,(len(receipts),before,errors)
   context.close()
  browser.close()
 print("PASS ERM-082: desktop/mobile compact bar, privacy navigation, no prior collection, both choices, draft retained, withdrawal, mocked receipts")
finally:
 server.shutdown()
