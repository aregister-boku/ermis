// Original approximate pronunciation cues. Capital letters mark stress.
export const cues=Object.freeze({
 "Γεια σου! Είμαι ο Ερμής.":"YA soo! EE-meh o er-MEES.",
 "Πώς σε λένε;":"POS seh LEH-neh?",
 "Χάρηκα! Τι κάνεις;":"KHA-ree-ka! tee KA-nees?",
 "Τα λέμε! Καλή συνέχεια!":"ta LEH-meh! ka-LEE see-NEH-khya!",
 "Γεια σου!":"YA soo!",
 "Με λένε Άννα.":"meh LEH-neh AH-na.",
 "Καλά, ευχαριστώ.":"ka-LA, ef-kha-ree-STO.",
 "Τα λέμε!":"ta LEH-meh!",
 "Μπορείς να το πεις αλλιώς;":"bo-REES na to pees a-LYOS?",
 "Ωραία!":"o-REH-a!",
 "Πολύ καλά!":"po-LEE ka-LA!"
});
export const voiceFor=voices=>voices.filter(v=>/^el(?:[-_]|$)/i.test(v.lang)).sort((a,b)=>Number(!!b.localService)-Number(!!a.localService))[0];
// Only authored phrases, never learner responses, can reach the browser speech API.
export function speakGreek(text,{speech=globalThis.speechSynthesis,Utterance=globalThis.SpeechSynthesisUtterance,onStatus=()=>{}}={}){
 if(!Object.hasOwn(cues,text))return false;
 if(!speech||typeof Utterance!=="function"){onStatus("Speech unavailable in this browser.");return false;}
 try{
  const voice=voiceFor(speech.getVoices());
  if(!voice){onStatus("No Greek voice available. Written pronunciation is available in guided mode or review.");return false;}
  const utterance=new Utterance(text);utterance.lang="el-GR";utterance.voice=voice;utterance.rate=0.85;
  speech.cancel();
  utterance.onstart=()=>onStatus("Playing Greek audio.");
  utterance.onend=()=>onStatus("");
  utterance.onerror=e=>onStatus(e.error==="canceled"||e.error==="interrupted"?"":"Greek audio could not play. Use the written pronunciation.");
  speech.speak(utterance);return true;
 }catch{onStatus("Greek audio could not play. Use the written pronunciation.");return false;}
}
export function stopGreek(){try{globalThis.speechSynthesis?.cancel();}catch{}}
