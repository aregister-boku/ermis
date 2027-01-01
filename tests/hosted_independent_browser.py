"""Independent candidate browser tests; local synthetic data only."""
import functools, http.server, json, os, threading, hashlib, time
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
PRODUCTION=os.environ.get("ERMIS_PRODUCTION_CANDIDATE")=="1"
origin=f"http://127.0.0.1:{server.server_port}" if PRODUCTION else "https://aregister-boku.github.io"
base=origin+"/" if PRODUCTION else origin+"/ermis/staging/independent/"
KEY="ermis-independent-production-v1" if PRODUCTION else "ermis-independent-staging-v1"
try:
    with sync_playwright() as p:
        browser=getattr(p,os.environ.get("ERMIS_BROWSER","chromium")).launch()
        context=browser.new_context(viewport={"width":390,"height":844} if os.environ.get("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
        requests=[]
        def route(r):
            if r.request.url.startswith(origin+("/" if PRODUCTION else "/ermis/")) and r.request.method in ("GET","HEAD"): r.continue_()
            else:
                requests.append(r.request.url)
                r.abort()
        context.route("**/*",route)
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.on("dialog",lambda d:d.accept())
        expected=(ROOT/("index.html" if PRODUCTION else "staging/independent/index.html")).read_bytes()
        for attempt in range(25):
            response=page.goto(base+"?attempt="+str(attempt))
            if response.body()==expected: break
            time.sleep(5)
        assert response.body()==expected,"Candidate bytes mismatch"
        page.wait_for_function("typeof S !== 'undefined' && typeof current !== 'undefined'")
        assert page.evaluate("KEY")==KEY
        assert page.evaluate("seed.length")==517
        page.evaluate("show('home')")
        expect(page.locator(".home-greeting")).to_contain_text("Γεια σου! Τι κάνεις;")
        expect(page.locator(".home-greeting-meaning")).to_have_text("Hello! How are you?")
        if not PRODUCTION:
            from greek_translation_checks import check_greek_translation
            check_greek_translation(page)
            page.reload()
        page.get_by_role("button",name="Content & licensing",exact=True).click()
        expect(page.locator("#contentLicensingTitle")).to_be_visible()
        expect(page.locator("#contentLicensing")).to_contain_text("personal, noncommercial educational use")
        expect(page.locator("#contentLicensing .legal-links a")).to_have_count(5)
        expect(page.locator("#contentLicensing")).to_contain_text("subject to provenance and rights review")
        page.evaluate("show('home')")

        # Topic actions should follow content rather than float at the bottom of an empty card.
        page.evaluate("show('home')")
        expect(page.locator("#home .independent-topic")).to_be_visible()
        if PRODUCTION:
            expect(page.locator("#home .independent-topic .chapter-english")).to_contain_text("The body")
            expect(page.locator("#home .independent-topic .chapter-english")).to_contain_text("Το σώμα")
            def check_home_alignment():
                page.evaluate("show('home')")
                layout=page.evaluate("""() => {
                    const rect=s=>document.querySelector(s).getBoundingClientRect();
                    const a=rect(document.querySelector('.practice-primary-actions #homeContinue:not([hidden])')?'#homeContinue':'#dashboardStart'),b=rect('#home .independent-topic .chapter-primary');
                    const h=rect('#homePracticeTitle'),k=rect('#home .independent-topic h3');
                    const l=rect('#home .review-links'),m=rect('#home .independent-topic>.text-action');
                    const list=rect('#home .topic-overview');
                    return {buttonDelta:Math.abs(a.top-b.top),heightDelta:Math.abs(a.height-b.height),headingDelta:Math.abs(h.top-k.top),linkDelta:Math.abs(l.top-m.top),gap:b.top-list.bottom,width:document.documentElement.scrollWidth,viewport:innerWidth};
                }""")
                assert layout["width"]<=layout["viewport"]+1,layout
                assert layout["gap"]>=0,layout
                if layout["viewport"]>700:
                    assert max(layout["buttonDelta"],layout["heightDelta"],layout["headingDelta"],layout["linkDelta"])<=2,layout
                else:
                    assert layout["gap"]<=32,layout
        else:
            def check_home_alignment():
                page.evaluate("show('home')")
                expect(page.locator("#home .independent-topic h3")).to_have_text("Body and movement")
                expect(page.locator("#home .independent-topic button")).to_have_count(1)
                expect(page.locator("#home .independent-topic :is(p,ul)")).to_have_count(0)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        check_home_alignment()
        page.evaluate("show('lessons')")
        expect(page.locator("#learningTopics")).to_be_visible()
        assert page.locator("#learningTopics article").count()==8
        if PRODUCTION:
            expect(page.get_by_text("Everyday requests and reactions",exact=True)).to_be_visible()
        else:
            html=(ROOT/"staging/independent/index.html").read_bytes()
            start=html.index(b'<article id="studyGuides"')
            assert hashlib.sha256(html[start:html.index(b'</article>',start)+10]).hexdigest()=="6230c7c5124fb03935c97f927918cb3b14486c525100c3d5c67c5c085b149cd1"
            expect(page.locator("#studyGuides details[open],#learningTopics details[open],#learningTopics table")).to_have_count(0)
            expect(page.locator("#learningTopics article > button")).to_have_count(8)
            assert sum(int(v.split()[0]) for v in page.locator("#learningTopics small").all_text_contents())==517
            size=page.viewport_size
            page.set_viewport_size({"width":390,"height":844})
            page.evaluate("document.fonts.ready")
            height=page.evaluate("document.documentElement.scrollHeight")
            print("Lessons height at 390px",height)
            assert height<=1772,height
            page.set_viewport_size(size)
            page.get_by_role("button",name="Search Reference").click()
            for query in ["του χεριού","Περίμενε λίγο"]:
                page.locator("#referenceQuery").fill(query)
                expect(page.locator("#referenceResults")).to_contain_text(query)
            page.locator("#referenceQuery").fill("")
        page.evaluate("show('practice')")
        page.locator("#mode").select_option("topic-body")
        page.locator("#limit").select_option("5")
        page.locator("#sessionStart").click()
        page.wait_for_function("!startingPractice && !!session && !!current")
        assert page.evaluate("[current,...session.queue].every(x=>topicMatch(x.q,'topic-body'))")
        assert page.evaluate("session.max")==5
        # Force the reported item in this disposable session to verify visible feedback.
        page.evaluate("""() => {
            const q=seed.find(q=>q.id==='ind-noun-37-pl');
            const i=session.queue.findIndex(x=>x.q.id===q.id);
            if(current.q.id!==q.id){
                if(i>=0){const original=current;current=session.queue[i];session.queue[i]=original;}
                else current={...current,q};
            }
            renderQuestion(false);
        }""")
        page.locator("#answer").fill("τα μάτια")
        page.locator("#submitAnswer").click()
        page.wait_for_function("checked")
        expect(page.locator("#feedback .english-feedback")).to_contain_text("the eyes")
        expect(page.locator("#feedback .pronunciation-cue").first).to_contain_text("MAH-tyah")
        assert page.evaluate("S.events.length")==1
        # Render each question and all relevant feedback paths using synthetic events only.
        matrix=page.evaluate("""() => {
            const node=document.createElement('div');node.id='qa-feedback';document.body.append(node);
            const before=JSON.stringify(S.events),issues=[],counts={correct:0,incorrect:0,reveal:0,partial:0};
            try{
              for(const q of seed){
                const options=[['correct',q.answers[0],''],['incorrect','SYNTHETIC_WRONG',''],['reveal','(not recalled)','reveal']];
                const partial=q.answers.map(a=>unaccent(a)).find(a=>classify(q,a)[0]==='partial');
                if(partial)options.push(['partial',partial,'']);
                for(const [path,answer,help] of options){
                  counts[path]++;
                  const [grade,error]=help==='reveal'?['incorrect',q.error]:classify(q,answer);
                  try{
                    feedback({id:'qa-render',item:q.id,answer,grade,help,error},q,false,node.id,true);
                    if(!node.querySelector('.answer-comparison')||!node.querySelector('h4')||!teachingFeedback(q,{answer,grade,help,error}).trim())throw Error('missing comparison/explanation');
                    if(node.querySelector('h3')?.textContent.trim()!==({correct:'Correct',incorrect:document.querySelector('#courseAward')?'Not yet correct':'Incorrect',reveal:'Not recalled',partial:'Almost correct'}[path]))throw Error('heading');
                    // Explicit approved display values are independent of the canonical inflection glossary.
                    const approvedGlosses={
                      'ind-noun-10-en':'friend (masculine)',
                      'ind-noun-11-en':'friend (feminine)',
                      'ind-noun-19-en':'glass (for drinking)',
                      'ind-noun-28-en':'road or street',
                      'ind-noun-42-en':'tongue or language',
                      'ind-noun-45-en':'finger or toe',
                      'ind-noun-48-en':'neck or throat',
                      'ind-noun-55-en':'lesson or class',
                      'ind-noun-57-en':'pupil or student (masculine)',
                      'ind-noun-9-en':'house or home',
                      'ind-noun-20-en':'plate or dish',
                      'ind-noun-32-en':'city or town'
                    };
                    const expectedMeaning=approvedGlosses[q.id]??answerTranslations[q.id]?.english;
                    if(expectedMeaning!==undefined&&node.querySelector('.english-feedback p')?.textContent.trim()!==expectedMeaning)throw Error('meaning: expected '+expectedMeaning+'; rendered '+(node.querySelector('.english-feedback p')?.textContent.trim()??'(missing)'));
                    if(path!=='correct'&&!node.querySelector('.answer-comparison')?.textContent.includes(q.answers[0]))throw Error('expected answer');
                    if(path!=='correct'&&isConjugation(q)&&(node.querySelectorAll('.verb-full-reference tbody tr').length!==6||node.querySelectorAll('.verb-full-reference tr.required-person').length!==1))throw Error('verb reference');
                    if(path!=='correct'&&directNounPattern(q)&&(!nounEndingPattern(q)||!node.querySelector('.noun-pattern-reference tr.required-person')?.textContent.includes(q.answers[0])))throw Error('noun reference');
                    if(!q.caseSensitive&&q.answers.some(a=>/[\\p{Script=Greek}]/u.test(a))&&!node.querySelector('.pronunciation-cue'))throw Error('missing Greek pronunciation');
                  }catch(e){issues.push({id:q.id,path,error:String(e)})}
                }
              }
            }finally{node.remove()}
            return {counts,issues,unchanged:before===JSON.stringify(S.events)};
        }""")
        print("FEEDBACK MATRIX",json.dumps(matrix,ensure_ascii=False),flush=True)
        assert matrix["unchanged"] and not matrix["issues"],matrix

        page.locator("#feedback [data-practice-action=next]").click()
        page.locator("#answer").fill("synthetic draft")
        page.reload()
        page.evaluate("show('practice')")
        expect(page.locator("#answer")).to_have_value("synthetic draft")
        check_home_alignment()
        page.evaluate("show('practice')")
        expect(page.locator("#answer")).to_have_value("synthetic draft")
        assert page.evaluate("S.events.length")==1
        legacy=page.evaluate("JSON.parse(JSON.stringify(S))")
        legacy["activePractice"]["session"]["mode"]="textbook7"
        legacy["activePractice"]["current"]["item"]="retired-item"
        legacy["activePractice"]["draft"]="retired synthetic draft"
        page.evaluate("show('log')")
        page.locator("#restore").set_input_files({"name":"legacy.json","mimeType":"application/json","buffer":json.dumps(legacy).encode()})
        page.wait_for_function("document.getElementById('restore').value === ''")
        expect(page.locator("#backupStatus")).to_contain_text("successfully")
        assert page.evaluate("S.archivedPractice.some(x=>x.snapshot.draft==='retired synthetic draft')")
        assert page.evaluate("S.events.length")==1
        page.reload()
        assert page.evaluate("S.archivedPractice.some(x=>x.snapshot.draft==='retired synthetic draft')")
        assert page.evaluate("S.events.length")==1
        assert not any("posthog.com" in u for u in requests),"unexpected analytics before consent"
        page.evaluate("show('lessons')")
        page.add_script_tag(path=str(ROOT/"node_modules"/"axe-core"/"axe.min.js"))
        result=page.evaluate("async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {violations:r.violations.map(x=>({id:x.id,nodes:x.nodes.map(n=>n.target)})),incomplete:r.incomplete.map(x=>x.id)}}")
        print("Topics accessibility:",json.dumps(result))
        assert not result["violations"],result
        # ERM-040: use a fresh, isolated synthetic profile and complete actual sessions.
        rotation=context.browser.new_context(viewport={"width":390,"height":844} if os.environ.get("ERMIS_MOBILE")=="1" else {"width":1440,"height":900},accept_downloads=True)
        rotation.route("**/*",route)
        rp=rotation.new_page()
        rp.on("pageerror",lambda e:errors.append(str(e)))
        rp.on("dialog",lambda d:d.accept())
        rr=rp.goto(base+"?rotation=1")
        assert rr.body()==expected,"Rotation candidate bytes mismatch"
        rp.wait_for_function("typeof S !== 'undefined' && typeof current !== 'undefined'")
        seen=set()
        def launch(mode,limit):
            rp.evaluate("show('practice')")
            if rp.locator("#changeSetup").is_visible():rp.locator("#changeSetup").click()
            rp.locator("#mode").select_option(mode)
            rp.locator("#limit").select_option(str(limit))
            rp.locator("#sessionStart").click()
            rp.wait_for_function("!startingPractice && !!session && !!current")
        def complete(limit,miss_first=False):
            for i in range(limit):
                rp.locator("#answer").fill("SYNTHETIC_WRONG" if miss_first and i==0 else rp.evaluate("current.q.answers[0]"))
                rp.locator("#submitAnswer").click()
                rp.wait_for_function("checked")
                rp.locator("#feedback [data-practice-action=next]").click()
            expect(rp.locator("#completionTitle")).to_be_visible()
        for i in range(4):
            launch("adaptive",10)
            planned=rp.evaluate("[current,...session.queue].map(x=>promptKey(x.q))")
            assert len(planned)==10 and len(set(planned))==10 and not seen.intersection(planned)
            seen.update(planned)
            complete(10)
            if i==1:rp.reload()
        rot_before=rp.evaluate("JSON.parse(JSON.stringify({recent:S.recentQuestionSets,exposure:S.questionExposure,events:S.events,sessions:S.sessions}))")
        assert len(rot_before["events"])==40 and len(rot_before["sessions"])==4
        assert all(x["completed"] and x["n"]==10 for x in rot_before["sessions"])
        rp.reload()
        assert rp.evaluate("JSON.parse(JSON.stringify({recent:S.recentQuestionSets,exposure:S.questionExposure,events:S.events,sessions:S.sessions}))")==rot_before
        rp.evaluate("show('log')")
        with rp.expect_download() as download:rp.get_by_role("button",name="Download backup").click()
        rotation_backup=Path(download.value.path()).read_bytes()
        rotation.close()
        restored=context.browser.new_context(viewport={"width":390,"height":844} if os.environ.get("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
        restored.route("**/*",route)
        rp=restored.new_page()
        rp.on("pageerror",lambda e:errors.append(str(e)))
        rp.on("dialog",lambda d:d.accept())
        rr=rp.goto(base+"?rotation=restore")
        assert rr.body()==expected
        rp.wait_for_function("typeof S !== 'undefined' && typeof current !== 'undefined'")
        rp.evaluate("show('log')")
        for _ in range(2):
            rp.locator("#restore").set_input_files({"name":"rotation.json","mimeType":"application/json","buffer":rotation_backup})
            expect(rp.locator("#backupStatus")).to_contain_text("successfully")
            assert rp.evaluate("JSON.parse(JSON.stringify({recent:S.recentQuestionSets,exposure:S.questionExposure,events:S.events,sessions:S.sessions}))")==rot_before
        rp.reload()
        launch("adaptive",10)
        fresh=rp.evaluate("[current,...session.queue].map(x=>promptKey(x.q))")
        assert len(fresh)==10 and len(set(fresh))==10 and not seen.intersection(fresh)
        complete(10,miss_first=True)
        assert rp.evaluate("S.sessions.at(-1).n===10 && S.sessions.at(-1).target===10 && S.sessions.at(-1).completed")
        launch("mistakes",5)
        assert rp.evaluate("session.max===1 && [current,...session.queue].every(x=>eligibleForMode(x.q,'mistakes'))")
        complete(1)
        assert rp.evaluate("S.events.length===51 && S.sessions.length===6")
        restored.close()
        print("PASS ERM-040 hosted: five completed adaptive sets, refresh, isolated backup restore twice, fresh set, fixed length after miss and one-item mistake review",flush=True)
        assert not any("posthog.com" in u for u in requests),"unexpected analytics before consent"
        assert not errors,errors
        context.close()
        browser.close()
finally:
    server.shutdown()
    server.server_close()
print("PASS hosted candidate browser: navigation, grading, draft reload, retired draft import, privacy and topic accessibility")
