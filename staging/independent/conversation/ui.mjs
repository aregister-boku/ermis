import {scenario,createSession,revealHelp,submit,advance,summary,totalTurns} from "./meeting.mjs?v=1.1.0";
const $=id=>document.getElementById(id);let session=null;
const show=id=>["setup","practice","review"].forEach(k=>$(k).hidden=k!==id);
const avatar=(expression,size=56)=>{const i=document.createElement("img");i.src="../characters/hermes/hermes-"+expression+".webp";i.alt="";i.width=size;i.height=size;return i;};
function line(who,text,expression="neutral"){
 const div=document.createElement("div");div.className="message"+(who==="You"?" learner":"");
 const bubble=document.createElement("div");bubble.className="bubble";
 const name=document.createElement("strong");name.textContent=who;
 const p=document.createElement("p");p.lang="el";p.textContent=text;
 bubble.append(name,p);if(who==="Hermes")div.append(avatar(expression));div.append(bubble);$("transcript").append(div);
}
function nextPrompt(){
 if(session.finished){review(false);return;}
 const node=scenario.nodes[session.node];
 $("progress").textContent="Turn "+(session.turns.length+1)+" of "+totalTurns(session);
 line("Hermes",node.prompt,session.mode==="guided"?node.expression:"neutral");
 $("assistance").hidden=session.mode!=="guided";$("hintText").hidden=true;$("hintText").textContent="";
 $("feedback").textContent="";$("continue").hidden=true;$("reply").hidden=false;$("answer").value="";$("answer").focus();
}
$("start").addEventListener("click",()=>{
 session=createSession(document.querySelector("input[name=mode]:checked").value);
 $("transcript").replaceChildren();show("practice");nextPrompt();
});
$("hint").addEventListener("click",()=>{session=revealHelp(session);const n=scenario.nodes[session.node];$("hintText").textContent=n.translation+" "+n.hint;$("hintText").hidden=false;});
$("reply").addEventListener("submit",e=>{
 e.preventDefault();const answer=$("answer").value.trim();const newer=submit(session,answer);if(newer===session)return;session=newer;
 line("You",answer);$("answer").value="";
 const result=session.attempts.at(-1).result;
 if(result==="unsupported"&&session.mode==="guided"){line("Hermes","Μπορείς να το πεις αλλιώς;","thoughtful");$("feedback").textContent="This prototype cannot evaluate that response. Try another expression or move on.";return;}
 if(session.mode==="guided"){
 const feedback={accepted:"Supported response — well done.",accent:"Meaning recognized; check the accents in the example.",pattern:"Introduction pattern recognized; the name itself is not graded.","pattern-accent":"Introduction pattern recognized; check the accents."};
 $("feedback").textContent=feedback[result];
 line("Hermes",result==="accepted"||result==="pattern"?"Ωραία!":"Πολύ καλά!",result==="accepted"||result==="pattern"?"encouraging":"explaining");
 }else{$("feedback").textContent="Response recorded.";}
 $("assistance").hidden=true;$("reply").hidden=true;$("continue").hidden=false;$("continue").focus();
});
$("continue").addEventListener("click",()=>{session=advance(session);nextPrompt();});
$("skip").addEventListener("click",()=>{session=advance(session,{skip:true});nextPrompt();});
$("exit").addEventListener("click",()=>{if(confirm("End this conversation and review your completed turns?"))review(true);});
function review(early){
 show("review");$("reviewTitle").textContent=early?"Conversation ended":"Conversation complete";
 $("review").querySelector("img").src="../characters/hermes/hermes-"+(early?"neutral":"celebrating")+".webp";
 const stats=summary(session);$("reviewStats").textContent=stats.completed+" of "+totalTurns(session)+" turns completed · "+stats.acceptedIndependent+" independently accepted fixed responses · "+stats.pattern+" introductions recognized · "+stats.assisted+" assisted · "+stats.skipped+" moved on · "+stats.unsupported+" turns with unsupported responses.";
 $("reviewTurns").replaceChildren();
 const turns=[...session.turns];if(early&&session.node&&session.attempts.length)turns.push({node:session.node,attempts:session.attempts,skipped:false});
 for(const turn of turns){const n=scenario.nodes[turn.node];const row=document.createElement("div");row.className="review-row";const heading=document.createElement("strong");heading.lang="el";heading.textContent=n.prompt;row.append(heading);
 for(const a of turn.attempts){const p=document.createElement("p");p.textContent=a.answer+" — "+({accepted:"Accepted",accent:"Meaning recognized; accents differ",pattern:"Introduction pattern recognized","pattern-accent":"Introduction pattern recognized; accents differ",unsupported:"Not evaluated"}[a.result]);row.append(p);}
 const example=document.createElement("p");example.textContent=(turn.skipped?"Moved on. ":"")+"Example response: "+n.example+" | Hermes’s question or message: "+n.translation;row.append(example);$("reviewTurns").append(row);}
 $("reviewTitle").focus();
}
$("restart").addEventListener("click",()=>{session=null;$("transcript").replaceChildren();$("reviewTurns").replaceChildren();show("setup");$("start").focus();});
