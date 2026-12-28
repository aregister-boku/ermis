import {scenarioFor,createSession,revealHelp,submit,advance,summary,totalTurns,validNickname,acknowledgmentFor,coachingFor,responseCoachingFor,reciprocalTranslations} from "./meeting.mjs?v=1.9.2";
import {cues,speakGreek,stopGreek} from "./pronunciation.mjs?v=1.8.1";
const $=id=>document.getElementById(id);let session=null;
const show=id=>["setup","practice","review"].forEach(k=>$(k).hidden=k!==id);
const avatar=(expression,size=56)=>{const i=document.createElement("img");i.src="../characters/hermes/hermes-"+expression+".webp";i.alt="";i.width=size;i.height=size;return i;};
function pronunciationControls(text,showCue){
 const controls=document.createElement("div");controls.className="pronunciation-controls";
 const listen=document.createElement("button");listen.type="button";listen.className="secondary audio-button";listen.textContent="Listen";listen.setAttribute("aria-label","Listen to Greek: "+text);
 const status=document.createElement("span");status.className="audio-status";status.setAttribute("role","status");
 listen.addEventListener("click",()=>speakGreek(text,{onStatus:message=>{status.textContent=message;}}));
 if(showCue&&cues[text]){
  const cue=document.createElement("p");cue.className="pronunciation-cue";cue.lang="en";cue.textContent="Pronunciation: "+cues[text]+" (approximate)";
  controls.append(cue);
 }
 controls.append(listen,status);return controls;
}
function line(who,text,expression="neutral",translation=null,displayText=text){
 const div=document.createElement("div");div.className="message"+(who==="You"?" learner":"");
 const bubble=document.createElement("div");bubble.className="bubble";
 const name=document.createElement("strong");name.textContent=who;
 const p=document.createElement("p");p.lang="el";p.textContent=displayText;
 bubble.append(name,p);if(translation){const gloss=document.createElement("div");gloss.textContent=translation;bubble.append(gloss);}if(who==="Ermis"){div.append(avatar(expression));if(cues[text]){bubble.append(pronunciationControls(text,session.mode==="guided"));if(displayText!==text){const note=document.createElement("small");note.textContent="Your nickname is not included in audio.";bubble.append(note);}}}div.append(bubble);$("transcript").append(div);
}
function nextPrompt(){
 stopGreek();
 if(session.finished){review(false);return;}
 const node=scenarioFor(session).nodes[session.node];
 $("progress").textContent="Turn "+(session.turns.length+1)+" of "+totalTurns(session);
 const display=session.mode==="guided"&&session.turns.length===0&&session.nickname?node.prompt.replace("Γεια σου!","Γεια σου, "+session.nickname+"!"):node.prompt;
 line("Ermis",node.prompt,session.mode==="guided"?node.expression:"neutral",null,display);
 $("assistance").hidden=session.mode!=="guided";$("hintText").hidden=true;$("hintText").textContent="";
 $("feedback").textContent="";clearSuggestion();$("continue").hidden=true;$("skip").hidden=false;$("reply").hidden=false;$("send").textContent="Send";$("answer").value="";$("answer").focus();
}
$("start").addEventListener("click",()=>{
 const nickname=$("nickname").value.trim();
 $("nickname").setCustomValidity(nickname&&!validNickname(nickname)?"Use one nickname of up to 24 letters, with optional apostrophe or hyphen.":"");
 if(!$("nickname").reportValidity())return;
 session=createSession(document.querySelector("input[name=mode]:checked").value,document.querySelector("input[name=scenario]:checked").value,nickname);
 $("nickname").value="";
 $("scenarioTitle").textContent=scenarioFor(session).title;
 $("transcript").replaceChildren();show("practice");nextPrompt();
});
$("hint").addEventListener("click",()=>{session=revealHelp(session);const n=scenarioFor(session).nodes[session.node];$("hintText").textContent=n.translation+" "+n.hint;$("hintText").hidden=false;showSuggestion(n);});
function clearSuggestion(){
 $("suggestion").replaceChildren();$("suggestion").hidden=true;
}
function showSuggestion(n){
 clearSuggestion();
 const box=$("suggestion");
 const question=document.createElement("p");question.textContent="Ermis’s question: "+n.translation;
 const label=document.createElement("strong");label.textContent="Try this response:";
 const greek=document.createElement("p");greek.lang="el";greek.className="greek";greek.textContent=n.example;
 const english=document.createElement("p");english.textContent=n.exampleTranslation;
 const use=document.createElement("button");use.type="button";use.className="secondary";use.textContent="Use example";
 use.addEventListener("click",()=>{$("answer").value=n.example;$("answer").focus();});
 box.append(question,label,greek,english,pronunciationControls(n.example,true),use);
 const coach=coachingFor(session);
 if(coach){
  const note=document.createElement("p");note.textContent=coach.detail;box.append(note);
  const details=document.createElement("details");const title=document.createElement("summary");title.textContent="Another way to say it";
  const alt=document.createElement("p");alt.lang="el";alt.className="greek";alt.textContent=coach.alternative.text;
  const meaning=document.createElement("p");meaning.textContent=coach.alternative.translation;
  const useAlt=document.createElement("button");useAlt.type="button";useAlt.className="secondary";useAlt.textContent="Use alternative";
  useAlt.addEventListener("click",()=>{$("answer").value=coach.alternative.text;$("answer").focus();});
  details.append(title,alt,meaning,pronunciationControls(coach.alternative.text,true),useAlt);box.append(details);
 }
 box.hidden=false;
}
$("reply").addEventListener("submit",e=>{
 e.preventDefault();if(!session||session.finished||$("reply").hidden)return;const answer=$("answer").value.trim();const newer=submit(session,answer);if(newer===session)return;session=newer;
 line("You",answer);$("answer").value="";
 const attempt=session.attempts.at(-1);
 const result=attempt.result;
 if(result==="reciprocal-only"){
  const guided=session.mode==="guided";
  line("Ermis",attempt.reply,guided?"attentive":"neutral",guided?reciprocalTranslations[attempt.reply]:null);
  if(session.node==="feeling"){
   line("Ermis","Εσύ πώς είσαι;",guided?"attentive":"neutral",guided?"And how are you?":null);
  }else if(session.node==="farewell"){
   line("Ermis","Τα λέμε!",guided?"attentive":"neutral",guided?"See you!":null);
  }else{
   const node=scenarioFor(session).nodes[session.node];
   line("Ermis",node.prompt,guided?node.expression:"neutral");
  }
  $("feedback").textContent=guided?(session.node==="feeling"?"Ermis answered your question. Now tell him how you are.":"Question understood! Now it’s your turn."):"Your turn.";
  clearSuggestion();$("hintText").hidden=true;$("hintText").textContent="";$("send").textContent="Send";$("answer").focus();return;
 }
 if(result==="unsupported"&&session.mode==="guided"){line("Ermis","Μπορείς να το πεις αλλιώς;","thoughtful","Can you say it another way?");$("feedback").textContent=session.attempts.at(-1).correction||"This prototype cannot evaluate that response. It may still be valid Greek. Try the example below or write your own response.";session=revealHelp(session);showSuggestion(scenarioFor(session).nodes[session.node]);$("send").textContent="Try again";$("answer").focus();return;}
 clearSuggestion();
 if(session.mode==="guided"){
 const feedback={accepted:"Supported response — well done.",accent:attempt.correction?"Meaning recognized. Check the accents here — "+attempt.correction:"Meaning recognized. Check the accents in your reply.",pattern:"Introduction pattern recognized; the name itself is not graded.","pattern-accent":"Introduction recognized. Check the accents here — "+attempt.correction};
 $("feedback").textContent=result==="spelling"?session.attempts.at(-1).correction:feedback[result];
 const coach=responseCoachingFor(session);
 if(coach&&result==="accepted")$("feedback").textContent+=" "+coach.detail;
 const ack=acknowledgmentFor(session);
 if(ack)line("Ermis",ack.text,"attentive",ack.translation);
 }else{$("feedback").textContent="Response recorded.";}
 const reciprocal=session.attempts.at(-1).reply;
 if(reciprocal)line("Ermis",reciprocal,session.mode==="guided"?"attentive":"neutral",session.mode==="guided"?reciprocalTranslations[reciprocal]:null);
 $("assistance").hidden=true;$("reply").hidden=true;$("skip").hidden=true;$("continue").hidden=false;$("continue").focus();
});
$("continue").addEventListener("click",()=>{if(!session||$("continue").hidden||$("practice").hidden)return;session=advance(session);nextPrompt();});
$("skip").addEventListener("click",()=>{if(!session||$("skip").hidden||$("practice").hidden)return;session=advance(session,{skip:true});nextPrompt();});
$("exit").addEventListener("click",()=>{if(confirm("End this conversation and review your turns?"))review(true);});
function review(early){
 stopGreek();
 // End can be pressed after Send but before Continue. Use the same engine
 // rules as Continue without advancing the UI or inventing a skipped turn.
 const reviewed=early?advance(session):session;
 const stats=summary(reviewed),answered=stats.completed-stats.skipped;
 const ended=early||answered===0;
 show("review");$("reviewTitle").textContent=ended?"Conversation ended":"Conversation complete";
 $("review").querySelector("img").src="../characters/hermes/hermes-"+(ended?"neutral":"celebrating")+".webp";
 $("reviewStats").textContent=answered+" of "+totalTurns(reviewed)+" turns answered · "+stats.skipped+" skipped · "+stats.acceptedIndependent+" independently accepted fixed responses · "+stats.pattern+" introductions recognized · "+stats.assisted+" assisted · "+stats.unsupported+" turns with unsupported responses.";
 $("reviewTurns").replaceChildren();
 const turns=[...reviewed.turns];
 if(early&&reviewed.node&&reviewed.attempts.length)turns.push({node:reviewed.node,attempts:reviewed.attempts,skipped:false});
 for(const turn of turns){const n=scenarioFor(reviewed).nodes[turn.node];const row=document.createElement("div");row.className="review-row";const heading=document.createElement("strong");heading.lang="el";heading.textContent=n.prompt;row.append(heading,pronunciationControls(n.prompt,true));
 for(const a of turn.attempts){const p=document.createElement("p");p.textContent=a.answer+" — "+({accepted:"Accepted",accent:"Meaning recognized; accents differ",spelling:"Greeting recognized; spelling differs",pattern:"Introduction pattern recognized","pattern-accent":"Introduction pattern recognized; accents differ",unsupported:"Not evaluated","reciprocal-only":"Question answered (not graded)"}[a.result])+(a.correction?" · "+a.correction:"");row.append(p);}
 const example=document.createElement("p");example.textContent=(turn.skipped?"Moved on. ":"")+"Example response: ";const greek=document.createElement("span");greek.lang="el";greek.textContent=n.example;example.append(greek," — "+n.exampleTranslation+" | Ermis’s question or message: "+n.translation);row.append(example,pronunciationControls(n.example,true));$("reviewTurns").append(row);}
 $("reviewTitle").focus();
}
$("restart").addEventListener("click",()=>{stopGreek();session=null;$("nickname").value="";$("nickname").setCustomValidity("");$("transcript").replaceChildren();$("reviewTurns").replaceChildren();show("setup");$("start").focus();});
