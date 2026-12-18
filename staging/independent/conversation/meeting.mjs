export const scenario = Object.freeze({
  id:"meeting-hermes", title:"Meeting Hermes", version:"1.1.0", companion:"hermes", level:"Beginner",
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
// Extended variant of the approved introduction scenario, using finite A1 response lists.
export const extended=Object.freeze({
 id:"getting-to-know-you",title:"Getting to know you",version:"1.0.0",companion:"hermes",level:"Beginner",
 objectives:["Greetings","Origin and residence","Languages","Interests","Everyday drinks","Reciprocal questions"],
 curriculumTopics:["Greetings and introductions","Everyday expressions","Present-tense verbs"],start:"greeting",
 nodes:{
 greeting:scenario.nodes.greeting,name:scenario.nodes.name,
 feeling:{...scenario.nodes.feeling,next:"origin",reciprocal:{questions:["τι κάνεις","πώς είσαι"],reply:"Εγώ είμαι καλά, ευχαριστώ!"}},
 origin:{prompt:"Από πού είσαι;",translation:"Where are you from?",hint:"Try Είμαι από την Αμερική. You can add Εσύ; to ask Hermes back.",example:"Είμαι από την Αμερική.",accepted:["είμαι από την αμερική","από την αμερική","είμαι αμερικανίδα","είμαι αμερικανός","είμαι από τις ηνωμένες πολιτείες","από τις ηνωμένες πολιτείες","είμαι από την ελλάδα","από την ελλάδα","είμαι από τον καναδά","από τον καναδά","είμαι από την αγγλία","από την αγγλία","είμαι από την κύπρο","από την κύπρο","είμαι από την αυστραλία","από την αυστραλία","είμαι από τη γερμανία","από τη γερμανία","είμαι από τη γαλλία","από τη γαλλία","είμαι από την ιταλία","από την ιταλία","είμαι από το μεξικό","από το μεξικό"],next:"residence",expression:"attentive",reciprocal:{questions:["από πού είσαι"],reply:"Είμαι από την Ελλάδα!"}},
 residence:{prompt:"Πού μένεις;",translation:"Where do you live?",hint:"Try Μένω στο Ντένβερ or Μένω στην Αθήνα. You can use an example place.",example:"Μένω στο Ντένβερ.",accepted:["μένω στο ντένβερ","στο ντένβερ","μένω στο denver","στο denver","μένω στο κολοράντο","στο κολοράντο","μένω στην αμερική","στην αμερική","μένω στην ελλάδα","στην ελλάδα","μένω στην αθήνα","στην αθήνα","μένω στη θεσσαλονίκη","στη θεσσαλονίκη","μένω στη νέα υόρκη","στη νέα υόρκη","μένω στο λονδίνο","στο λονδίνο"],next:"language",expression:"attentive",reciprocal:{questions:["πού μένεις"],reply:"Μένω στην Αθήνα."}},
 language:{prompt:"Μιλάς ελληνικά;",translation:"Do you speak Greek?",hint:"Try Μιλάω λίγο ελληνικά or Όχι πολύ καλά.",example:"Μιλάω λίγο ελληνικά.",accepted:["ναι","όχι","λίγο","λίγα ελληνικά","ναι λίγο","ναι λίγα ελληνικά","μιλάω λίγο ελληνικά","μιλώ λίγο ελληνικά","μιλάω λίγα ελληνικά","μιλώ λίγα ελληνικά","μιλάω ελληνικά","μιλώ ελληνικά","ναι μιλάω ελληνικά","όχι πολύ καλά","δεν μιλάω καλά ελληνικά","δεν μιλάω ελληνικά","μαθαίνω ελληνικά"],next:"hobby",expression:"attentive",reciprocal:{questions:["μιλάς ελληνικά"],reply:"Ναι, μιλάω ελληνικά."}},
 hobby:{prompt:"Τι σου αρέσει να κάνεις;",translation:"What do you like to do?",hint:"Try Μου αρέσει να διαβάζω, να τρέχω or να τραγουδάω.",example:"Μου αρέσει να διαβάζω.",accepted:["μου αρέσει να διαβάζω","μου αρέσει να τρέχω","μου αρέσει να τρέχω και να τραγουδάω","μου αρέσει να τραγουδάω","μου αρέσει να τραγουδώ","μου αρέσει να μαγειρεύω","μου αρέσει να περπατάω","μου αρέσει να περπατώ","μου αρέσει να ακούω μουσική","μου αρέσει η μουσική","μου αρέσει το διάβασμα","μου αρέσει να ταξιδεύω","να διαβάζω","να τρέχω","να τραγουδάω","να μαγειρεύω"],next:"drink",expression:"attentive",reciprocal:{questions:["τι σου αρέσει να κάνεις"],reply:"Μου αρέσει να ταξιδεύω."}},
 drink:{prompt:"Τι πίνεις συνήθως;",translation:"What do you usually drink?",hint:"Try Πίνω καφέ, Πίνω νερό or Πίνω τσάι.",example:"Πίνω καφέ.",accepted:["πίνω καφέ","πίνω νερό","πίνω τσάι","πίνω γάλα","πίνω χυμό","καφέ","νερό","τσάι","γάλα","χυμό","συνήθως πίνω καφέ","συνήθως πίνω νερό","συνήθως πίνω τσάι","δεν πίνω καφέ"],next:"farewell",expression:"attentive",reciprocal:{questions:["τι πίνεις","τι πίνεις συνήθως"],reply:"Πίνω καφέ."}},
 farewell:scenario.nodes.farewell
 }
});
export const scenarios=Object.freeze({[scenario.id]:scenario,[extended.id]:extended});
export const scenarioFor=s=>scenarios[s.scenarioId]||scenario;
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
export function totalTurns(s){return Object.keys(scenarioFor(s).nodes).length-(s.nameProvided?1:0);}
function matchReciprocal(n,v){
 const suffixes=["και εσύ","κι εσύ","εσύ",...n.reciprocal.questions];
 for(const [norm,kind] of [[normalize,"accepted"],[unaccent,"accent"]]){
  const text=norm(v);for(const suf of suffixes){const ending=" "+norm(suf);
   if(text.endsWith(ending)&&n.accepted.some(a=>norm(a)===text.slice(0,-ending.length)))return kind;
  }
 }
 return null;
}
export function evaluate(nodeId,answer,scenarioId=scenario.id){
 const n=scenarios[scenarioId]?.nodes[nodeId]; if(!n)throw Error("Unknown node");
 if(typeof answer!=="string" || !answer.trim() || answer.length>160)return "empty";
 const v=normalize(answer);
 if(n.type==="name"||nodeId==="greeting"){
  if(introduction(v))return "pattern";
  if(introduction(unaccent(v),true))return "pattern-accent";
  if(n.type==="name")return "unsupported";
 }
 if(n.reciprocal){const pair=matchReciprocal(n,v);if(pair)return pair;}
 if(n.accepted.some(a=>normalize(a)===v))return "accepted";
 if(n.accepted.some(a=>unaccent(a)===unaccent(v)))return "accent";
 return "unsupported";
}
export function createSession(mode="guided",scenarioId=scenario.id){
 if(!scenarios[scenarioId])throw Error("Unknown scenario");
 if(!["guided","independent"].includes(mode))throw Error("Unknown mode");
 return {mode,scenarioId,node:scenarios[scenarioId].start,turns:[],attempts:[],help:false,finished:false,nameProvided:false};
}
export function revealHelp(s){
 if(s.finished||s.mode!=="guided")return s;
 return {...s,help:true};
}
export function submit(s,answer){
 if(s.finished)return s;
 const result=evaluate(s.node,answer,s.scenarioId);
 if(result==="empty")return s;
 const n=scenarioFor(s).nodes[s.node];
 const reply=n.reciprocal&&result!=="unsupported"&&matchReciprocal(n,normalize(answer))?n.reciprocal.reply:null;
 const attempt={answer,result,assisted:s.help,reply};
 return {...s,attempts:[...s.attempts,attempt]};
}
export function advance(s,{skip=false}={}){
 if(s.finished)return s;
 const latest=s.attempts.at(-1);
 if(!skip&&(!latest||(latest.result==="unsupported"&&s.mode==="guided")))return s;
 const node=scenarioFor(s).nodes[s.node];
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
