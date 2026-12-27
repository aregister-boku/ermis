import {alternatives} from './responses.mjs?v=1.9.0';
export const scenario = Object.freeze({
  id:"meeting-hermes", title:"Meeting Ermis", version:"1.2.1", companion:"hermes", level:"Beginner",
  objectives:["Informal greetings","Introduce yourself","Respond to how-are-you questions","Say goodbye"],
  curriculumTopics:["Greetings and introductions","Everyday expressions"],
  start:"greeting",
  nodes:{
    greeting:{prompt:"Γεια σου! Είμαι ο Ερμής.",translation:"Hello! I’m Ermis.",hint:"Try Γεια σου or Χαίρετε. You can also introduce yourself now: Γεια σου! Είμαι η Άννα.",example:"Γεια σου!",exampleTranslation:"Hello!",accepted:["γεια σου","γεια","χαίρετε","γεια σας","καλημέρα","καλησπέρα"],next:"name",expression:"welcoming",reciprocal:{questions:["τι κάνεις","τι κάνετε","πώς είσαι","πώς είστε"],allowShort:false,reply:"Εγώ είμαι καλά, ευχαριστώ!"}},
    name:{prompt:"Πώς σε λένε;",translation:"What is your name?",hint:"Use Με λένε, Είμαι ο/η or Το όνομά μου είναι followed by a name or nickname.",example:"Με λένε Άννα.",exampleTranslation:"My name is Anna.",accepted:[],next:"feeling",expression:"attentive",type:"name",reciprocal:{questions:["πώς σε λένε","πώς σας λένε"],reply:"Με λένε Ερμή."}},
    feeling:{prompt:"Χάρηκα! Τι κάνεις;",translation:"Nice to meet you! How are you?",hint:"Try Καλά, ευχαριστώ or Πολύ καλά. You can also say Έτσι κι έτσι.",example:"Καλά, ευχαριστώ.",exampleTranslation:"Fine, thank you.",accepted:["καλά","καλά ευχαριστώ","πολύ καλά","πολύ καλά ευχαριστώ","μια χαρά","μια χαρά ευχαριστώ","είμαι καλά","είμαι καλά ευχαριστώ","είμαι πολύ καλά","είμαι πολύ καλά ευχαριστώ","καλά και εσύ","καλά κι εσύ","καλά ευχαριστώ και εσύ","καλά ευχαριστώ κι εσύ","έτσι κι έτσι","όχι πολύ καλά","δεν είμαι καλά","είμαι κουρασμένη","είμαι κουρασμένος","κουρασμένη","κουρασμένος","είμαι χαρούμενη","είμαι χαρούμενος","χαρούμενη","χαρούμενος"],next:"farewell",expression:"attentive",reciprocal:{questions:["τι κάνεις","τι κάνετε","πώς είσαι","πώς είστε"],reply:"Εγώ είμαι καλά, ευχαριστώ!"}},
    farewell:{prompt:"Τα λέμε! Καλή συνέχεια!",translation:"See you! Have a good rest of your day!",hint:"Try Τα λέμε or Αντίο.",example:"Τα λέμε!",exampleTranslation:"See you!",accepted:["τα λέμε","αντίο","γεια σου","γεια","γεια σας","στο καλό","καλή συνέχεια","ευχαριστώ τα λέμε","τα λέμε καλή συνέχεια"],next:null,expression:"attentive"}
  }
});
// Extended variant of the approved introduction scenario, using finite A1 response lists.
export const extended=Object.freeze({
 id:"getting-to-know-you",title:"Getting to know you",version:"1.1.1",companion:"hermes",level:"Beginner",
 objectives:["Greetings","Origin and residence","Languages","Interests","Everyday drinks","Reciprocal questions"],
 curriculumTopics:["Greetings and introductions","Everyday expressions","Present-tense verbs"],start:"greeting",
 nodes:{
 greeting:scenario.nodes.greeting,name:scenario.nodes.name,
 feeling:{...scenario.nodes.feeling,next:"origin",reciprocal:{questions:["τι κάνεις","τι κάνετε","πώς είσαι","πώς είστε"],reply:"Εγώ είμαι καλά, ευχαριστώ!"}},
 origin:{prompt:"Από πού είσαι;",translation:"Where are you from?",hint:"Try Είμαι από την Αμερική. You can add Εσύ; to ask Ermis back.",example:"Είμαι από την Αμερική.",exampleTranslation:"I am from America.",accepted:["είμαι από την αμερική","από την αμερική","είμαι αμερικανίδα","είμαι αμερικανός","είμαι από τις ηνωμένες πολιτείες","από τις ηνωμένες πολιτείες","είμαι από την ελλάδα","από την ελλάδα","είμαι από τον καναδά","από τον καναδά","είμαι από την αγγλία","από την αγγλία","είμαι από την κύπρο","από την κύπρο","είμαι από την αυστραλία","από την αυστραλία","είμαι από τη γερμανία","από τη γερμανία","είμαι από τη γαλλία","από τη γαλλία","είμαι από την ιταλία","από την ιταλία","είμαι από το μεξικό","από το μεξικό"],next:"residence",expression:"attentive",reciprocal:{questions:["από πού είσαι"],reply:"Είμαι από την Ελλάδα!"}},
 residence:{prompt:"Πού μένεις;",translation:"Where do you live?",hint:"Try Μένω στο Ντένβερ or Μένω στην Αθήνα. You can use an example place.",example:"Μένω στο Ντένβερ.",exampleTranslation:"I live in Denver.",accepted:["μένω στο ντένβερ","στο ντένβερ","μένω στο denver","στο denver","μένω στο κολοράντο","στο κολοράντο","μένω στην αμερική","στην αμερική","μένω στην ελλάδα","στην ελλάδα","μένω στην αθήνα","στην αθήνα","μένω στη θεσσαλονίκη","στη θεσσαλονίκη","μένω στη νέα υόρκη","στη νέα υόρκη","μένω στο λονδίνο","στο λονδίνο"],next:"language",expression:"attentive",reciprocal:{questions:["πού μένεις"],reply:"Μένω στην Αθήνα."}},
 language:{prompt:"Μιλάς ελληνικά;",translation:"Do you speak Greek?",hint:"Try Μιλάω λίγο ελληνικά or Όχι πολύ καλά.",example:"Μιλάω λίγο ελληνικά.",exampleTranslation:"I speak a little Greek.",accepted:["ναι","όχι","λίγο","λίγα ελληνικά","ναι λίγο","ναι λίγα ελληνικά","μιλάω λίγο ελληνικά","μιλώ λίγο ελληνικά","μιλάω λίγα ελληνικά","μιλώ λίγα ελληνικά","μιλάω ελληνικά","μιλώ ελληνικά","ναι μιλάω ελληνικά","όχι πολύ καλά","δεν μιλάω καλά ελληνικά","δεν μιλάω ελληνικά","μαθαίνω ελληνικά"],next:"hobby",expression:"attentive",reciprocal:{questions:["μιλάς ελληνικά"],reply:"Ναι, μιλάω ελληνικά."}},
 hobby:{prompt:"Τι σου αρέσει να κάνεις;",translation:"What do you like to do?",hint:"Try Μου αρέσει να διαβάζω, να τρέχω or να τραγουδάω.",example:"Μου αρέσει να διαβάζω.",exampleTranslation:"I like to read.",accepted:["μου αρέσει να διαβάζω","μου αρέσει να τρέχω","μου αρέσει να τρέχω και να τραγουδάω","μου αρέσει να τραγουδάω","μου αρέσει να τραγουδώ","μου αρέσει να μαγειρεύω","μου αρέσει να περπατάω","μου αρέσει να περπατώ","μου αρέσει να ακούω μουσική","μου αρέσει η μουσική","μου αρέσει το διάβασμα","μου αρέσει να ταξιδεύω","να διαβάζω","να τρέχω","να τραγουδάω","να μαγειρεύω"],next:"drink",expression:"attentive",reciprocal:{questions:["τι σου αρέσει να κάνεις"],reply:"Μου αρέσει να ταξιδεύω."}},
 drink:{prompt:"Τι πίνεις συνήθως;",translation:"What do you usually drink?",hint:"Try Πίνω καφέ, Πίνω νερό or Πίνω τσάι.",example:"Πίνω καφέ.",exampleTranslation:"I drink coffee.",accepted:["πίνω καφέ","πίνω νερό","πίνω τσάι","πίνω γάλα","πίνω χυμό","καφέ","νερό","τσάι","γάλα","χυμό","συνήθως πίνω καφέ","συνήθως πίνω νερό","συνήθως πίνω τσάι","δεν πίνω καφέ"],next:"farewell",expression:"attentive",reciprocal:{questions:["τι πίνεις","τι πίνεις συνήθως"],reply:"Πίνω καφέ."}},
 farewell:scenario.nodes.farewell
 }
});
// Independently authored conversation practice mapped to existing body-topic competencies.
export const body=Object.freeze({
 id:"body-and-movement",title:"Body and movement",version:"1.2.0",companion:"hermes",level:"Beginner",
 objectives:["Body vocabulary","Plural and possessive forms","Present tense: first, second, third person and first-person plural"],
 curriculumTopics:["Body and movement","Food and drink"],start:"sight",
 nodes:{
 sight:{prompt:"Γεια σου! Με τι βλέπεις;",translation:"Hello! What do you see with?",hint:"Use βλέπω (I see) and τα μάτια μου (my eyes).",example:"Βλέπω με τα μάτια μου.",exampleTranslation:"I see with my eyes.",accepted:["βλέπω με τα μάτια μου","με τα μάτια μου","με τα μάτια","βλέπω με τα μάτια"],next:"hearing",expression:"welcoming",reciprocal:{questions:["με τι βλέπεις"],reply:"Βλέπω με τα μάτια μου."}},
 hearing:{prompt:"Με τι ακούς;",translation:"What do you hear with?",hint:"Use ακούω (I hear) and τα αυτιά μου (my ears).",example:"Ακούω με τα αυτιά μου.",exampleTranslation:"I hear with my ears.",accepted:["ακούω με τα αυτιά μου","με τα αυτιά μου","με τα αυτιά","ακούω με τα αυτιά","ακούω με τα αφτιά μου","με τα αφτιά μου","με τα αφτιά","ακούω με τα αφτιά"],next:"breathing",expression:"attentive",reciprocal:{questions:["με τι ακούς"],reply:"Ακούω με τα αυτιά μου."}},
 breathing:{prompt:"Αναπνέεις από τη μύτη ή από το στόμα;",translation:"Do you breathe through your nose or your mouth?",hint:"Use αναπνέω (I breathe), από τη μύτη (through the nose), or από το στόμα (through the mouth).",example:"Αναπνέω από τη μύτη.",exampleTranslation:"I breathe through my nose.",accepted:["αναπνέω από τη μύτη","αναπνέω από τη μύτη μου","από τη μύτη","από τη μύτη μου","αναπνέω από το στόμα","αναπνέω από το στόμα μου","από το στόμα","από το στόμα μου","αναπνέω από τη μύτη και το στόμα","από τη μύτη και το στόμα","και από τα δύο","από τα δύο"],next:"mouth",expression:"attentive",reciprocal:{questions:["αναπνέεις από τη μύτη ή από το στόμα"],reply:"Αναπνέω από τη μύτη."}},
 mouth:{prompt:"Πού είναι τα δόντια και η γλώσσα;",translation:"Where are the teeth and tongue?",hint:"Use στο στόμα (in the mouth) or στο στόμα μου (in my mouth).",example:"Είναι στο στόμα.",exampleTranslation:"They are in the mouth.",accepted:["είναι στο στόμα","στο στόμα","είναι στο στόμα μου","στο στόμα μου"],next:"eating",expression:"attentive"},
 eating:{prompt:"Τι τρως συνήθως;",translation:"What do you usually eat?",hint:"Use τρώω (I eat), with ψωμί (bread), μήλα (apples), or αυγά (eggs).",example:"Τρώω ψωμί.",exampleTranslation:"I eat bread.",accepted:["ψωμί","μήλο","ένα μήλο","μήλα","αυγό","ένα αυγό","αυγά","ντομάτα","ντομάτες","πατάτα","πατάτες","κρέας"].flatMap(food=>[food,"τρώω "+food,"εγώ τρώω "+food,"συνήθως τρώω "+food]).concat(["δεν τρώω κρέας","τρώω ψωμί και αυγά"]),knownErrors:{"τρως ψωμί":"Use τρώω for I eat; τρως is you eat.","τρώει ψωμί":"Use τρώω for I eat; τρώει is he/she eats.","εγώ τρως ψωμί":"Use τρώω with εγώ (I).","τρως μήλα":"Use τρώω for I eat; τρως is you eat."},next:"drinking",expression:"attentive",reciprocal:{questions:["τι τρως","τι τρως συνήθως"],reply:"Τρώω ψωμί."}},
 drinking:{...extended.nodes.drink,hint:"Use πίνω (I drink), with νερό (water), καφέ (coffee), or τσάι (tea).",example:"Πίνω νερό.",exampleTranslation:"I drink water.",accepted:[...extended.nodes.drink.accepted,...["νερό","καφέ","τσάι","γάλα","χυμό"].map(drink=>"εγώ πίνω "+drink)],knownErrors:{"πίνεις νερό":"Use πίνω for I drink; πίνεις is you drink.","πίνει νερό":"Use πίνω for I drink; πίνει is he/she drinks.","εγώ πίνεις νερό":"Use πίνω with εγώ (I).","πίνεις καφέ":"Use πίνω for I drink; πίνεις is you drink."},next:"fingers"},
 fingers:{prompt:"Συνήθως πόσα δάχτυλα έχει ένα χέρι;",translation:"How many fingers does a hand usually have?",hint:"Try πέντε δάχτυλα (five fingers).",example:"Ένα χέρι έχει πέντε δάχτυλα.",exampleTranslation:"A hand has five fingers.",accepted:["πέντε","5","πέντε δάχτυλα","πέντε δάκτυλα","5 δάχτυλα","5 δάκτυλα","ένα χέρι έχει πέντε δάχτυλα","το χέρι έχει πέντε δάχτυλα","έχει πέντε δάχτυλα","ένα χέρι έχει πέντε δάκτυλα","το χέρι έχει πέντε δάκτυλα","έχει πέντε δάκτυλα"],next:"walking",expression:"attentive"},
 walking:{prompt:"Με τι περπατάς;",translation:"What do you walk with?",hint:"Use περπατάω or περπατώ (I walk) and τα πόδια μου (my feet/legs).",example:"Περπατάω με τα πόδια μου.",exampleTranslation:"I walk with my feet.",accepted:["περπατάω με τα πόδια μου","περπατώ με τα πόδια μου","περπατάω με τα πόδια","περπατώ με τα πόδια","με τα πόδια μου","με τα πόδια"],next:"running",expression:"attentive",reciprocal:{questions:["με τι περπατάς"],reply:"Περπατάω με τα πόδια μου."}},
 running:{prompt:"Τρέχεις ή περπατάς συνήθως;",translation:"Do you usually run or walk?",hint:"Try Τρέχω, Περπατάω, or Τρέχω και περπατάω.",example:"Τρέχω και περπατάω.",exampleTranslation:"I run and walk.",accepted:["τρέχω","περπατάω","περπατώ","συνήθως τρέχω","συνήθως περπατάω","συνήθως περπατώ","τρέχω και περπατάω","τρέχω και περπατώ","περπατάω και τρέχω","περπατώ και τρέχω","δεν τρέχω","δεν περπατάω","δεν περπατώ","δεν τρέχω συνήθως","δεν τρέχω ούτε περπατάω"],next:"third",expression:"attentive",reciprocal:{questions:["τρέχεις ή περπατάς συνήθως","τι κάνεις συνήθως"],reply:"Συνήθως τρέχω."}},
 third:{prompt:"Εγώ τρέχω. Τι κάνει ο Ερμής;",translation:"I am running. What is Ermis doing?",hint:"Change τρέχω (I run) to τρέχει (he runs).",example:"Ο Ερμής τρέχει.",exampleTranslation:"Ermis is running.",knownErrors:{"ο ερμής τρέχω":"Use τρέχει for he runs; τρέχω is I run.","ο ερμής τρέχεις":"Use τρέχει for he runs; τρέχεις is you run.","τρέχω":"Use τρέχει for he runs; τρέχω is I run."},accepted:["ο ερμής τρέχει","τρέχει ο ερμής","τρέχει","αυτός τρέχει"],next:"plural",expression:"attentive"},
 plural:{prompt:"Εσύ ακούς μουσική κι εγώ ακούω μουσική. Τι κάνουμε μαζί;",translation:"You are listening to music and I am listening to music. What are we doing together?",hint:"Use ακούμε (we listen), optionally with εμείς (we).",example:"Ακούμε μουσική.",exampleTranslation:"We listen to music.",knownErrors:{"ακούω μουσική":"Use ακούμε for we listen; ακούω is I listen.","ακούς μουσική":"Use ακούμε for we listen; ακούς is you listen.","εμείς ακούω μουσική":"Use ακούμε with εμείς (we).","ακούει μουσική":"Use ακούμε for we listen; ακούει is he/she listens."},accepted:["ακούμε μουσική","εμείς ακούμε μουσική","ακούμε μουσική μαζί","ακούμε μαζί μουσική","ακούμε"],next:"farewell",expression:"attentive"},
 farewell:scenario.nodes.farewell
 }
});
// Whole party sizes. With an explicit noun, use the neuter form for άτομο / άτομα.
function tableResponses(){
 const units=["","ένα","δύο","τρία","τέσσερα","πέντε","έξι","επτά","οκτώ","εννέα","δέκα","έντεκα","δώδεκα","δεκατρία","δεκατέσσερα","δεκαπέντε","δεκαέξι","δεκαεπτά","δεκαοκτώ","δεκαεννέα"];
 const tens=["","","είκοσι","τριάντα","σαράντα","πενήντα","εξήντα","εβδομήντα","ογδόντα","ενενήντα"];
 const variants={2:["δυο"],7:["εφτά"],8:["οχτώ"],9:["εννιά"],17:["δεκαεφτά"],18:["δεκαοχτώ"],19:["δεκαεννιά"]};
 const people={1:["έναν","μία","μια"],3:["τρεις"],4:["τέσσερις"],13:["δεκατρείς"],14:["δεκατέσσερις"]};
 const replies=new Set();
 for(let size=1;size<=99;size++){
  const tail=size<20?size:size%10;
  const word=end=>[tens[Math.floor(size/10)],end].filter(Boolean).join(" ");
  const noun=size===1?" άτομο":" άτομα";
  const forms=[String(size),word(units[tail]),...(variants[tail]||[]).map(word)];
  const phrases=[...forms,...forms.map(f=>f+noun),...(people[tail]||[]).map(word)];
  for(const phrase of phrases){
   for(const prefix of ["","για ","ένα τραπέζι για "])for(const suffix of ["",", παρακαλώ"])
    replies.add(prefix+phrase+suffix);
  }
  if(size>1){
   for(const form of [...forms,...(people[tail]||[]).map(word)])replies.add("είμαστε "+form);
   for(const form of forms)replies.add("είμαστε "+form+noun);
  }
 }
 return [...replies];
}

export const cafe=Object.freeze({
  "id": "cafe",
  "title": "At the café",
  "version": "1.0.0",
  "companion": "hermes",
  "level": "Beginner",
  "objectives": [
    "Order politely",
    "Ask for the bill"
  ],
  "curriculumTopics": [
    "Food and drink"
  ],
  "start": "table",
  "nodes": {
    "table": {
      "prompt": "Καλημέρα! Για πόσα άτομα;",
      "translation": "Good morning! For how many people?",
      "hint": "Try για and a number from 1 to 99 in Greek or digits. You can add παρακαλώ.",
      "example": "Για δύο, παρακαλώ.",
      "exampleTranslation": "For two, please.",
      "accepted": tableResponses(),
      "next": "order",
      "expression": "attentive"
    },
    "order": {
      "prompt": "Τι θα θέλατε να πιείτε;",
      "translation": "What would you like to drink?",
      "hint": "Try Θα ήθελα followed by a drink.",
      "example": "Θα ήθελα ένα τσάι.",
      "exampleTranslation": "I would like a tea.",
      "accepted": [
        "Θα ήθελα ένα τσάι.",
        "ένα τσάι",
        "ένα τσάι παρακαλώ",
        "έναν καφέ",
        "έναν καφέ παρακαλώ",
        "θα ήθελα έναν καφέ",
        "θα ήθελα έναν καφέ παρακαλώ",
        "θα ήθελα ένα τσάι παρακαλώ",
        "θέλω έναν καφέ",
        "θέλω ένα τσάι",
        "νερό",
        "νερό παρακαλώ",
        "θα ήθελα νερό",
        "ένα νερό",
        "θα ήθελα ένα νερό",
        "καφέ",
        "τσάι",
        "καφέ παρακαλώ",
        "τσάι παρακαλώ"
      ],
      "next": "snack",
      "expression": "attentive"
    },
    "snack": {
      "prompt": "Θέλετε κάτι να φάτε;",
      "translation": "Would you like something to eat?",
      "hint": "Ask for a sandwich or politely decline.",
      "example": "Όχι, ευχαριστώ.",
      "exampleTranslation": "No, thank you.",
      "accepted": [
        "Όχι, ευχαριστώ.",
        "όχι",
        "ναι ένα σάντουιτς",
        "ένα σάντουιτς",
        "ένα σάντουιτς παρακαλώ",
        "θα ήθελα ένα σάντουιτς",
        "ναι ένα σάντουιτς παρακαλώ",
        "μια τυρόπιτα",
        "μια τυρόπιτα παρακαλώ",
        "θα ήθελα μια τυρόπιτα"
      ],
      "next": "bill",
      "expression": "attentive"
    },
    "bill": {
      "prompt": "Θέλετε κάτι άλλο;",
      "translation": "Would you like anything else?",
      "hint": "Ask for the bill using τον λογαριασμό.",
      "example": "Τον λογαριασμό, παρακαλώ.",
      "exampleTranslation": "The bill, please.",
      "accepted": [
        "Τον λογαριασμό, παρακαλώ.",
        "τον λογαριασμό",
        "θα ήθελα τον λογαριασμό",
        "θα ήθελα τον λογαριασμό παρακαλώ",
        "όχι τον λογαριασμό παρακαλώ",
        "όχι ευχαριστώ τον λογαριασμό παρακαλώ",
        "όχι ευχαριστώ",
        "όχι"
      ],
      "next": "pay",
      "expression": "attentive"
    },
    "pay": {
      "prompt": "Με κάρτα ή με μετρητά;",
      "translation": "By card or in cash?",
      "hint": "Answer with με and your payment method.",
      "example": "Με κάρτα, παρακαλώ.",
      "exampleTranslation": "By card, please.",
      "accepted": [
        "Με κάρτα, παρακαλώ.",
        "με κάρτα",
        "κάρτα",
        "μετρητά",
        "με μετρητά",
        "με μετρητά παρακαλώ",
        "με κάρτα ευχαριστώ",
        "με μετρητά ευχαριστώ"
      ],
      "next": null,
      "expression": "attentive"
    }
  }
});
export const scenarios=Object.freeze({[cafe.id]:cafe,[scenario.id]:scenario,[extended.id]:extended,[body.id]:body});
export const scenarioFor=s=>scenarios[s.scenarioId]||scenario;
const normalize = s => s.normalize("NFC").toLocaleLowerCase("el").replace(/[;;?!.,·:…]/gu," ").replace(/\s+/gu," ").trim();
const unaccent = s => normalize(s).normalize("NFD").replace(/([αεηιουω])\u0301/gu,"$1").normalize("NFC").replace(/ς/gu,"σ");
// Index complete replies, keeping the written form for stress coaching.
const indexes=new Map();
for(const route of Object.values(scenarios)){
 for(const [key,node] of Object.entries(route.nodes)){
  if(indexes.has(node))continue;
  const exact=new Map(), loose=new Map();
  for(const phrase of [...node.accepted,...(alternatives[key]||[])]){
   exact.set(normalize(phrase),phrase);
   loose.set(unaccent(phrase),phrase);
  }
  indexes.set(node,{exact,loose});
 }
}
const lookup=(n,loose)=>indexes.get(n)[loose?"loose":"exact"];
const named = s => /^(?:(?:εμένα )?με λένε|ονομάζομαι|το όνομά μου είναι|(?:εγώ )?είμαι [οη]) [\p{L}][\p{L}\p{M}'’\-]*(?: [\p{L}][\p{L}\p{M}'’\-]*){0,2}$/u.test(s);
const namedLoose = s => /^(?:(?:εμενα )?με λενε|ονομαζομαι|το ονομα μου ειναι|(?:εγω )?ειμαι [οη]) [\p{L}][\p{L}\p{M}'’\-]*(?: [\p{L}][\p{L}\p{M}'’\-]*){0,2}$/u.test(s);
// Recognize an introduction on either opening turn, optionally following a greeting.
const introduction = (v, loose=false) => {
 const matcher=loose?namedLoose:named;
 const greeting=loose?unaccent:normalize;
 return matcher(v)||[...scenario.nodes.greeting.accepted,"γεια σου Ερμή","καλημέρα Ερμή","καλησπέρα Ερμή"].some(a=>{
  const g=greeting(a)+" ";
  return v.startsWith(g)&&matcher(v.slice(g.length));
 });
};
export function totalTurns(s){return Object.keys(scenarioFor(s).nodes).length-(s.nameProvided?1:0);}
function matchReciprocal(n,v,correction=false){
 const suffixes=[...(n.reciprocal.allowShort===false?[]:["και εσύ","κι εσύ","εσύ","και εσείς","κι εσείς","εσείς"]),...n.reciprocal.questions];
 for(const [norm,kind] of [[normalize,"accepted"],[unaccent,"accent"]]){
  const text=norm(v);for(const suf of suffixes){const ending=" "+norm(suf);
   if(!text.endsWith(ending))continue;
   const response=lookup(n,norm===unaccent).get(text.slice(0,-ending.length));
   if(response)return correction?normalize(response)+". "+suf+";":kind;
  }
 }
 return null;
}
// A question on its own is conversational, not a graded answer.
const shortQuestions=["εσύ","και εσύ","κι εσύ","εσείς","και εσείς","κι εσείς"];
const isShortQuestion=answer=>shortQuestions.some(q=>unaccent(q)===unaccent(answer));
const matchesQuestion=(n,answer,short=true)=>n?.reciprocal&&[
 ...n.reciprocal.questions,
 ...(short&&n.reciprocal.allowShort!==false?shortQuestions:[])
].some(q=>unaccent(q)===unaccent(answer));
function questionReply(s,answer){
 const nodes=scenarioFor(s).nodes;
 const n=nodes[s.node];
 if(matchesQuestion(n,answer))return n.reciprocal.reply;
 // In an introduction, an elliptical "And you?" refers to the name being discussed.
 if(s.node==="greeting"&&isShortQuestion(answer))return "Με λένε Ερμή.";
 // Explicit questions about Ermis's well-being are unambiguous anywhere in the introduction scenarios.
 if(Object.hasOwn(nodes,"name")&&matchesQuestion(nodes.feeling,answer,false))return nodes.feeling.reciprocal.reply;
 // A late "And you?" belongs to the previous topic, not the goodbye.
 if(s.node==="farewell"){
  const prev=s.turns.at(-1);
  if(prev&&matchesQuestion(nodes[prev.node],answer))return nodes[prev.node].reciprocal.reply;
 }
 return null;
}
export const reciprocalTranslations=Object.freeze({
 "Εγώ είμαι καλά, ευχαριστώ!":"I’m well, thank you!",
 "Με λένε Ερμή.":"My name is Ermis.",
 "Είμαι από την Ελλάδα!":"I’m from Greece!",
 "Μένω στην Αθήνα.":"I live in Athens.",
 "Ναι, μιλάω ελληνικά.":"Yes, I speak Greek.",
 "Μου αρέσει να ταξιδεύω.":"I like to travel.",
 "Πίνω καφέ.":"I drink coffee.",
 "Βλέπω με τα μάτια μου.":"I see with my eyes.",
 "Ακούω με τα αυτιά μου.":"I hear with my ears.",
 "Αναπνέω από τη μύτη.":"I breathe through my nose.",
 "Τρώω ψωμί.":"I eat bread.",
 "Περπατάω με τα πόδια μου.":"I walk with my feet.",
 "Συνήθως τρέχω.":"I usually run."
});
// Narrow, explicit spelling recovery: do not fuzzy-match arbitrary Greek responses.
function greetingSpelling(n,answer){
 const v=unaccent(answer);
 const corrected={"γεαι":"γεια","γεαι σου":"γεια σου","γεαι σασ":"γεια σασ"}[v];
 return corrected&&n.accepted?.some(a=>unaccent(a)===corrected)?"Γεια"+(corrected.endsWith(" σου")?" σου":corrected.endsWith(" σασ")?" σας":"")+"!":null;
}
// Same meaning-sensitive stress pairs as Practice, including short reciprocal questions.
const contrastBases=new Set('η που πως ποτε αλλα ωμος ωμο ωμοι ωμου ωμους ωμων ματια ποδια χερια καλος καλο καλοι καλου καλους μονος βιος χωρα γερος νομος τζαμι ορος ποσο θεα γενια'.split(' ').map(unaccent));
function requiredStress(n,answer){
 const expected=lookup(n,true).get(unaccent(answer))||(n.reciprocal&&matchReciprocal(n,normalize(answer),true));
 if(!expected)return null;
 const actual=normalize(answer).split(' ');
 return normalize(expected).split(' ').some((word,i)=>word!==actual[i]&&contrastBases.has(unaccent(word)))?expected:null;
}
export function evaluate(nodeId,answer,scenarioId=scenario.id){
 const result=matchAnswer(nodeId,answer,scenarioId);
 if(result==="accent"&&requiredStress(scenarios[scenarioId].nodes[nodeId],answer))return "unsupported";
 return result;
}
function matchAnswer(nodeId,answer,scenarioId=scenario.id){
 const n=scenarios[scenarioId]?.nodes[nodeId]; if(!n)throw Error("Unknown node");
 if(typeof answer!=="string" || !answer.trim() || answer.length>160)return "empty";
 if(n===cafe.nodes.table&&/\d[.,]\d/u.test(answer))return "unsupported";
 const v=normalize(answer);
 if(n.type==="name"||nodeId==="greeting"){
  // A short name alone is a personal introduction only on the name turn.
  if(n.type==="name"&&/^(?:ο |η )?(?:άννα|μαρία|νίκος|ελένη|γιώργος|σοφία|ανδρέας|άντρεα|andrea|anna|nick|maria|eleni)$/u.test(v))return "pattern";
  if(n.type==="name"&&/^(?:ο |η )?(?:αννα|μαρια|νικοσ|ελενη|γιωργοσ|σοφια|ανδρεασ|αντρεα)$/u.test(unaccent(v)))return "pattern-accent";
  if(introduction(v))return "pattern";
  if(introduction(unaccent(v),true))return "pattern-accent";
  if(n.type==="name")return matchesQuestion(n,answer)?"reciprocal-only":"unsupported";
 }
 if(n.reciprocal){const pair=matchReciprocal(n,v);if(pair)return pair;}
 if(lookup(n,false).has(v))return "accepted";
 if(lookup(n,true).has(unaccent(v)))return "accent";
 if(greetingSpelling(n,answer))return "spelling";
 if(matchesQuestion(n,answer))return "reciprocal-only";
 return "unsupported";
}
// An opt-in nickname stays in the guided session; it is not a graded introduction.
export const validNickname=value=>typeof value==="string"&&Array.from(value.trim()).length<=24&&/^[\p{L}][\p{L}\p{M}'’\-]*$/u.test(value.trim().normalize("NFC"));
export function createSession(mode="guided",scenarioId=scenario.id,nickname=""){
 if(!scenarios[scenarioId])throw Error("Unknown scenario");
 if(!["guided","independent"].includes(mode))throw Error("Unknown mode");
 const displayName=mode==="guided"&&validNickname(nickname)?nickname.trim().normalize("NFC"):"";
 return {mode,scenarioId,nickname:displayName,node:scenarios[scenarioId].start,turns:[],attempts:[],help:false,finished:false,nameProvided:!!displayName&&Object.hasOwn(scenarios[scenarioId].nodes,"name")};
}
export function revealHelp(s){
 if(s.finished||s.mode!=="guided")return s;
 return {...s,help:true};
}
// Correct the known introduction words, keeping unrecognized personal names as typed.
function introductionCorrection(answer){
 const words=new Map("εγώ εμένα λένε ονομάζομαι όνομά είναι είμαι Ερμή καλημέρα καλησπέρα χαίρετε Άννα Μαρία Νίκος Ελένη Γιώργος Σοφία Ανδρέας Άντρεα".split(" ").map(w=>[unaccent(w),w]));
 return answer.normalize("NFC").replace(/[\p{L}\p{M}]+/gu,w=>words.get(unaccent(w))||w);
}
export function submit(s,answer){
 if(s.finished)return s;
 const evaluated=evaluate(s.node,answer,s.scenarioId);
 if(evaluated==="empty")return s;
 const sideReply=["unsupported","reciprocal-only"].includes(evaluated)?questionReply(s,answer):null;
 const result=sideReply?"reciprocal-only":evaluated;
 const n=scenarioFor(s).nodes[s.node];
 const reply=sideReply||(n.reciprocal&&result!=="unsupported"&&matchReciprocal(n,normalize(answer))?n.reciprocal.reply:null);
 const contrast=result==="unsupported"&&matchAnswer(s.node,answer,s.scenarioId)==="accent"&&requiredStress(n,answer);
 const correction=contrast?"The accent distinguishes words here. Try "+contrast:result==="pattern-accent"?introductionCorrection(answer):result==="accent"?(lookup(n,true).get(unaccent(answer))||(n.reciprocal&&matchReciprocal(n,answer,true))):result==="spelling"?"Greeting recognized! Small spelling correction: "+greetingSpelling(n,answer)+" The ι comes before the α.":result==="unsupported"?Object.entries(n.knownErrors||{}).find(([a])=>unaccent(a)===unaccent(answer))?.[1]||null:null;
 const attempt={answer,result,assisted:s.help,reply,correction};
 return {...s,attempts:[...s.attempts,attempt]};
}
// Fixed, contextual tutor lines. These do not change answer classification.
const say=(text,translation)=>({text,translation});
const neutral=say("Καταλαβαίνω.","I understand.");
const happy=say("Χαίρομαι!","I’m glad!");
const exact=say("Ακριβώς!","Exactly!");
const step=say("Σιγά σιγά!","Step by step!");
const goodbye=say("Να είσαι καλά!","Take care!");
export function acknowledgmentFor(s){
 const a=s.attempts.at(-1);
 if(s.mode!=="guided"||!a||!(["accepted","accent"].includes(a.result)||(s.node==="greeting"&&["pattern","pattern-accent","spelling"].includes(a.result))))return null;
 // Reciprocal answers already form a natural response. No duplicate acknowledgment.
 if(a.reply&&s.node!=="feeling")return null;
 const v=unaccent(a.answer);
 switch(s.node){
  case "table":return say("Από εδώ, παρακαλώ.","This way, please.");
  case "order":case "snack":return say("Μάλιστα.","Certainly.");
  case "bill":return say("Ορίστε.","Here you are.");
  case "pay":return say("Ευχαριστώ! Καλή σας μέρα!","Thank you! Have a nice day!");
  case "greeting": return say("Χαίρομαι που είσαι εδώ!","I’m glad you’re here!");
  case "feeling":
   if(v.includes("κουρασμ")||v.includes("οχι")||v.includes("δεν ειμαι καλα"))return neutral;
   if(/ετσι κι ετσι|αρρωστ|στενοχωρημ|μετρια|δεν ειμαι/.test(v))return neutral;
   return happy;
  case "origin": return say("Α, μάλιστα!","Ah, I see!");
  case "residence": return say("Ωραία!","Nice!");
  case "language": return /(?:λιγο|λιγα|οχι|δεν |μαθαινω)/u.test(v)?step:say("Μπράβο!","Well done!");
  case "hobby":
   if(v.includes("διαβαζ")||v.includes("διαβασμα"))return say("Μου αρέσει και το διάβασμα.","I like reading too.");
   if(v.includes("μουσικη")||v.includes("τραγουδ"))return say("Μου αρέσει η μουσική!","I like music!");
   if(v.includes("ταξιδευ"))return say("Μου αρέσει να ταξιδεύω.","I like to travel.");
   return say("Ωραία!","Nice!");
  case "drink": case "drinking":
   if(v.startsWith("δεν "))return neutral;
   if(v.includes("καφε"))return say("Κι εγώ πίνω καφέ.","I drink coffee too.");
   if(v.includes("νερο"))return say("Κι εγώ πίνω νερό.","I drink water too.");
   return say("Ωραία!","Nice!");
  case "eating":
   if(v.startsWith("δεν "))return neutral;
   if(v.includes("ψωμι"))return say("Μου αρέσει το ψωμί!","I like bread!");
   if(v.includes("μηλ"))return say("Μου αρέσουν τα μήλα!","I like apples!");
   return neutral;
  case "sight":case "hearing":case "breathing":case "mouth":case "fingers":case "walking":case "third":case "plural":
   return a.result==="accepted"?exact:neutral;
  case "running": return neutral;
  case "farewell": return goodbye;
  default:return null;
 }
}
const coaching=Object.freeze({
 greeting:{detail:"Γεια σου is informal singular; Γεια σας and Χαίρετε are polite options.",alternative:say("Χαίρετε!","Hello! (polite)")},
 name:{detail:"Με λένε works with any name; Είμαι ο/η uses the appropriate article.",alternative:say("Είμαι η Άννα.","I’m Anna.")},
 feeling:{detail:"A short answer such as Καλά, ευχαριστώ is enough. To ask the other person back, you can add Εσύ; (And you?).",alternative:say("Έτσι κι έτσι.","So-so.")},
 language:{detail:"Μιλάω and μιλώ both mean I speak.",alternative:say("Μιλώ λίγα ελληνικά.","I speak a little Greek.")},
 eating:{detail:"Τρώω means I eat; τρως means you eat; τρώει means he/she eats.",alternative:say("Τρώω μήλα.","I eat apples.")},
 drink:{detail:"Πίνω means I drink; πίνεις means you drink; πίνει means he/she drinks.",alternative:say("Πίνω νερό.","I drink water.")},
 drinking:{detail:"Πίνω means I drink; πίνεις means you drink; πίνει means he/she drinks.",alternative:say("Πίνω καφέ.","I drink coffee.")},
 walking:{detail:"Περπατάω and περπατώ are both first-person forms (I walk).",alternative:say("Περπατώ με τα πόδια μου.","I walk with my feet.")},
 third:{detail:"Τρέχω means I run; τρέχεις means you run; τρέχει means he/she runs.",alternative:say("Τρέχει.","He/she runs.")},
 plural:{detail:"Ακούω means I listen; ακούς means you listen; ακούμε means we listen.",alternative:say("Ακούμε μουσική μαζί.","We listen to music together.")},
 farewell:{detail:"Τα λέμε is a casual goodbye; Αντίο is another valid option.",alternative:say("Αντίο!","Goodbye!")}
});
export function coachingFor(s){
 if(s.mode!=="guided")return null;
 const coach=coaching[s.node]||null;
 if(s.node==="feeling"&&s.attempts.some(a=>a.reply))return {...coach,detail:"You have already asked Ermis how he is. Now tell him how you are."};
 return coach;
}
// Never suggest a reciprocal question the learner already asked on this turn.
export function responseCoachingFor(s){
 if(s.attempts.some(a=>a.reply))return null;
 return coachingFor(s);
}
export function advance(s,{skip=false}={}){
 if(s.finished)return s;
 const latest=s.attempts.at(-1);
 if(!skip&&(!latest||latest.result==="reciprocal-only"||(latest.result==="unsupported"&&s.mode==="guided")))return s;
 const node=scenarioFor(s).nodes[s.node];
 const turn={node:s.node,attempts:s.attempts,skipped:skip,assisted:s.help};
 const introductionRecognized=s.node==="greeting"&&!skip&&latest?.result.startsWith("pattern");
 const skipName=s.node==="greeting"&&(s.nameProvided||introductionRecognized);
 const next=skipName?"feeling":node.next;
 return {...s,node:next,turns:[...s.turns,turn],attempts:[],help:false,finished:next===null,nameProvided:s.nameProvided||!!introductionRecognized};
}
export function summary(s){
 const first=s.turns.map(t=>({turn:t,attempt:t.attempts.find(a=>a.result!=="reciprocal-only")}));
 return {completed:s.turns.length,acceptedIndependent:first.filter(({turn,attempt})=>!turn.skipped&&!turn.assisted&&attempt&&!attempt.assisted&&["accepted","accent"].includes(attempt.result)).length,
  pattern:s.turns.filter(t=>!t.skipped&&t.attempts.some(a=>a.result.startsWith("pattern"))).length,
  assisted:s.turns.filter(t=>t.assisted).length,unsupported:s.turns.filter(t=>t.attempts.some(a=>a.result==="unsupported")).length,skipped:s.turns.filter(t=>t.skipped).length};
}
