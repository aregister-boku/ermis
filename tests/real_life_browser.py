"""Exercise the independent supplement with a synthetic existing profile."""
import functools, http.server, os, subprocess, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
root=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"
try:
 with sync_playwright() as playwright:
    opts={"executable_path":os.environ["ERMIS_BROWSER_EXECUTABLE"]} if os.getenv("ERMIS_BROWSER_EXECUTABLE") else {}
    browser=getattr(playwright,os.getenv("ERMIS_BROWSER","chromium")).launch(**opts)
    page=browser.new_page(viewport={"width":360 if os.getenv("ERMIS_MOBILE")=="1" else 1280,"height":800})
    page.set_default_timeout(8000)
    page.route("**/*",lambda route:route.continue_() if route.request.url.startswith(origin+"/") else route.abort())
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.add_init_script('''window.speechCalls=[];
    Object.defineProperty(window,"speechSynthesis",{configurable:true,value:{
      getVoices:()=>[{lang:"el-GR"}],cancel(){},speak(u){speechCalls.push(u.text)}
    }});
    Object.defineProperty(window,"SpeechSynthesisUtterance",{configurable:true,value:class {constructor(text){this.text=text}}});''')
    production=os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1"
    url=origin+("/" if production else "/staging/independent/")
    if production:
        prior=subprocess.check_output(["git","show","16ac5401e0bea3467bd0f216321de1c32676047f:index.html"],cwd=root)
        previous=origin+"/prior-1251.html"
        page.route(previous,lambda route:route.fulfill(status=200,content_type="text/html; charset=utf-8",body=prior))
        page.goto(previous)
        expect(page.locator(".release-version")).to_contain_text("v1.25.1")
    else:
        page.goto(url)
    page.evaluate("""() => {
     S.events=seed.map((q,i)=>({id:'old-'+i,item:q.id,grade:'correct',date:today(),time:today(),help:'',phase:'independent',prompt:q.prompt,answer:q.answers[0],skill:q.skill,seconds:1,session:'old',expected:q.answers[0]}));
     delete S.earnedBadges;save();
    }""")
    page.reload()
    el=page.locator
    el('#tab-dashboard').click()
    expect(el('#badgeEarnedCount')).to_have_text("8 of 8 earned")
    assert page.evaluate("S.earnedBadges.length===9 && seed.length===517")
    el('#tab-home').click()
    el('#dashboardStart').click()
    el('#answer').fill('core draft')
    el('#tab-lessons').click()
    snapshot="JSON.stringify([KEY,S.events,S.earnedBadges,S.activePractice.draft,answerStreak(dashboardEvidence().i)])"
    before=page.evaluate(snapshot)
    if production:
        page.goto(url)
        expect(el(".release-version")).to_contain_text("v1.26.5")
        assert page.evaluate(snapshot)==before
        el('#tab-lessons').click()
    el('#lessons [data-open-life]').click()
    if not production:
        el('#lifePicker').select_option("1")
        expect(el('#lifeTask p strong').last).to_have_text("Leave it.")
        expect(el('#lifeTask')).not_to_contain_text('Word sense')
        expect(el('#lifeTask')).to_contain_text('Tone · With a sharp tone, this can sound like “Forget it!”')
        el('[data-life-mode=recognize]').click()
        expect(el('[data-choice="1"]')).to_have_text('Leave it.')
        el('[data-life-mode=study]').click()
        el('#lifePicker').select_option("0")
    el('[data-play-life]').click()
    assert page.evaluate("speechCalls")==["Έλα, πες μου!"]
    el('[data-life-mode=recognize]').click()
    el('[data-choice="0"]').click()
    expect(el('#lifeProgress')).to_contain_text('1 meaning matched')
    el('[data-to-reply]').click()
    el('#lifeReveal').click()
    expect(el('#lifeProgress')).to_contain_text('0 replies recalled')
    el('[data-life-mode=reply]').click()
    el('#lifeAnswer').fill('λάθος')
    el('#lifeForm button[type=submit]').click()
    expect(el('#lifeResult')).to_contain_text('Try the expression')
    replies=['Ελα, πες μου!',"Ασ' το",'Για πες','Για δες','Κατσε λιγο','Κανε στην ακρη','Κανε γρηγορα','Αντε παμε','Ασε τις δικαιολογιες','Παρ το χαλαρα']
    for i,text in enumerate(replies):
        el('#lifePicker').select_option(str(i))
        el('#lifeAnswer').fill(text)
        el('#lifeForm button[type=submit]').click()
        expect(el('#lifeResult')).to_contain_text('Correct!')
        assert page.evaluate("S.realLife.recalled.length")==i+1
        assert el('.life-win').count()==int(i==9)
        assert el('#lifeResult .badge-backup').count()==int(i==9)
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    el('#lifeNext').click()
    el('#lifeAnswer').fill(replies[0])
    el('#lifeForm button[type=submit]').click()
    assert not el('.life-win').count()
    page.reload()
    el('#tab-dashboard').click()
    expect(el('#lifeAward')).to_contain_text('Earned')
    assert page.evaluate(snapshot)==before
    expect(el('#badgeEarnedCount')).to_have_text("8 of 8 earned")
    assert page.evaluate("""() => {
      const old=JSON.parse(localStorage.getItem(KEY));
      if(!old.realLife.hermes||old.earnedBadges.length!==9||old.events.length!==517||old.activePractice.draft!=='core draft')return false;
      const a={...old,realLife:{recalled:phraseKeys.slice(0,5)}}, b={...old,realLife:{recalled:phraseKeys.slice(5)}};
      const prior={...old};delete prior.realLife;
      return [[old,prior],[prior,old],[a,b],[b,a],[old,old]].every(([l,r])=>{
        const merged=mergedBackup(l,r).result;
        return merged.realLife.hermes&&merged.realLife.recalled.length===10&&merged.earnedBadges.length===9&&merged.events.length===517&&merged.activePractice.draft==='core draft';
      });
    }""")
    if page.locator("#moreButton").count(): page.locator("#moreButton").click()
    el('#tab-hermes').click()
    el('#hermes [data-open-life]').click()
    expect(el('#lifeAnswer')).to_be_visible()
    assert not errors,errors
    browser.close()
    print('PASS ten replies, recognition, reveal, repeat, ownership, active draft, five restore cases')
finally:
 server.shutdown()
