export const scenario = Object.freeze({
  id:"meeting-hermes", version:"1.1.0", companion:"hermes", level:"Beginner",
  objectives:["Informal greetings","Introduce yourself","Respond to how-are-you questions","Say goodbye"],
  curriculumTopics:["Greetings and introductions","Everyday expressions"],
  start:"greeting",
  nodes:{
    greeting:{prompt:"Γεια σου! Είμαι ο Ερμής.",translation:"Hello! I’m Hermes.",hint:"Try Γεια σου or Χαίρετε. You can also introduce yourself now: Γεια σου! Είμαι η Άννα.",example:"Γεια σου!",accepted:["γεια σου","γεια","χαίρετε","γεια σας","καλημέρα","καλησπέρα"],next:"name",expression:"welcoming"},
    name:{prompt:"Πώς σε λένε;",translation:"What is your name?",hint:"Use Με λένε, Είμαι ο/η or Το όνομά μου είναι followed by a name or nickname.",example:"Με λένε Άννα.",accepted:[],next:"feeling",expression:"attentive",type:"name"},
    feeling:{prompt:"Χάρηκα! Τι κάνεις;",translation:"Nice to meet you! How are you?",hint:"Try Καλά, ευχαριστώ or Πολύ καλά. You can also say Έτσι κι έτσι.",example:"Καλά, ευχαριστώ.",accepted:["καλά","καλά ευχαριστώ","πολύ καλά","πολύ καλά ευχαριστώ","μια χαρά","μια χαρά ευχαριστώ","είμαι καλά","είμαι πολύ καλά","καλά και εσύ","καλά κι εσύ","καλά ευχαριστώ και εσύ","καλά ευχαριστώ κι εσύ","έτσι κι έτσι","όχι πολύ καλά"],next:"farewell",expression:"attentive"},
    farewell:{prompt:"Τα λέμε! Καλή συνέχεια!",translation:"See you! Have a good rest of your day!",hint:"Try Τα λέμε or Αντίο.",example:"Τα λέμε!",accepted:["τα λέμε","αντίο","γεια σου","γεια","γεια σας","στο καλό","καλή συνέχεια","ευχαριστώ τα λέμε","τα λέμε καλή συνέχεια"],next:null,expression:"attentive"}
  }
});
const normalize = s => s.normalize("NFC").toLocaleLowerCase("el").replace(/[;;?!.,·:…]/gu," ").replace(/\s+/gu," ").trim();
const unaccent = s => normalize(s).normalize("NFD").replace(/\p{M}/gu,"").replace(/ς/gu,"σ");
const named = s => /^(?:με λένε|ονομάζομαι|το όνομά μου είναι|είμαι [οη]) [\p{L}][\p{L}\p{M}'’\-]*(?: [\p{L}][\p{L}\p{M}'’\-]*){0,2}$/u.test(s);
const namedLoose = s => /^(?:με λενε|ονομαζομαι|το ονομα μου ειναι|ειμαι [οη]) [\p{L}][\p{L}\p{M}'’\-]*(?: [\p{L}][\p{L}\p{M}'’\-]*){0,2}$/u.test(s);
// Recognize an introduction on either opening turn, optionally following a greeting.
const introduction = (v, loose=false) => {
 const matcher=loose?namedLoose:named;
 const greeting=loose?unaccent:normalize;
 return matcher(v)||scenario.nodes.greeting.accepted.some(a=>{
  const g=greeting(a)+" ";
  return v.startsWith(g)&&matcher(v.slice(g.length));
 });
};
export function totalTurns(s){return Object.keys(scenario.nodes).length-(s.nameProvided?1:0);}
export function evaluate(nodeId,answer){
 const n=scenario.nodes[nodeId]; if(!n)throw Error("Unknown node");
 if(typeof answer!=="string" || !answer.trim() || answer.length>160)return "empty";
 const v=normalize(answer);
 if(n.type==="name"||nodeId==="greeting"){
  if(introduction(v))return "pattern";
  if(introduction(unaccent(v),true))return "pattern-accent";
  if(n.type==="name")return "unsupported";
 }
 if(n.accepted.some(a=>normalize(a)===v))return "accepted";
 if(n.accepted.some(a=>unaccent(a)===unaccent(v)))return "accent";
 return "unsupported";
}
export function createSession(mode="guided"){
 if(!["guided","independent"].includes(mode))throw Error("Unknown mode");
 return {mode,node:scenario.start,turns:[],attempts:[],help:false,finished:false,nameProvided:false};
}
export function revealHelp(s){
 if(s.finished||s.mode!=="guided")return s;
 return {...s,help:true};
}
export function submit(s,answer){
 if(s.finished)return s;
 const result=evaluate(s.node,answer);
 if(result==="empty")return s;
 const attempt={answer,result,assisted:s.help};
 return {...s,attempts:[...s.attempts,attempt]};
}
export function advance(s,{skip=false}={}){
 if(s.finished)return s;
 const latest=s.attempts.at(-1);
 if(!skip&&(!latest||(latest.result==="unsupported"&&s.mode==="guided")))return s;
 const node=scenario.nodes[s.node];
 const turn={node:s.node,attempts:s.attempts,skipped:skip,assisted:s.help};
 const nameProvided=s.node==="greeting"&&!skip&&latest?.result.startsWith("pattern");
 const next=nameProvided?"feeling":node.next;
 return {...s,node:next,turns:[...s.turns,turn],attempts:[],help:false,finished:next===null,nameProvided:s.nameProvided||nameProvided};
}
export function summary(s){
 const first=s.turns.map(t=>({turn:t,attempt:t.attempts[0]}));
 return {completed:s.turns.length,acceptedIndependent:first.filter(({turn,attempt})=>!turn.skipped&&!turn.assisted&&attempt&&!attempt.assisted&&attempt.result==="accepted").length,
  pattern:s.turns.filter(t=>!t.skipped&&t.attempts.some(a=>a.result.startsWith("pattern"))).length,
  assisted:s.turns.filter(t=>t.assisted).length,unsupported:s.turns.filter(t=>t.attempts.some(a=>a.result==="unsupported")).length,skipped:s.turns.filter(t=>t.skipped).length};
}
