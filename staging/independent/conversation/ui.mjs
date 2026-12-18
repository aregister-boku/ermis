import {scenarioFor,createSession,revealHelp,submit,advance,summary,totalTurns} from "./meeting.mjs?v=1.6.0";
import {cues,speakGreek,stopGreek} from "./pronunciation.mjs?v=1.6.0";
const $=id=>document.getElementById(id);let session=null;
const show=id=>["setup","practice","review"].forEach(k=>$(k).hidden=k!==id);
const avatar=(expression,size=56)=>{const i=document.createElement("img");i.src="../characters/hermes/hermes-"+expression+".webp";i.alt="";i.width=size;i.height=size;return i;};
function pronunciationControls(text,showCue){
 const controls=document.createElement("div");controls.className="pronunciation-controls";
 const listen=document.createElement("button");listen.type="button";listen.className="secondary audio-button";listen.textContent="Listen";listen.setAttribute("aria-label","Listen to Greek: "+text);
 const status=document.createElement("span");status.className="audio-status";status.setAttribute("role","status");
 listen.addEventListener("click",()=>speakGreek(text,{onStatus:message=>{status.textContent=message;}}));
 controls.append(listen);
 if(showCue&&cues[text]){
  const toggle=document.createElement("button");toggle.type="button";toggle.className="secondary audio-button";toggle.textContent="Pronunciation";toggle.setAttribute("aria-expanded","false");toggle.setAttribute("aria-label","Show pronunciation: "+text);
  const cue=document.createElement("p");cue.className="pronunciation-cue";cue.hidden=true;cue.textContent=cues[text]+" (approximate)";
  toggle.addEventListener("click",()=>{cue.hidden=!cue.hidden;toggle.setAttribute("aria-expanded",String(!cue.hidden));});
  controls.append(toggle,cue);
 }
 controls.append(status);return controls;
}
function line(who,text,expression="neutral",translation=null){
 const div=document.createElement("div");div.className="message"+(who==="You"?" learner":"");
 const bubble=document.createElement("div");bubble.className="bubble";
 const name=document.createElement("strong");name.textContent=who;
 const p=document.createElement("p");p.lang="el";p.textContent=text;
 bubble.append(name,p);if(translation){const gloss=document.createElement("div");gloss.textContent=translation;bubble.append(gloss);}if(who==="Hermes"){div.append(avatar(expression));if(cues[text])bubble.append(pronunciationControls(text,session.mode==="guided"));}div.append(bubble);$("transcript").append(div);
}
function nextPrompt(){
 stopGreek();
 if(session.finished){review(false);return;}
 const node=scenarioFor(session).nodes[session.node];
 $("progress").textContent="Turn "+(session.turns.length+1)+" of "+totalTurns(session);
 line("Hermes",node.prompt,session.mode==="guided"?node.expression:"neutral");
 $("assistance").hidden=session.mode!=="guided";$("hintText").hidden=true;$("hintText").textContent="";
 $("feedback").textContent="";clearSuggestion();$("continue").hidden=true;$("reply").hidden=false;$("answer").value="";$("answer").focus();
}
$("start").addEventListener("click",()=>{
 session=createSession(document.querySelector("input[name=mode]:checked").value,document.querySelector("input[name=scenario]:checked").value);
 $("scenarioTitle").textContent=scenarioFor(session).title;
 $("transcript").replaceChildren();show("practice");nextPrompt();
});
$("hint").addEventListener("click",()=>{session=revealHelp(session);const n=scenarioFor(session).nodes[session.node];$("hintText").textContent=n.translation+" "+n.hint;$("hintText").hidden=false;});
function clearSuggestion(){
 $("suggestion").replaceChildren();$("suggestion").hidden=true;
}
function showSuggestion(n){
 clearSuggestion();
 const box=$("suggestion");
 const question=document.createElement("p");question.textContent="Hermes’s question: "+n.translation;
 const label=document.createElement("strong");label.textContent="Try this response:";
 const greek=document.createElement("p");greek.lang="el";greek.className="greek";greek.textContent=n.example;
 const english=document.createElement("p");english.textContent=n.exampleTranslation;
 const use=document.createElement("button");use.type="button";use.className="secondary";use.textContent="Use example";
 use.addEventListener("click",()=>{$("answer").value=n.example;$("answer").focus();});
 box.append(question,label,greek,english,pronunciationControls(n.example,true),use);
 box.hidden=false;
}
$("reply").addEventListener("submit",e=>{
 e.preventDefault();const answer=$("answer").value.trim();const newer=submit(session,answer);if(newer===session)return;session=newer;
 line("You",answer);$("answer").value="";
 const result=session.attempts.at(-1).result;
 if(result==="unsupported"&&session.mode==="guided"){line("Hermes","Μπορείς να το πεις αλλιώς;","thoughtful","Can you say it another way?");$("feedback").textContent=session.attempts.at(-1).correction||"This prototype cannot evaluate that response. It may still be valid Greek. Try the example below or write your own response.";session=revealHelp(session);showSuggestion(scenarioFor(session).nodes[session.node]);return;}
 clearSuggestion();
 if(session.mode==="guided"){
 const feedback={accepted:"Supported response — well done.",accent:"Meaning recognized; check the accents in the example.",pattern:"Introduction pattern recognized; the name itself is not graded.","pattern-accent":"Introduction pattern recognized; check the accents."};
 $("feedback").textContent=feedback[result];
 if(scenarioFor(session).id==="meeting-hermes")line("Hermes",result==="accepted"||result==="pattern"?"Ωραία!":"Πολύ καλά!",result==="accepted"||result==="pattern"?"encouraging":"explaining");
 }else{$("feedback").textContent="Response recorded.";}
 const reciprocal=session.attempts.at(-1).reply;
 if(reciprocal)line("Hermes",reciprocal,session.mode==="guided"?"attentive":"neutral");
 $("assistance").hidden=true;$("reply").hidden=true;$("continue").hidden=false;$("continue").focus();
});
$("continue").addEventListener("click",()=>{session=advance(session);nextPrompt();});
$("skip").addEventListener("click",()=>{session=advance(session,{skip:true});nextPrompt();});
$("exit").addEventListener("click",()=>{if(confirm("End this conversation and review your completed turns?"))review(true);});
function review(early){
 stopGreek();
 show("review");$("reviewTitle").textContent=early?"Conversation ended":"Conversation complete";
 $("review").querySelector("img").src="../characters/hermes/hermes-"+(early?"neutral":"celebrating")+".webp";
 const stats=summary(session);$("reviewStats").textContent=stats.completed+" of "+totalTurns(session)+" turns completed · "+stats.acceptedIndependent+" independently accepted fixed responses · "+stats.pattern+" introductions recognized · "+stats.assisted+" assisted · "+stats.skipped+" moved on · "+stats.unsupported+" turns with unsupported responses.";
 $("reviewTurns").replaceChildren();
 const turns=[...session.turns];if(early&&session.node&&session.attempts.length)turns.push({node:session.node,attempts:session.attempts,skipped:false});
 for(const turn of turns){const n=scenarioFor(session).nodes[turn.node];const row=document.createElement("div");row.className="review-row";const heading=document.createElement("strong");heading.lang="el";heading.textContent=n.prompt;row.append(heading,pronunciationControls(n.prompt,true));
 for(const a of turn.attempts){const p=document.createElement("p");p.textContent=a.answer+" — "+({accepted:"Accepted",accent:"Meaning recognized; accents differ",pattern:"Introduction pattern recognized","pattern-accent":"Introduction pattern recognized; accents differ",unsupported:"Not evaluated"}[a.result])+(a.correction?" · "+a.correction:"");row.append(p);}
 const example=document.createElement("p");example.textContent=(turn.skipped?"Moved on. ":"")+"Example response: ";const greek=document.createElement("span");greek.lang="el";greek.textContent=n.example;example.append(greek," — "+n.exampleTranslation+" | Hermes’s question or message: "+n.translation);row.append(example,pronunciationControls(n.example,true));$("reviewTurns").append(row);}
 $("reviewTitle").focus();
}
$("restart").addEventListener("click",()=>{stopGreek();session=null;$("transcript").replaceChildren();$("reviewTurns").replaceChildren();show("setup");$("start").focus();});
