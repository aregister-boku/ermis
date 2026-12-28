import assert from 'node:assert/strict';
import {cafe,body,extended,scenario,evaluate,createSession,submit,advance,summary,revealHelp,totalTurns,validNickname,acknowledgmentFor,coachingFor,responseCoachingFor,reciprocalTranslations} from './meeting.mjs';
import {cues,voiceFor,speakGreek} from './pronunciation.mjs';
let count=0;
function test(label,fn){fn();count++;console.log("PASS",label);}
test("ordinary missing stress earns credit, meaning-sensitive stress needs correction",()=>{
 const a=advance(submit(createSession("independent"),"Καλημερα"));
 assert.equal(summary(a).acceptedIndependent,1);
 const b=advance(submit(revealHelp(createSession()),"Καλημερα"));
 assert.equal(summary(b).acceptedIndependent,0);
 const turn={...createSession("guided",body.id),node:"sight"};
 for(const spelling of ["ματιά","ματια"]){
  const retry=submit(turn,"Βλέπω με τα "+spelling+" μου");
  assert.equal(retry.attempts[0].result,"unsupported");
  assert.match(retry.attempts[0].correction,/μάτια/);
  assert.equal(advance(retry).node,"sight");
 }
 assert.equal(evaluate("sight","Βλεπω με τα μάτια μου",body.id),"accent");
});
test("graph references and finite path",()=>{let node=scenario.start;const seen=new Set();while(node){assert(scenario.nodes[node]);assert(!seen.has(node));seen.add(node);node=scenario.nodes[node].next;}assert.equal(seen.size,4);});
test("greeting alternatives, casing and punctuation",()=>{for(const a of ["Γεια σου!","ΓΕΙΑ ΣΟΥ","Χαίρετε","Καλημέρα"])assert.equal(evaluate("greeting",a),"accepted");});
test("accent-only distinction",()=>{assert.equal(evaluate("greeting","Καλημερα"),"accent");assert.equal(evaluate("feeling","Καλα, ευχαριστω"),"accent");});
test("proper introduction pattern is not graded as name",()=>{for(const a of ["Με λένε Άννα","Με λένε Andrea","Το όνομά μου είναι Νίκος"])assert.equal(evaluate("name",a),"pattern");assert.equal(evaluate("name","Με λενε Αννα"),"pattern-accent");assert.equal(evaluate("name","Άννα"),"pattern");});
test("unexpected alternatives stay unsupported",()=>{assert.equal(evaluate("feeling","Έχω ένα βιβλίο"),"unsupported");assert.equal(evaluate("farewell","<script>"),"unsupported");assert.equal(evaluate("greeting",""),"empty");assert.equal(evaluate("greeting","α".repeat(161)),"empty");});
test("guided path, assistance and completion",()=>{let s=createSession();s=advance(submit(s,"Γεια σου"));s=advance(submit(s,"Με λένε Άννα"));s=revealHelp(s);s=advance(submit(s,"Καλά"));s=advance(submit(s,"Αντίο"));assert(s.finished);assert.deepEqual(summary(s),{completed:4,acceptedIndependent:2,pattern:1,assisted:1,unsupported:0,skipped:0});});
test("unsupported guided retry remains same node",()=>{let s=submit(createSession(),"μήλο");assert.equal(advance(s),s);s=revealHelp(s);s=advance(submit(s,"Γεια σου"));assert.equal(s.node,"name");assert.equal(summary(s).unsupported,1);assert.equal(summary(s).acceptedIndependent,0);});
test("independent mode does not reveal hints and advances unsupported",()=>{let s=createSession("independent");assert.equal(revealHelp(s),s);s=advance(submit(s,"μήλο"));assert.equal(s.node,"name");assert.equal(summary(s).unsupported,1);assert.equal(summary(s).acceptedIndependent,0);});
test("all four scenarios separate skipped turns from replies in both modes",()=>{
 for(const [script,n] of [[scenario,4],[extended,9],[body,12],[cafe,5]]){
  for(const mode of ["guided","independent"]){
   let s=createSession(mode,script.id);
   assert.equal(totalTurns(s),n);
   for(let i=0;i<n;i++)s=advance(s,{skip:true});
   assert(s.finished);
   assert.deepEqual(summary(s),{completed:n,skipped:n,acceptedIndependent:0,pattern:0,assisted:0,unsupported:0});
  }
 }
});
test("skip can recover all turns",()=>{let s=createSession();for(let i=0;i<4;i++)s=advance(s,{skip:true});assert(s.finished);assert.equal(summary(s).skipped,4);});
test("completed sessions are idempotent",()=>{let s=createSession();for(let i=0;i<4;i++)s=advance(s,{skip:true});assert.equal(submit(s,"Γεια"),s);assert.equal(advance(s),s);assert.equal(revealHelp(s),s);});
test("reject invalid modes",()=>assert.throws(()=>createSession("bad")));
test("greeting combined with natural introduction",()=>{
 for(const a of ["Γεια σου! Είμαι η Μαρια","Γεια σου! Με λένε Μαρία","Χαίρετε! Το όνομά μου είναι Μαρία","Είμαι ο Νίκος","Ονομάζομαι Μαρία"])assert.equal(evaluate("greeting",a),"pattern");
 assert.equal(evaluate("greeting","Γεια σου! Ειμαι η Μαρια"),"pattern-accent");
 assert.equal(evaluate("name","Είμαι η Μαρία"),"pattern");
 for(const a of ["Γεια σου! Είμαι καλά","Γεια σου! Είμαι η","Γεια σου! Είμαι η 123"])assert.equal(evaluate("greeting",a),"unsupported");
});
test("early introduction avoids repeating the name question in both modes",()=>{
 for(const mode of ["guided","independent"]){
  let s=createSession(mode);assert.equal(totalTurns(s),4);
  s=advance(submit(s,"Γεια σου! Είμαι η Μαρια"));
  assert.equal(s.node,"feeling");assert.equal(totalTurns(s),3);assert.equal(s.nameProvided,true);
  s=advance(submit(s,"Καλά, ευχαριστώ"));s=advance(submit(s,"Αντίο"));
  assert(s.finished);assert.deepEqual(summary(s),{completed:3,acceptedIndependent:2,pattern:1,assisted:0,unsupported:0,skipped:0});
 }
});
test("unsupported retry and skip preserve appropriate path",()=>{
 let s=submit(createSession(),"μήλο");s=advance(submit(s,"Γεια σου! Είμαι η Μαρια"));assert.equal(s.node,"feeling");assert.equal(summary(s).pattern,1);assert.equal(summary(s).unsupported,1);
 s=advance(submit(createSession(),"Γεια σου! Είμαι η Μαρια"),{skip:true});assert.equal(s.node,"name");assert.equal(totalTurns(s),4);
});
test("pronunciation covers authored prompts, examples and replies",()=>{
 for(const n of Object.values(scenario.nodes)){assert(cues[n.prompt]);assert(cues[n.example]);}
 for(const p of ["Ωραία!","Πολύ καλά!","Μπορείς να το πεις αλλιώς;"])assert(cues[p]);
});
test("Greek speech prefers local Greek voice and excludes learner text",()=>{
 const v={lang:"el-GR",localService:true};const voices=[{lang:"en-US",localService:true},{lang:"el",localService:false},v];
 assert.equal(voiceFor(voices),v);assert.equal(voiceFor([{lang:"en-US"}]),undefined);
 let played=[];let status=[];class U{constructor(text){this.text=text;}}
 const speech={getVoices:()=>voices,cancel(){},speak(u){played.push(u);u.onstart();u.onend();}};
 const opts={speech,Utterance:U,onStatus:s=>status.push(s)};
 assert(speakGreek("Γεια σου!",opts));assert.equal(played[0].text,"Γεια σου!");assert.equal(played[0].lang,"el-GR");assert.equal(played[0].voice,v);assert.equal(played[0].rate,0.85);
 assert(!speakGreek("private learner text",opts));assert.equal(played.length,1);
 assert(!speakGreek("Γεια σου!",{...opts,speech:{getVoices:()=>[]}}));assert.match(status.at(-1),/No Greek voice/);
 assert(!speakGreek("Γεια σου!",{...opts,speech:null}));assert.match(status.at(-1),/unavailable/);
});
test("extended scenario has nine nodes and complete pronunciation",()=>{
 let node=extended.start;const seen=new Set();while(node){assert(!seen.has(node));seen.add(node);const n=extended.nodes[node];assert(cues[n.prompt]);assert(cues[n.example]);if(n.reciprocal)assert(cues[n.reciprocal.reply]);node=n.next;}assert.equal(seen.size,9);
});
test("extended scenario responds to reciprocal questions in both modes",()=>{
 for(const mode of ["guided","independent"]){
 let s=createSession(mode,extended.id);assert.equal(totalTurns(s),9);
 s=advance(submit(s,"Γεια σου! Είμαι η Μαρία"));assert.equal(totalTurns(s),8);
 s=submit(s,"Καλά, ευχαριστώ. Εσύ;");assert.equal(s.attempts.at(-1).reply,"Εγώ είμαι καλά, ευχαριστώ!");s=advance(s);
 assert.equal(s.node,"origin");s=submit(s,"Είμαι από την Αμερική. Από πού είσαι;");assert.equal(s.attempts.at(-1).reply,"Είμαι από την Ελλάδα!");s=advance(s);
 for(const [answer,reply] of [["Μένω στην Αθήνα. Εσύ;","Μένω στην Αθήνα."],["Μιλάω λίγο ελληνικά.",null],["Μου αρέσει να διαβάζω. Εσύ;","Μου αρέσει να ταξιδεύω."],["Πίνω νερό. Εσύ;","Πίνω καφέ."],["Αντίο",null]]){s=submit(s,answer);assert.notEqual(s.attempts.at(-1).result,"unsupported");assert.equal(s.attempts.at(-1).reply,reply);s=advance(s);}
 assert(s.finished);assert.equal(summary(s).completed,8);
 }
 assert.equal(evaluate("origin","μήλο. Εσύ;",extended.id),"unsupported");
 assert.equal(evaluate("origin","Ειμαι απο την Αμερικη. Εσυ;",extended.id),"accent");
 assert.throws(()=>createSession("guided","missing"));
});
test("body scenario exercises seven curriculum verbs, accents, plurals and reciprocal questions",()=>{
 let node=body.start;const seen=new Set();while(node){assert(!seen.has(node));seen.add(node);const n=body.nodes[node];assert(cues[n.prompt]);assert(cues[n.example]);if(n.reciprocal)assert(cues[n.reciprocal.reply]);node=n.next;}assert.equal(seen.size,12);
 for(const mode of ["guided","independent"]){
 let s=createSession(mode,body.id);assert.equal(totalTurns(s),12);
 for(const answer of ["Βλέπω με τα μάτια μου. Εσύ;","Ακούω με τα αφτιά μου","Αναπνέω από τη μύτη","Στο στόμα","Τρώω ψωμί. Εσύ;","Πίνω νερό. Τι πίνεις;","Πέντε δάκτυλα","Περπατώ με τα πόδια μου","Τρέχω και περπατώ","Ο Ερμής τρέχει","Ακούμε μουσική","Αντίο"]){
 s=submit(s,answer);assert.equal(s.attempts.at(-1).result,"accepted");if(s.node==="sight")assert.equal(s.attempts.at(-1).reply,"Βλέπω με τα μάτια μου.");if(s.node==="eating")assert.equal(s.attempts.at(-1).reply,"Τρώω ψωμί.");if(s.node==="drinking")assert.equal(s.attempts.at(-1).reply,"Πίνω καφέ.");s=advance(s);}
 assert(s.finished);assert.equal(summary(s).completed,12);assert.equal(totalTurns(s),12);}
 assert.equal(evaluate("hearing","Ακουω με τα αυτια μου",body.id),"accent");
 assert.equal(evaluate("sight","Ακούω με τα αυτιά μου",body.id),"unsupported");
 assert.equal(evaluate("third","Ο Ερμής τρέχω",body.id),"unsupported");
 assert.equal(evaluate("plural","Ακούω μουσική",body.id),"unsupported");
});
test("body scenario gives limited explicit conjugation corrections",()=>{
 let s=createSession("guided",body.id);for(let i=0;i<9;i++)s=advance(s,{skip:true});assert.equal(s.node,"third");
 s=submit(s,"Ο Ερμής τρέχω");assert.match(s.attempts.at(-1).correction,/Use τρέχει/);assert.equal(advance(s),s);
 s=advance(submit(s,"Ο Ερμής τρέχει"));assert.equal(s.node,"plural");s=submit(s,"Ακούω μουσική");assert.match(s.attempts.at(-1).correction,/Use ακούμε/);
 s=submit(s,"μήλο");assert.equal(s.attempts.at(-1).correction,null);
});
test("food and drink responses, accent feedback and targeted person corrections",()=>{
 for(const a of ["Τρώω μήλα","Εγώ τρώω ένα μήλο","Αυγά","Τρώω ψωμί και αυγά","Δεν τρώω κρέας"])assert.equal(evaluate("eating",a,body.id),"accepted");
 for(const a of ["Πίνω καφέ","Εγώ πίνω νερό","Τσάι"])assert.equal(evaluate("drinking",a,body.id),"accepted");
 assert.equal(evaluate("eating","Τρωω ψωμι",body.id),"accent");
 assert.equal(evaluate("drinking","Πινω νερο",body.id),"accent");
 for(const mode of ["guided","independent"]){
  let s=createSession(mode,body.id);for(let i=0;i<4;i++)s=advance(s,{skip:true});assert.equal(s.node,"eating");
  s=submit(s,"Τρως ψωμί");assert.match(s.attempts.at(-1).correction,/Use τρώω/);
  if(mode==="guided")assert.equal(advance(s),s);
  s=submit(s,"Τρώω ψωμί");s=advance(s);assert.equal(s.node,"drinking");
  s=submit(s,"Πίνεις νερό");assert.match(s.attempts.at(-1).correction,/Use πίνω/);
  if(mode==="guided")assert.equal(advance(s),s);
  s=submit(s,"Διαβάζω");assert.equal(s.attempts.at(-1).result,"unsupported");assert.equal(s.attempts.at(-1).correction,null);
 }
});
test("every guided alternative has an English translation and pronunciation",()=>{
 for(const s of [scenario,extended,body])for(const [id,n] of Object.entries(s.nodes)){
  assert(n.exampleTranslation?.trim(),id);assert(cues[n.example],id);assert.notEqual(evaluate(id,n.example,s.id),"unsupported");
 }
});
test("automatically offered example marks a retry as assisted but does not grade independent mode",()=>{
 let s=submit(createSession(),"μήλο");s=revealHelp(s);s=advance(submit(s,"Γεια σου!"));assert.equal(summary(s).assisted,1);assert.equal(summary(s).acceptedIndependent,0);
 s=submit(createSession("independent"),"μήλο");assert.equal(revealHelp(s),s);s=advance(s);assert.equal(summary(s).assisted,0);
});

test("recognize transposed greeting letters without awarding exact correctness",()=>{
 for(const mode of ["guided","independent"]){
  let s=submit(createSession(mode),"Γεαι σου!");
  assert.equal(s.attempts.at(-1).result,"spelling");
  assert.match(s.attempts.at(-1).correction,/Γεια σου!/);
  s=advance(s);assert.equal(s.node,"name");assert.equal(summary(s).acceptedIndependent,0);assert.equal(summary(s).unsupported,0);
 }
 for(const a of ["Γεαι","ΓΕΑΙ ΣΟΥ!","Γεαι σας"])assert.equal(evaluate("greeting",a),"spelling");
 assert.equal(evaluate("greeting","Γεια σου!"),"accepted");
 assert.equal(evaluate("greeting","Γεαι μήλο"),"unsupported");
 assert.equal(evaluate("feeling","Γεαι σου"),"unsupported");
});

test("short meeting supports reciprocal questions and additional beginner feelings",()=>{
 for(const a of ["Είμαι καλά, ευχαριστώ","Είμαι κουρασμένη","Είμαι κουρασμένος","Δεν είμαι καλά","Είμαι χαρούμενη"])assert.equal(evaluate("feeling",a),"accepted");
 for(const mode of ["guided","independent"]){
  let opening=submit(createSession(mode),"Γεια σου! Τι κάνεις;");assert.equal(opening.attempts.at(-1).result,"accepted");assert.equal(opening.attempts.at(-1).reply,"Εγώ είμαι καλά, ευχαριστώ!");assert.equal(advance(opening).node,"name");
  let s=createSession(mode);s=advance(submit(s,"Γεια σου! Με λένε Άννα"));
  s=submit(s,"Καλά, ευχαριστώ. Εσύ;");assert.equal(s.attempts.at(-1).reply,"Εγώ είμαι καλά, ευχαριστώ!");
  assert.equal(acknowledgmentFor(s)?.text,mode==="guided"?"Χαίρομαι!":undefined);
  s=advance(s);s=advance(submit(s,"Αντίο"));assert(s.finished);assert.equal(summary(s).acceptedIndependent,2);
 }
});
test("context-aware answers distinguish feelings, interests and drinks",()=>{
 for(const [id,answer,expected] of [["feeling","Είμαι κουρασμένη","Καταλαβαίνω."],["feeling","Καλά","Χαίρομαι!"],["hobby","Μου αρέσει να διαβάζω","Μου αρέσει και το διάβασμα."],["language","Δεν μιλάω ελληνικά","Σιγά σιγά!"],["drink","Πίνω νερό","Κι εγώ πίνω νερό."],["drink","Δεν πίνω καφέ","Καταλαβαίνω."]]){
  const s=submit({...createSession("guided",extended.id),node:id},answer);
  assert.equal(acknowledgmentFor(s).text,expected);
  assert.equal(acknowledgmentFor({...s,mode:"independent"}),null);
 }
 const s=submit({...createSession(),node:"feeling"},"Έχω ένα βιβλίο");assert.equal(acknowledgmentFor(s),null);assert.equal(advance(s),s);
});
test("every authored contextual acknowledgment and coached alternative has translation, cue and supported answer",()=>{
 for(const sc of [scenario,extended,body])for(const [id,node] of Object.entries(sc.nodes)){
  const session={...createSession("guided",sc.id),node:id};
  for(const a of node.accepted){
   const ack=acknowledgmentFor(submit(session,a));
   if(ack){assert(ack.translation);assert(cues[ack.text],ack.text);}
  }
  const coach=coachingFor(session);
  if(coach){assert(coach.detail);assert(coach.alternative.translation);assert(cues[coach.alternative.text]);assert.notEqual(evaluate(id,coach.alternative.text,sc.id),"unsupported");}
  assert.equal(coachingFor({...session,mode:"independent"}),null);
 }
});
test("nickname is optional, validated, session-only and not a speech phrase",()=>{
 assert(validNickname("Νίκο"));assert(validNickname("Andrea"));assert(!validNickname("a b"));assert(!validNickname("<script>"));assert(!validNickname("A".repeat(25)));
 const s=createSession("guided",scenario.id,"Νίκο");assert.equal(s.nickname,"Νίκο");assert.equal(createSession().nickname,"");assert(!Object.hasOwn(cues,s.nickname));
});
test("nickname skips redundant name question and adjusts turn count without awarding an introduction",()=>{
 for(const [id,turns] of [[scenario.id,3],[extended.id,8]]){
  let s=createSession("guided",id,"Νίκο");assert.equal(totalTurns(s),turns);
  s=submit(s,"Γεια σου");assert.equal(s.attempts.at(-1).result,"accepted");assert.equal(acknowledgmentFor(s).text,"Χαίρομαι που είσαι εδώ!");
  s=advance(s);assert.equal(s.node,"feeling");assert.equal(totalTurns(s),turns);assert.equal(summary(s).pattern,0);
  assert.equal(summary(s).acceptedIndependent,1);
  let skipped=advance(createSession("guided",id,"Νίκο"),{skip:true});assert.equal(skipped.node,"feeling");
  const without=createSession("guided",id);assert.equal(advance(submit(without,"Γεια σου")).node,"name");
  const independent=createSession("independent",id,"Νίκο");assert.equal(independent.nickname,"");assert.equal(totalTurns(independent),turns+1);assert.equal(advance(submit(independent,"Γεια σου")).node,"name");
 }
 assert.equal(totalTurns(createSession("guided",body.id,"Νίκο")),12);
 let s=createSession("guided",scenario.id,"Νίκο");for(const a of ["Γεια σου","Καλά","Αντίο"])s=advance(submit(s,a));assert(s.finished);assert.equal(summary(s).completed,3);assert.equal(summary(s).pattern,0);
});
test("greeting acknowledgment is immediately available with translation and pronunciation; no false or double reply",()=>{
 for(const a of ["Γεια σου","Χαίρετε","Καλημερα","Γεαι σου","Γεια σου! Με λένε Άννα"]){
  const ack=acknowledgmentFor(submit(createSession(),a));assert.equal(ack.text,"Χαίρομαι που είσαι εδώ!");assert.equal(ack.translation,"I’m glad you’re here!");assert(cues[ack.text]);
 }
 assert.equal(acknowledgmentFor(submit(createSession(),"Γεια σου! Τι κάνεις;")),null);
 assert.equal(acknowledgmentFor(submit(createSession(),"μήλο")),null);
 assert.equal(acknowledgmentFor(submit(createSession("independent"),"Γεια σου")),null);
});
test("standalone reciprocal questions are answered, not graded or advanced",()=>{
 for(const mode of ["guided","independent"]){
  let s=createSession(mode);
  s=advance(submit(s,"Γεια σου"));s=advance(submit(s,"Με λένε Μαρία"));
  for(const a of ["Τι κάνετε","Τι κάνεις","Πώς είστε;","Εσύ;","Κι εσύ;","Τι κανεις"]){
   assert.equal(evaluate("feeling",a),"reciprocal-only");
   s=submit(s,a);
   assert.equal(s.attempts.at(-1).result,"reciprocal-only");
   assert.equal(s.attempts.at(-1).reply,"Εγώ είμαι καλά, ευχαριστώ!");
   assert.equal(advance(s),s);
   assert.equal(acknowledgmentFor(s),null);
  }
  s=advance(submit(s,"Καλά ευχαριστώ"));assert.equal(s.node,"farewell");
  s=submit(s,"Εσύ;");assert.equal(s.attempts.at(-1).result,"reciprocal-only");assert.equal(s.attempts.at(-1).reply,"Εγώ είμαι καλά, ευχαριστώ!");assert.equal(advance(s),s);
  s=advance(submit(s,"Αντίο"));assert(s.finished);assert.equal(summary(s).acceptedIndependent,3);assert.equal(summary(s).unsupported,0);
 }
});
test("combined polite and short questions are supported without accepting unrelated answers",()=>{
 for(const a of ["Καλά ευχαριστώ. Τι κάνετε;","Καλά ευχαριστώ. Εσείς;","Καλά ευχαριστώ. Πώς είστε;"]){
  const s=submit({...createSession(),node:"feeling"},a);
  assert.equal(s.attempts.at(-1).result,"accepted");assert.equal(s.attempts.at(-1).reply,"Εγώ είμαι καλά, ευχαριστώ!");
 }
 assert.equal(evaluate("feeling","Μήλο. Τι κάνετε;"),"unsupported");
 assert.equal(evaluate("farewell","Εσύ;"),"unsupported");
 assert.equal(evaluate("greeting","Εσύ;"),"unsupported");
});
test("extended farewell uses the preceding topic and all reciprocal replies have a translation and cue",()=>{
 for(const sc of [scenario,extended,body])for(const node of Object.values(sc.nodes)){
  if(node.reciprocal){assert(reciprocalTranslations[node.reciprocal.reply]);assert(cues[node.reciprocal.reply]);}
 }
 let s={...createSession("guided",extended.id),node:"drink"};
 s=advance(submit(s,"Πίνω νερό"));s=submit(s,"Εσύ;");
 assert.equal(s.attempts.at(-1).reply,"Πίνω καφέ.");
 assert(cues["Εσύ πώς είσαι;"]);
});
test("elliptical questions at introduction and name receive contextual answers",()=>{
 for(const mode of ["guided","independent"]){
  let s=createSession(mode);
  s=submit(s,"Εσύ;");assert.equal(s.attempts.at(-1).result,"reciprocal-only");
  assert.equal(s.attempts.at(-1).reply,"Με λένε Ερμή.");assert.equal(advance(s),s);
  s=advance(submit(s,"Γεια σου"));assert.equal(s.node,"name");
  for(const q of ["Εσύ;","Κι εσύ;","Πώς σε λένε;","Πώς σας λένε;"]){
   s=submit(s,q);assert.equal(s.attempts.at(-1).result,"reciprocal-only");
   assert.equal(s.attempts.at(-1).reply,"Με λένε Ερμή.");assert.equal(advance(s),s);
  }
  s=submit(s,"Τι κάνεις;");assert.equal(s.attempts.at(-1).reply,"Εγώ είμαι καλά, ευχαριστώ!");
  s=advance(submit(s,"Με λένε Άννα"));assert.equal(s.node,"feeling");
  s=advance(s,{skip:true});s=submit(s,"Εσύ;");assert.equal(s.attempts.at(-1).reply,"Εγώ είμαι καλά, ευχαριστώ!");
 }
 assert(cues["Με λένε Ερμή."]);assert.equal(reciprocalTranslations["Με λένε Ερμή."],"My name is Ermis.");
});
test("feedback does not suggest asking a question already asked",()=>{
 let s={...createSession(),node:"feeling"};
 assert(responseCoachingFor(submit(s,"Καλά")));
 for(const q of ["Εσύ;","Τι κάνεις;","Καλά, ευχαριστώ. Εσύ;"]){
  const asked=submit(s,q);assert(asked.attempts.at(-1).reply);assert.equal(responseCoachingFor(asked),null);assert.match(coachingFor(asked).detail,/already asked/);
  assert.equal(responseCoachingFor(submit(asked,"Καλά")),null);
 }
});


test("café ordering, unsupported responses, five turns and pronunciation",()=>{
 for(const mode of ["guided","independent"]){
  let s=createSession(mode,"cafe");
  assert.equal(totalTurns(s),5);
  assert.equal(evaluate("table","άσχετο","cafe"),"unsupported");
  for(const n of Object.values(cafe.nodes)){
   assert(cues[n.prompt]&&cues[n.example]);
   s=submit(s,n.example);assert.equal(s.attempts.at(-1).result,"accepted");
   if(mode==="guided")assert(cues[acknowledgmentFor(s).text]);
   s=advance(s);
  }
  assert(s.finished&&s.turns.length===5);
 }
});

test("café accepts party sizes across both modes and keeps accent feedback relevant",()=>{
 for(const mode of ["guided","independent"]){
  const s=submit(createSession(mode,"cafe"),"Για τρία, παρακαλώ");
  assert.equal(s.attempts[0].result,"accepted");
  assert.equal(advance(s).node,"order");
 }
 for(let i=1;i<=99;i++)assert.equal(evaluate("table","Για "+i+", παρακαλώ","cafe"),"accepted");
 for(const phrase of ["ένα άτομο","για έναν, παρακαλώ","δύο","Για τρεις","για τρία άτομα, παρακαλώ","Τέσσερις","για τέσσερα","Πέντε, παρακαλώ!","για εφτά","Για οκτώ άτομα","Για δεκατρείς","είκοσι τέσσερα άτομα","Για 6 άτομα","ενενήντα εννέα"])
  assert.equal(evaluate("table",phrase,"cafe"),"accepted",phrase);
 for(const bad of ["για","παρακαλώ","Για 0","Για 2,5","για τρεις άτομα","για δύο άτομο","Για τρία καφέ","Για 100"])
  assert.equal(evaluate("table",bad,"cafe"),"unsupported",bad);
 const a=submit(createSession("guided","cafe"),"Για τρια, παρακαλω").attempts[0];
 assert.equal(a.result,"accent");assert.equal(a.correction,"για τρία, παρακαλώ");
 assert.equal(evaluate("order","Για τρία, παρακαλώ","cafe"),"unsupported");
});

// Exercise the actual session state machine, including shared turns, with novel replies.
const cases={
 greeting:["Γεια σου, Ερμή!","Πέντε"],
 name:["Εμένα με λένε Ιωάννα.","Πίνω καφέ"],
 feeling:["Είμαι μια χαρά, ευχαριστώ πολύ!","Έχω ένα βιβλίο"],
 farewell:["Τα λέμε αύριο!","Νερό"],
 origin:["Κατάγομαι από την Κρήτη.","Μένω στην Κρήτη"],
 residence:["Ζω στο Ντένβερ.","Από το Ντένβερ"],
 language:["Ναι, μιλάω λίγα ελληνικά.","Εγώ μιλάς ελληνικά"],
 hobby:["Μου αρέσει να τραγουδάω στη χορωδία.","Μου αρέσει να τρέχεις"],
 drink:["Εγώ πίνω νερό.","Πίνεις νερό"],
 sight:["Γεια σου! Βλέπω με τα μάτια μου.","Με τα αυτιά μου"],
 hearing:["Με τα αφτιά μου ακούω.","Με τα μάτια"],
 breathing:["Αναπνέω και από τα δύο.","Από τα μάτια"],
 mouth:["Μέσα στο στόμα μας.","Μέσα στο χέρι"],
 eating:["Τρώω συνήθως γιαούρτι με μέλι.","Τρως γιαούρτι"],
 drinking:["Πίνω συνήθως χυμό.","Τρώω χυμό"],
 fingers:["Συνήθως έχει πέντε δάχτυλα.","Έχει έξι δάχτυλα"],
 walking:["Εγώ περπατώ με τα πόδια μου.","Με τα χέρια"],
 running:["Περπατάω συνήθως.","Τρέχεις"],
 third:["Τώρα τρέχει.","Ο Ερμής τρέχω"],
 plural:["Εμείς ακούμε μαζί μουσική.","Ακούω μουσική"],
 table:["Ένα τραπέζι για τρία άτομα, παρακαλώ.","Για τρία καφέ"],
 order:["Θα πάρω έναν ελληνικό καφέ, παρακαλώ.","Θα ήθελα ένα σάντουιτς"],
 snack:["Ναι, θα ήθελα μία τυρόπιτα, παρακαλώ.","Με κάρτα"],
 bill:["Όχι, τίποτα άλλο, ευχαριστώ.","Για τρία"],
 pay:["Θα πληρώσω με κάρτα.","Με τσάι"]
};
for(const route of [scenario,extended,body,cafe]){
 for(const mode of ["guided","independent"])test(route.id+" "+mode+" alternate answers and near misses",()=>{
  let s=createSession(mode,route.id);
  for(const id of Object.keys(route.nodes)){
   assert.equal(s.node,id);
   const [yes,no]=cases[id];
   assert.equal(evaluate(id,no,route.id),"unsupported",no);
   if(mode==="guided")assert.equal(advance(submit(s,no)).node,id);
   const next=submit(s,yes);
   assert.equal(next.attempts.at(-1).result,id==="name"?"pattern":"accepted",yes);
   s=advance(next);
  }
  assert(s.finished);assert.equal(summary(s).unsupported,0);assert.equal(summary(s).assisted,0);
 });
}
test("politeness, stress, word order and reciprocal replies stay scoped",()=>{
 for(const [route,key,values] of [
  [scenario,"name",["Εγώ είμαι η Δήμητρα","Εμένα με λένε Στέλιο"]],
  [scenario,"greeting",["Καλημέρα, Ερμή","Γεια σου Ερμή! Με λένε Νίκη"]],
  [scenario,"farewell",["Ευχαριστώ, επίσης","Καλό βράδυ"]],
  [extended,"origin",["Είμαι από το Κολοράντο","Από τις ΗΠΑ"]],
  [extended,"hobby",["Να χορεύω","Ταξιδεύω"]],
  [body,"fingers",["Έχει 5","Κάθε χέρι έχει 5 δάκτυλα"]],
  [cafe,"table",["Είμαστε τρεις","Είμαστε τέσσερα άτομα","Ένα τραπέζι για δύο"]],
  [cafe,"order",["Έναν καφέ χωρίς ζάχαρη, παρακαλώ","Θα ήθελα δύο καφέδες"]],
  [cafe,"snack",["Ναι, παρακαλώ","Όχι, δεν πεινάω"]],
  [cafe,"bill",["Μπορώ να έχω τον λογαριασμό;","Μόνο τον λογαριασμό, παρακαλώ"]],
  [cafe,"pay",["Κάρτα, παρακαλώ","Με την κάρτα μου","Με μετρητά, ευχαριστώ"]]
 ])for(const v of values)assert(["pattern","accepted"].includes(evaluate(key,v,route.id)),v);
 const a=submit({...createSession("guided",extended.id),node:"residence"},"Ζω στο Ντένβερ. Εσύ;").attempts[0];
 assert.equal(a.reply,"Μένω στην Αθήνα.");assert.equal(a.result,"accepted");
 const b=submit({...createSession("guided",cafe.id),node:"pay"},"Θα πληρωσω με καρτα").attempts[0];
 assert.equal(b.result,"accent");assert.equal(b.correction,"θα πληρώσω με κάρτα");
 for(const id of ["drink","drinking"])for(const v of ["Εγώ πίνω γάλα","Συνήθως πίνω τσάι","Πίνω χυμό συνήθως"])
  assert.equal(evaluate(id,v,id==="drink"?extended.id:body.id),"accepted");
});

test("accent coaching includes the matching reciprocal response",()=>{
 const a=submit({...createSession("guided",extended.id),node:"residence"},"Ζω στο Ντενβερ. Εσυ;").attempts[0];
 assert.equal(a.result,"accent");
 assert.equal(a.correction,"ζω στο ντένβερ. εσύ;");
});
test("accent coaching for introductions preserves personal names",()=>{
 const s=submit({...createSession(),node:"name"},"Με λενε Andrea");
 assert.equal(s.attempts[0].correction,"Με λένε Andrea");
});
console.log(count+" tests passed");
