"""ERM-100: exhaustive synthetic conjugation acceptance and real practice/checkpoint flow."""
import functools, http.server, os, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"
try:
 with sync_playwright() as p:
  engine=os.getenv("ERMIS_BROWSER","chromium")
  options={"executable_path":os.environ["ERMIS_BROWSER_EXECUTABLE"]} if "ERMIS_BROWSER_EXECUTABLE" in os.environ else {}
  browser=getattr(p,engine).launch(**options)
  for path in ["/staging/independent/","/"]:
   context=browser.new_context(viewport={"width":390,"height":844} if os.getenv("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
   context.route("**/*",lambda r:r.continue_() if r.request.url.startswith(origin+"/") else r.abort())
   page=context.new_page();errors=[]
   page.on("pageerror",lambda e:errors.append(str(e)))
   page.on("dialog",lambda d:d.accept())
   page.goto(origin+path)
   assert page.evaluate("seed.length")==517
   counts=page.evaluate("""()=>{
    const stats={bare:0,matching:0,mismatch:0,normalized:0,accent:0,extra:0,wrongForm:0,unrelated:0};
    const groups=['εγώ','εσύ','αυτός / αυτή / αυτό','εμείς','εσείς','αυτοί / αυτές / αυτά'].map(x=>x.split(' / '));
    const rows=seed.filter(isConjugation);if(rows.length!==108)throw Error('item count');
    function check(q,a,grade,error){const g=classify(q,a);if(g[0]!==grade||(error!==undefined&&g[1]!==error))throw Error(JSON.stringify({id:q.id,a,g,grade,error}));}
    for(const q of rows){
      if(!q.prompt.includes('subject pronoun optional'))throw Error(q.prompt);
      for(const a of q.answers){
       check(q,a,'correct');stats.bare++;
       for(let i=0;i<groups.length;i++)for(const pro of groups[i]){
        if(i!==q.person){check(q,pro+' '+a,'incorrect','Subject pronoun');stats.mismatch++;continue;}
        check(q,pro+' '+a,'correct');stats.matching++;
        check(q,'  '+pro.toUpperCase()+'   '+a.toUpperCase()+'!  ','correct');stats.normalized++;
        check(q,unaccent(pro+' '+a),typeof accentAssessment==='function'?'correct':'partial',typeof accentAssessment==='function'?'':'Accent / diacritic');stats.accent++;
        check(q,pro+' '+pro+' '+a,'incorrect');check(q,pro+' '+a+' σήμερα','incorrect');stats.extra+=2;
        check(q,pro+' γατάκι','incorrect');stats.wrongForm++;
       }
      }
    }
    for(const q of seed.filter(q=>!isConjugation(q))){for(const a of q.answers){check(q,a,'correct');if((classify(q,'εγώ '+a)[0]==='correct')!==q.answers.some(v=>normalize(v)===normalize('εγώ '+a)))throw Error(q.id);stats.unrelated++;}}
    return stats;
   }""")
   print(path,counts,flush=True)
   page.locator('[data-length="5"]').click()
   page.locator("#dashboardStart").click()
   page.wait_for_function("!!session && !!current && !startingPractice")
   def item(id):
    page.evaluate("(id)=>{current.q=S.bank.find(q=>q.id===id);renderQuestion(false);persistPractice()}",id)
   def answer(value,grade):
    page.locator("#answer").fill(value)
    page.locator("#submitAnswer").click(); page.wait_for_function("checked")
    assert page.evaluate("S.events.at(-1).grade")==grade
    assert page.evaluate("S.events.at(-1).answer")==value
   def next_q():
    page.locator('#feedback [data-practice-action="next"]').click()
    page.wait_for_function("!checked && !!current")
   item("verb-eimai-0")
   answer("εγώ είμαι","correct")
   expect(page.locator("#feedback")).to_contain_text("Correct")
   assert page.evaluate("!S.events.at(-1).help && full(S.events.at(-1)) && independent(S.events.at(-1))")
   page.reload();page.locator("#homeContinue").click()
   expect(page.locator("#feedback")).to_contain_text("εγώ είμαι")
   assert page.evaluate("S.events.length===1")
   next_q();item("verb-pino-0");answer("εσύ πίνω","incorrect")
   expect(page.locator("#feedback")).to_contain_text("You used εσύ")
   expect(page.locator("#feedback")).not_to_contain_text("could not identify")
   next_q();item("verb-eimai-0");coaching=page.evaluate("typeof accentAssessment==='function'");answer("εγω είμαι","correct" if coaching else "partial")
   expect(page.locator("#feedback")).to_contain_text("Accent tip:" if coaching else "Compare the accents")
   next_q();item("verb-eimai-0")
   page.locator("#answerHint").click()
   answer("εγώ είμαι","correct")
   assert page.evaluate("S.events.at(-1).help==='hint'")
   page.evaluate("finish(true)");page.evaluate("show('practice')")
   page.locator("#mode").select_option("checkpoint");page.locator("#sessionStart").click()
   page.wait_for_function("!!session && !!current && !startingPractice")
   item("verb-eimai-0");answer("εγώ είμαι","correct")
   expect(page.locator("#feedback")).to_contain_text("Feedback after assessment")
   assert not errors,errors
   context.close()
  browser.close()
 print("PASS ERM-100 both builds: exhaustive response matrix, feedback, metrics, hint, refresh and checkpoint")
finally:
 server.shutdown()
