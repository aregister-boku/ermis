// The only saved values are stable phrase IDs and badge ownership.
(()=>{
 const phrases=[["tell", "Έλα, πες μου!", "Come on, tell me!", "EH-la, pes moo", "Come, tell me.", "Friendly encouragement. Give someone space if they hesitate.", "Έχω ένα μυστικό.", "I have a secret.", "Encourage me to share it. Start with “Come on”.", "Πες μου!"],
  ["drop", "Άσ’ το!", "Leave it.", "AHS to", "", "With a sharp tone, this can sound like “Forget it!” Say it gently to drop the subject.", "Να το ψάξω πάλι;", "Should I look for it again?", "Tell me to leave it.", "Άσε το"],
  ["goon", "Για πες!", "Go on, tell me!", "ya PES", "An invitation to speak.", "Sounds interested among friends. Tone can also suggest doubt.", "Έχω νέα!", "I have news!", "Invite me to go on using για.", "Για πες μου"],
  ["look", "Για δες!", "Have a look!", "ya THES (th as in this)", "A prompt to look.", "An informal way to draw attention to something.", "Βρήκα μια φωτογραφία.", "I found a photo.", "Ask me to take a look using για.", "Για δες το"],
  ["wait", "Κάτσε λίγο!", "Wait a moment!", "KAH-tse LEE-gho", "Sit for a little while.", "With a friend who is leaving, it can mean “Hang on.”", "Φεύγω τώρα.", "I’m leaving now.", "Ask me to wait a moment using the verb for “sit”.", "Κάθισε λίγο"],
  ["aside", "Κάνε στην άκρη!", "Move aside!", "KAH-ne steen AH-kree", "Move to the side.", "A sharp command. For a stranger, try Με συγχωρείτε (Excuse me).", "Είμαι μπροστά στην πόρτα.", "I’m in front of the door.", "Warn me to move to the side quickly.", "Κάνε άκρη"],
  ["hurry", "Κάνε γρήγορα!", "Hurry up!", "KAH-ne GHREE-gho-ra", "Do it quickly.", "Direct and sometimes impatient. Use with someone you know.", "Το λεωφορείο φεύγει!", "The bus is leaving!", "Tell me to hurry using the verb for “do”.", "Κάνε γρήγορα σε παρακαλώ"],
  ["letsgo", "Άντε, πάμε!", "Come on, let’s go!", "AHN-de PAH-me", "Come on, let’s go.", "Playful or impatient depending on how you say it.", "Είμαι έτοιμος!", "I’m ready!", "Urge us both to get going, starting with άντε.", "Άντε να πάμε"],
  ["excuses", "Άσε τις δικαιολογίες!", "Stop making excuses!", "AH-se tees thee-keh-o-lo-YEE-es", "Leave the excuses.", "Confrontational. Learn to recognize it before using it.", "Άργησα πάλι. Είχε κίνηση.", "I’m late again. There was traffic.", "Tell me firmly to stop making excuses.", "Άσ’ τις δικαιολογίες"],
  ["relax", "Πάρ’ το χαλαρά!", "Take it easy!", "PAR to ha-la-RAH", "Take it calmly.", "Reassuring between friends. It may minimize a serious worry.", "Έχω άγχος για το μάθημα.", "I’m nervous about class.", "Reassure me with “Take it easy.”", "Πάρε το χαλαρά"]];
 const picker=$('lifePicker'),task=$('lifeTask'),modes=$('lifeModes');
 const labels=['Sharing a secret','Dropping a subject','Hearing news','Showing a photo','Leaving soon','Clearing a doorway','Catching a bus','Heading out','Running late','Before class'];
 const medal=won=>`<img class="life-medal ${won?'':'pending'}" src="characters/hermes/hermes-${won?'celebrating':'neutral'}.webp" width="82" height="82" alt="">`;
 const status=()=>combinePhrases(S.realLife);
 let index=0,mode='study';
 const clean=text=>text.toLowerCase().normalize('NFD').replace(/\u0301/g,'').replace(/[’'‘ʼ᾽]/gu,' ').replace(/[.,!;·;?…]+/gu,' ').trim().replace(/\s+/gu,' ').replace(/ς/g,'σ');
 function summary(){
  const p=status(),n=p.recalled.length;
  const card=medal(p.hermes)+`<div><h3>Hermes · Greek in Real Life</h3><strong>${p.hermes?'Earned':n+' of 10'}</strong><p>Hermes was the messenger of the Greek gods.</p>
  <p>${p.recognized.length} ${p.recognized.length===1?'meaning':'meanings'} matched · ${n} ${n===1?'reply':'replies'} recalled</p><progress aria-label="Replies recalled" value="${n}" max="10"></progress>
  <p>${p.hermes?'You earned the Greek in Real Life badge.':'Type all ten replies from memory to earn this badge.'} Separate from core scores and streaks.</p></div>`;
  $('lifeProgress').innerHTML=card;
  $('lifeAward').innerHTML=card+'<button class="secondary" data-open-life="reply">Practice real-life replies</button>';
  picker.innerHTML=labels.map((name,i)=>`<option value="${i}">${i+1}. ${name}${p.recalled.includes(phrases[i][0])?' ✓':''}</option>`).join('');
  picker.value=String(index);
 }
 function credit(field,id){
  const old=status();
  if(old[field].includes(id))return '';
  const next=combinePhrases(old,{[field]:[id]});
  S.realLife=next;
  const persisted=save();
  summary();
  return (!old.hermes&&next.hermes?`<div class="life-win">${medal(true)}<h3>Μπράβο! You earned Hermes · Greek in Real Life!</h3>Ten replies recalled. Find your badge in My Progress.</div>`+badgeBackupReminder():'')+(persisted?'':'<p>Progress is only in this tab. Check the storage warning and download a backup.</p>');
 }
 function play(text){
  const out=$('lifeAudio');
  try{
   const voice=speechSynthesis.getVoices().find(v=>/^el([-_]|$)/i.test(v.lang));
   if(!voice)throw Error();
   const u=new SpeechSynthesisUtterance(text);u.voice=voice;u.lang='el-GR';u.rate=.85;
   u.onerror=()=>out.textContent='Audio unavailable. Use the pronunciation guide.';
   speechSynthesis.cancel();speechSynthesis.speak(u);
  }catch{out.textContent='No Greek device voice available. Use the pronunciation guide.'}
 }
 function render(focus=true){
  summary();
  for(const b of modes.children){const on=b.dataset.lifeMode===mode;b.className=on?'':'secondary';b.setAttribute('aria-pressed',String(on))}
  const [id,greek,en,sound,literal,tone,prompt,translation,cue,variant]=phrases[index];
  const chat=`<div class="life-chat"><strong>Ermis</strong><br><span lang="el">${prompt}</span><br>${translation}</div>`;
  const phrase=`<div lang="el">${greek}</div><p>Approx. ${sound}</p><button class="secondary" data-play-life>Listen · device voice</button><div role="status" id="lifeAudio"></div>`;
  const model=phrase+`<p><strong>${en}</strong></p>${literal?`<p>Word sense · ${literal}</p>`:''}<p>Tone · ${tone}</p>`;
  let body='';
  if(mode==='study')body=chat+'<p><strong>You</strong></p>'+model+'<button data-to-reply>Try from memory</button>';
  else if(mode==='recognize'){
   const choices=[index,(index+3)%10,(index+6)%10];
   for(let i=2;i>0;i--){const j=Math.floor(Math.random()*(i+1));[choices[i],choices[j]]=[choices[j],choices[i]]}
   body=phrase+'<p>What does this mean here?</p>'+choices.map(i=>`<button class="secondary life-choice" data-choice="${i}">${phrases[i][2]}</button>`).join('');
  }else body=chat+`<p>${cue}</p><form id="lifeForm"><label for="lifeAnswer">Your reply in Greek</label><input id="lifeAnswer" lang="el" autocomplete="off" spellcheck="false" maxlength="100" required><div class="row"><button type="submit">Check reply</button><button class="secondary" type="button" id="lifeReveal">Show answer · no credit</button></div></form>`;
  task.innerHTML=`<h3 tabindex="-1">${index+1} of 10 · ${labels[index]}</h3>${body}<div id="lifeResult" role="status" tabindex="-1"></div><div class="row"><button class="secondary" id="lifeNext">Next phrase →</button></div>`;
  const result=$('lifeResult');
  const tell=html=>{result.innerHTML=html;result.focus()};
  if(focus)task.querySelector('h3').focus();
  task.onclick=e=>{
   const b=e.target.closest('button');if(!b)return;
   if(b.hasAttribute('data-play-life'))play(greek);
   if(b.hasAttribute('data-to-reply')){mode='reply';render()}
   if(b.id==='lifeNext'){index=(index+1)%10;render()}
   if(b.id==='lifeReveal'){$('lifeForm').hidden=true;tell('<p>Try it again from memory later.</p>'+model)}
   if(b.hasAttribute('data-choice')){
    if(Number(b.dataset.choice)!==index){b.disabled=true;tell('Try another meaning.');return}
    task.querySelectorAll('[data-choice]').forEach(x=>x.disabled=true);
    tell('<p>That’s right. '+tone+'</p>'+credit('recognized',id)+'<button data-to-reply>Try from memory</button>');
   }
  };
  if(mode==='reply')$('lifeForm').onsubmit=e=>{
   e.preventDefault();
   if(e.target.hidden)return;
   const answer=clean($('lifeAnswer').value).replace(/^αστο$/u,'ασ το').replace(/^παρτο /u,'παρ το ');
   const match=[greek,variant].find(form=>clean(form)===answer);
   if(!match){tell('Try the expression from this lesson. Other replies may also make sense.');return}
   e.target.hidden=true;
   tell('<strong>Correct!</strong>'+(match!==greek?'<p lang="el">'+match+'</p><p>Lesson phrase</p>':'')+model+credit('recalled',id));
  };
 }
 document.addEventListener('click',e=>{
  const b=e.target.closest('[data-open-life]');if(!b)return;
  mode=b.dataset.openLife;
  const progress=status();
  index=Math.max(0,phrases.findIndex(p=>!progress.recalled.includes(p[0])));
  show('realLife');render(false);$('lifeTitle').focus();
 });
 picker.onchange=()=>{index=Number(picker.value);render()};
 modes.onclick=e=>{if(e.target.dataset.lifeMode){mode=e.target.dataset.lifeMode;render()}};
 window.refreshLife=summary;summary();
})();
