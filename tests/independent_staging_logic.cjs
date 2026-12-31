// Candidate-only checks. No network or learner data. Run: node tests/independent-curriculum.cjs
const fs=require('node:fs');const assertNode=require('node:assert/strict');
const html=fs.readFileSync(require('node:path').join(__dirname,process.env.ERMIS_PRODUCTION_CANDIDATE?'../index.html':'../staging/independent/index.html'),'utf8');
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];new Function(script);
const assert=(x,m)=>assertNode.ok(x,m);
const line=start=>script.split('\n').find(x=>x.trimStart().startsWith(start)),block=(from,to)=>script.slice(script.indexOf(from),script.indexOf(to,script.indexOf(from)));
const setup=block('const seed=',' let S,storageOK')+'\n'+block(' function safeRecordId',' try{const raw=localStorage.getItem(KEY)')+'\n'+line('function canonicalStorage(')+'\n'+line('const $=id')+'\n'+block('function normalize(s)','function displayPracticeHint')+'\n'+block('// ERM-100:','let submissionBusy=')+'\n'+line('function isConjugation(q)')+'\n'+block('function metricDate','const sectionBadgeFigures')+'\n'+(line('function badgeCoveredIds(')||'')+'\n'+block('function recentSets()','function start(fresh=')+'\n'+line('function validLesson(x)')+'\n';
let requestedLimit='20';
const h=new Function('document',setup+"let S=defaultState(),session=null,lessonFocus=[],previousQuestionSet=new Set();const lessonFields=['id','date','title','topics','changes','review','privateNote'];return {seed,hintCopy,S,validState,mergeCurriculum,mergedBackup,preparedImport,mergeArchivedPractice,migrationReason,activeSnapshotStatus,balancedItems,rememberSet,promptKey,rotationContext,eligibleForMode,classify,accentAssessment:typeof accentAssessment==='function'?accentAssessment:null,greekTonosOnly:typeof greekTonosOnly==='function'?greekTonosOnly:null,canonicalStorage,topicMode,topicMatch,conceptKey,variedReinforcement,rememberReinforcement,recentSets,mergeRecentSets,mergeExposure,defaultState,today,addDays,setSession:(x)=>{session=x},setPrevious:(x)=>{previousQuestionSet=new Set(x)}};")({getElementById:()=>({value:requestedLimit}),addEventListener:()=>{}});
const bank=h.seed;let answers=0;for(const q of bank)for(const a of q.answers){assert(h.classify(q,a)[0]==='correct',q.id+' '+a);answers++}
assert(bank.length===517&&new Set(bank.map(q=>q.id)).size===517,'bank');assert(h.classify(bank.find(q=>q.id==='letter-18-lower'),'ς')[0]==='incorrect','sigma distinction');
const g=bank.find(q=>q.skill==='Neuter genitive');assert(h.classify(g,g.answers[0].split(' ').slice(1).join(' '))[0]==='partial','neuter article');
const modes=[...new Set(bank.map(q=>'topic-'+q.topic))];let sets=0;for(const mode of modes){h.S.recentQuestionSets=[];for(let i=0;i<4;i++){const pool=bank.filter(q=>h.eligibleForMode(q,mode)),tier=h.rotationContext().tier,picked=h.balancedItems(pool,mode);assert(picked.length===Math.min(pool.length,20),'set size');assert(picked.every(q=>h.topicMatch(q,mode)),'scope');assert(new Set(picked.map(h.promptKey)).size===picked.length,'duplicate');assert(picked.filter(q=>tier(q)===0).length===Math.min(pool.filter(q=>tier(q)===0).length,picked.length),'rotation');h.rememberSet(picked,mode);sets++}}
const snapshot=(item,mode,id='migration-session')=>({schema:1,session:{id,mode,queue:[],events:[],n:0,max:1,target:1,reinforcements:0,start:1},current:{item,phase:'independent'},checked:false,help:'',draft:'synthetic draft',questionSeconds:4});
const state=(a)=>({version:1,bank:[],events:[],sessions:[],lessons:[],activePractice:a});
let old=state(snapshot('retired-item','adaptive'));let migrated=h.preparedImport(old);assert(!migrated.activePractice&&migrated.archivedPractice[0].snapshot.draft==='synthetic draft'&&old.activePractice,'retired draft');
let legacy=h.preparedImport(state(snapshot(bank[0].id,'textbook7')));assert(!legacy.activePractice&&legacy.archivedPractice.length===1,'retired mode');
let compatible=h.preparedImport(state(snapshot(bank[0].id,'adaptive')));assert(compatible.activePractice&&h.activeSnapshotStatus(compatible.activePractice,compatible)==='ready','compatible');
let merged=h.mergedBackup(compatible,old);assert(merged.selected==='local'&&merged.result.archivedPractice.length===1,'merge archive');let repeat=h.mergedBackup(merged.result,old);assert(repeat.result.archivedPractice.length===1,'idempotent archive');assert(repeat.result.activePractice.draft==='synthetic draft','draft retained');
console.log({questions:bank.length,acceptedAnswersChecked:answers,rotationSets:sets,migrationChecks:6});

// Grammar feedback must translate the requested form, not the singular lemma.
const meanings=new Function(script.slice(script.indexOf('const seed='),script.indexOf('const skills=['))+'\\nreturn answerTranslations;'.replace('\\n','\n'))();
const pluralMeanings={"garden":"gardens","kitchen":"kitchens","room":"rooms","bed":"beds","chair":"chairs","table":"tables","door":"doors","window":"windows","key":"keys","house":"houses","male friend":"male friends","female friend":"female friends","child":"children","woman":"women","man":"men","sister":"sisters","brother":"brothers","family":"families","apple":"apples","drinking glass":"drinking glasses","plate":"plates","tomato":"tomatoes","potato":"potatoes","lemon":"lemons","egg":"eggs","coffee":"coffees (servings of coffee)","bread":"loaves or kinds of bread","meat":"kinds or cuts of meat","road":"roads","stop":"stops","ticket":"tickets","bus":"buses","city":"cities","island":"islands","mountain":"mountains","forest":"forests","head":"heads","eye":"eyes","ear":"ears","nose":"noses","mouth":"mouths","tooth":"teeth","tongue":"tongues","hand or arm":"hands or arms","foot or leg":"feet or legs","finger":"fingers","knee":"knees","shoulder":"shoulders","neck":"necks","heart":"hearts","book":"books","pencil":"pencils","notebook":"notebooks","question":"questions","answer":"answers","lesson":"lessons","word":"words","male pupil":"male pupils"};
for(const q of bank.filter(q=>q.skill.endsWith('plurals')||q.skill.endsWith('genitive'))){const original=q.prompt.split(': ').at(-1);const lemma=bank.find(x=>x.skill==='Vocabulary'&&x.prompt==='Translate into English: '+original);assert(lemma,'missing lemma '+q.id);const en=meanings[lemma.id].english;assert(q.skill.endsWith('plurals')?meanings[q.id].english==='the '+pluralMeanings[en]:meanings[q.id].english==='of the '+en,'inflected meaning '+q.id);}
assert(meanings['ind-noun-37-pl'].english==='the eyes','plural of eye');
console.log('PASS: 58 plural and 58 genitive meanings match requested forms.');

assert(bank.filter(q=>q.topic==='daily').length===92,'daily topic count');
assert(bank.filter(q=>q.id.startsWith('ind-social-')).length===8,'new greeting items');
for(const q of bank.filter(q=>q.id.startsWith('ind-social-')))for(const a of q.answers)assert(h.classify(q,a)[0]==='correct','social expression '+q.id);
assert(h.classify(bank.find(q=>q.id==='ind-social-ask-informal'),'τι κάνετε')[0]!=='correct','register distinction');
console.log('PASS social greetings and register');

assert(bank.filter(q=>q.id.startsWith('ind-everyday-')).length===10,'everyday expressions');
for(const q of bank.filter(q=>q.id.startsWith('ind-everyday-')))for(const a of q.answers)assert(h.classify(q,a)[0]==='correct','everyday expression '+q.id);

// Person-specific translation and complete written cues for applicable Greek answers.
assert(meanings['verb-eimai-0'].english==='I am','conjugated meaning');
assert(meanings['verb-eimai-2'].english==='he / she / it is','third person meaning');
const cueMap=JSON.parse(script.match(/const pronunciationCues=Object\.freeze\((\{[^\n]+\})\);/)[1]);
let cueAnswers=0;for(const q of bank)for(const a of q.answers){if(q.caseSensitive||!/\p{Script=Greek}/u.test(a))continue;cueAnswers++;assert((a.normalize('NFC').toLowerCase().match(/[\p{L}\p{M}]+/gu)||[]).every(w=>Object.hasOwn(cueMap,w)),'cue '+q.id+' '+a);}
console.log('Complete written cue token coverage: '+cueAnswers);

// Targeted independently authored variant regression: do not relax register or inflection.
const variantCases={
 'ind-noun-10-en':['friend','the friend'], 'ind-noun-11-en':['friend'],
 'ind-noun-19-en':['glass'], 'ind-noun-45-en':['toe'], 'ind-noun-45-gr':['το δάκτυλο'],
 'ind-noun-28-en':['street'], 'ind-noun-42-en':['language'], 'ind-noun-48-en':['throat'],
 'ind-noun-57-en':['student','pupil'], 'ind-noun-55-en':['class'],
 'ind-adj-new-0':['νέος','καινούργιος'], 'ind-adj-new-1':['νέα','καινούργια'],
 'ind-adj-new-2':['νέο','καινούργιο'], 'ind-adj-new-3':['νέοι','καινούργιοι'],
 'ind-adj-new-4':['νέες','καινούργιες'], 'ind-adj-new-5':['νέα','καινούργια'],
 'ind-phrase-8':['διαβάζω ένα νέο βιβλίο','εγώ διαβάζω ένα καινούργιο βιβλίο']
};
for(const [id,variants] of Object.entries(variantCases)){const q=bank.find(q=>q.id===id);for(const v of variants)assert(h.classify(q,v)[0]==='correct',id+' '+v);}
assert(h.classify(bank.find(q=>q.id==='ind-adj-new-0'),'νέο')[0]==='incorrect','adjective gender distinction');
assert(h.classify(bank.find(q=>q.id==='ind-noun-45-gr'),'δάκτυλο')[0]!=='correct','required article on variant');
console.log('PASS: targeted variant regression for '+Object.keys(variantCases).length+' items.');

// Reverse number recognition must provide the source expression for pronunciation feedback.
const reverseNumbers=bank.filter(q=>/^What number is /.test(q.prompt));
assert(reverseNumbers.length===21,'reverse number count');
for(const q of reverseNumbers){assert(q.sourceGreek===q.prompt.match(/^What number is (.+?)\? /)[1],'source expression '+q.id);assert(q.sourceGreek.normalize('NFC').toLowerCase().split(/\s+/).every(w=>Object.hasOwn(cueMap,w)),'source cue '+q.id);}
console.log('PASS: 21 reverse number source pronunciation checks.');

// Display glosses must describe the newly accepted meanings while canonical inflection glosses stay stable.
const displayGlosses=JSON.parse(script.match(/const englishMeaningAlternatives=(\{[^\n]+\});/)[1]);
for(const [id,meaning] of Object.entries(displayGlosses)){assert(bank.some(q=>q.id===id),'display gloss item '+id);assert(meaning.length>0,'display gloss '+id);}
assert(displayGlosses['ind-noun-45-en']==='finger or toe','toe meaning');
assert(displayGlosses['ind-noun-42-en']==='tongue or language','language meaning');
assert(meanings['ind-noun-45-en'].english==='finger','canonical inflection gloss retained');
console.log('PASS: expanded meaning display and canonical gloss consistency');

// ERM-040: deterministic synthetic fixtures; do not change application behavior.
{
  const initial=structuredClone(h.S),rng=Math.random;
  const reset=()=>{for(const k of Object.keys(h.S))delete h.S[k];Object.assign(h.S,h.defaultState());h.setSession(null);h.setPrevious([]);};
  const event=(q,i,grade='correct',due=h.today(),session='qa-old')=>({id:'qa-rotation-'+i,item:q.id,skill:q.skill,prompt:q.prompt,date:h.today(),time:h.today()+'T00:00:00Z',due,grade,originalGrade:grade,help:'',phase:'independent',session});
  let checks=0;
  function check(v,msg){assert(v,'ERM-040 '+msg);checks++;}
  try{
    for(const randomSeed of [1,17,104729]){
      let n=randomSeed;Math.random=()=>((n=(Math.imul(n,1664525)+1013904223)>>>0)/4294967296);
      reset();
      const seen=new Set(),mode='adaptive',pool=bank.filter(q=>h.eligibleForMode(q,mode));
      for(let run=0;run<8;run++){
        const picks=h.balancedItems(pool,mode,new Set(h.recentSets().at(-1)?.ids||[]));
        check(picks.length===20,'adaptive length');
        check(new Set(picks.map(h.promptKey)).size===20,'unique normalized prompts');
        check(picks.every(q=>!seen.has(h.promptKey(q))),'fresh prompt across 8 synthetic completed sets');
        check(new Set(picks.map(q=>q.skill)).size>=3,'competency breadth');
        h.rememberSet(picks,mode);
        picks.forEach((q,i)=>{seen.add(h.promptKey(q));h.S.events.push(event(q,run*20+i,'correct',h.addDays(h.today(),1),'qa-session-'+run));});
        h.S.sessions.push({id:'qa-session-'+run,date:h.today(),minutes:1,mode,n:20,target:20,completed:true});
        check(h.recentSets().length===Math.min(run+1,6),'six-set retention');
      }
      const backup=JSON.parse(JSON.stringify(h.S)),restored=h.mergedBackup(h.defaultState(),backup).result;
      check(h.canonicalStorage(restored.recentQuestionSets)===h.canonicalStorage(backup.recentQuestionSets),'backup rotation retention');
      check(h.canonicalStorage(restored.questionExposure)===h.canonicalStorage(backup.questionExposure),'backup exposure retention');
      const repeat=h.mergedBackup(restored,backup).result;
      check(h.canonicalStorage(repeat.recentQuestionSets)===h.canonicalStorage(restored.recentQuestionSets),'repeat import rotation idempotent');
      check(h.canonicalStorage(repeat.questionExposure)===h.canonicalStorage(restored.questionExposure),'repeat import exposure idempotent');
    }
    reset();
    // Older due material may be chosen in the fourth slot even while unseen material exists.
    const dueItem=bank.find(q=>!q.preview), duePool=bank.filter(q=>!q.preview);
    h.S.events.push(event(dueItem,9000,'correct',h.today()));
    h.S.questionExposure={[dueItem.id]:1};
    // Make the due item older than the recent-event rotation window.
    for(let i=0;i<40;i++)h.S.events.push({...event(dueItem,9100+i,'correct',h.addDays(h.today(),1)),item:'qa-retired-'+i,prompt:'QA retired '+i});
    const why=new Map();
    const duePicks=h.balancedItems(duePool,'adaptive',new Set(),why);
    if(!process.env.ERMIS_PRODUCTION_CANDIDATE){
      check(why.get(dueItem.id)==='due','C2 due reservation');
      check(duePicks.slice(0,3).every(q=>why.get(q.id)==='new'),'C2 unseen pool');
    }
    check(duePicks[3]?.id===dueItem.id,'older due item receives reserved fourth slot');
    check(duePicks.slice(0,3).every(q=>q.id!==dueItem.id),'unseen items precede due reservation');
    reset();
    const [a,b,c,d]=bank.filter(q=>!q.preview).slice(0,4);
    h.S.events.push(event(a,0,'incorrect'),event(b,1,'correct'),event(c,2,'correct',h.addDays(h.today(),2)),event(d,3,'incorrect',h.addDays(h.today(),2)));
    check(bank.filter(q=>h.eligibleForMode(q,'review')).map(q=>q.id).sort().join()=== [a.id,b.id].sort().join(),'due-only review eligibility');
    check(bank.filter(q=>h.eligibleForMode(q,'mistakes')).map(q=>q.id).sort().join()=== [a.id,d.id].sort().join(),'mistake-only eligibility');
    check(h.balancedItems(bank.filter(q=>h.eligibleForMode(q,'review')),'review').length===2,'due small pool');
    check(h.balancedItems(bank.filter(q=>h.eligibleForMode(q,'mistakes')),'mistakes').length===2,'mistake small pool');
    reset();
    const tiny=[a,b,{...a,id:'qa-duplicate-prompt'}];
    let first=h.balancedItems(tiny,'adaptive');check(first.length===2,'duplicate prompt reduces tiny set');h.rememberSet(first,'adaptive');
    let second=h.balancedItems(tiny,'adaptive',new Set(first.map(q=>q.id)));check(second.length===2&&new Set(second.map(h.promptKey)).size===2,'tiny pool reuse without duplicate prompt');
    check(h.balancedItems([],'review').length===0,'empty pool');
    reset();
    const groups=new Map();for(const q of bank){const k=h.conceptKey(q);if(k&&!q.preview){if(!groups.has(k))groups.set(k,[]);groups.get(k).push(q);}}
    const pair=[...groups.values()].find(g=>g.length>=2&&g.some(x=>h.promptKey(x)!==h.promptKey(g[0])));
    check(!!pair,'reinforcement fixture available');const q=pair[0];
    h.setSession({id:'qa-reinforce',mode:'adaptive',queue:[],reinforcements:0});
    const other=h.variedReinforcement(q);
    check(!!other&&other.id!==q.id&&h.promptKey(other)!==h.promptKey(q)&&h.conceptKey(other)===h.conceptKey(q),'same concept distinct fresh reinforcement');
    h.S.recentQuestionSets=[{mode:'adaptive',ids:pair.map(x=>x.id)}];
    check(!h.variedReinforcement(q),'skip exhausted/recent reinforcement');
    console.log('PASS ERM-040 extended logic: '+checks+' assertions across three seeded runs, review, mistakes, tiny pools, backup and reinforcement.');
  }finally{Math.random=rng;for(const k of Object.keys(h.S))delete h.S[k];Object.assign(h.S,initial);h.setSession(null);h.setPrevious([]);}
}

// ERM-016 lexical alternatives: preserve required grammatical forms and canonical glosses.
{
 const additions={"ind-noun-15-gr":["η αδερφή"],"ind-noun-15-pl":["οι αδερφές"],"ind-noun-15-gen":["της αδερφής"],"ind-noun-16-gr":["ο αδερφός"],"ind-noun-16-pl":["οι αδερφοί"],"ind-noun-16-gen":["του αδερφού"],"ind-noun-24-gr":["το αβγό"],"ind-noun-24-pl":["τα αβγά"],"ind-noun-24-gen":["του αβγού"],"ind-noun-9-en":["home","the home"],"ind-noun-20-en":["dish","the dish"],"ind-noun-32-en":["town","the town"]};
 for(const [id,values] of Object.entries(additions)){const q=bank.find(q=>q.id===id);for(const v of values)assert(h.classify(q,v)[0]==='correct',id+' '+v);}
 for(const [id,form] of Object.entries({"ind-noun-15-gr":"η αδερφή","ind-noun-15-pl":"οι αδερφές","ind-noun-15-gen":"της αδερφής","ind-noun-16-gr":"ο αδερφός","ind-noun-16-pl":"οι αδερφοί","ind-noun-16-gen":"του αδερφού","ind-noun-24-gr":"το αβγό","ind-noun-24-pl":"τα αβγά","ind-noun-24-gen":"του αβγού"})){const q=bank.find(q=>q.id===id);assert(h.classify(q,form.split(' ').slice(1).join(' '))[0]!=='correct','required article '+id);}
 console.log('PASS ERM-016: 15 new answer variants on 12 existing IDs; required articles retained.');
}

// ERM-016: consistent alternate noun forms without relaxing case, number or article.
{
 const additions={"ind-noun-14-gr":"ο άνδρας","ind-noun-14-pl":"οι άνδρες","ind-noun-14-gen":"του άνδρα","ind-noun-45-pl":"τα δάκτυλα","ind-noun-45-gen":"του δακτύλου"};
 for(const [id,v] of Object.entries(additions)){const q=bank.find(q=>q.id===id);assert(h.classify(q,v)[0]==='correct',id+' variant');assert(h.classify(q,v.split(' ').slice(1).join(' '))[0]!=='correct',id+' missing article');}
 for(const [id,bad] of Object.entries({'ind-noun-14-pl':'ο άνδρας','ind-noun-14-gen':'οι άνδρες','ind-noun-45-pl':'το δάκτυλο','ind-noun-45-gen':'τα δάκτυλα'})){assert(h.classify(bank.find(q=>q.id===id),bad)[0]!=='correct',id+' wrong inflection');}
 console.log('PASS ERM-016: five alternate noun forms with article, case and number checks.');
}

// ERM-016: genitive teaching scope and all noun pattern examples.
{
 const patterns=JSON.parse(line('const nounEndingPatterns=').slice('const nounEndingPatterns='.length,-1));
 const plain=s=>s.normalize('NFD').replace(/\p{M}/gu,'');
 const matches=(q,from,to)=>{const n=plain(q.prompt.split(' ').at(-1)),a=plain(q.answers[0].split(' ').at(-1));return n.endsWith(from)&&n.slice(0,-from.length)+to===a;};
 let examples=0;
 for(const [skill,rows] of Object.entries(patterns))for(const [from,to,id] of rows){const q=bank.find(q=>q.id===id);assert(q&&q.skill===skill&&matches(q,from,to),'pattern example '+id);examples++;}
 for(const q of bank.filter(q=>/plurals|genitive/.test(q.skill))){assert(patterns[q.skill].some(([from,to])=>matches(q,from,to)),'pattern coverage '+q.id);if(q.skill.endsWith('genitive'))assert(q.rule.includes('possession or another relationship'),'genitive scope '+q.id);}
 console.log('PASS ERM-016: '+examples+' pattern examples, 116 noun pattern mappings, 58 genitive explanations.');
}

// Owner review P0: exact letter case, sigma, grammatical variants, canonical orthography.
{
 const letters=bank.filter(q=>/^letter-\d+-(upper|lower)$/.test(q.id));assert(letters.length===48,'48 letter cases');
 for(const q of letters){const a=q.answers[0],opposite=a===a.toUpperCase()?a.toLowerCase():a.toUpperCase();assert(h.classify(q,a)[0]==='correct'&&h.classify(q,opposite)[0]==='incorrect','letter case '+q.id);}
 const sigma=bank.find(q=>q.id==='a01');assert(h.classify(sigma,'ς')[0]==='correct'&&h.classify(sigma,'σ')[0]==='incorrect'&&h.classify(sigma,'Σ')[0]==='incorrect','final sigma');
 const extra={'ind-noun-38-gr':['το αφτί'],'ind-noun-38-pl':['τα αφτιά'],'ind-noun-38-gen':['του αφτιού'],'ind-noun-46-gen':['του γονάτου','του γόνατου']};
 for(const [id,forms] of Object.entries(extra)){const q=bank.find(q=>q.id===id);for(const a of forms){assert(h.classify(q,a)[0]==='correct','alternate '+id);assert(h.classify(q,a.split(' ').slice(1).join(' '))[0]!=='correct','article '+id);}}
 for(const [id,word] of [['r02','σου'],['ind-social-hello-polite','σας']]){const q=bank.find(q=>q.id===id);assert(q.answers.length===1&&q.answers[0]==='Γεια '+word,'canonical greeting');assert(h.classify(q,'γειά '+word)[0]===(h.accentAssessment?'correct':'partial'),'accent feedback');assert(h.classify(q,'γεια '+word)[0]==='correct','unaccented greeting');}
 const ath=bank.find(q=>q.id==='ind-phrase-11');assert(ath.answers.every(a=>a.includes('Αθήνα'))&&h.classify(ath,'μένω στην αθήνα')[0]==='correct','Athens proper noun, case-insensitive grading');
 assert(bank.filter(q=>q.skill.endsWith('genitive')&&q.prompt.startsWith('Give the singular genitive form (with article):')).length===58,'genitive prompt count');
 const patternLine=line('function directNounPattern(q)');const patterns=JSON.parse(line('const nounEndingPatterns=').slice('const nounEndingPatterns='.length,-1));const direct=new Function('nounEndingPatterns',patternLine+';return directNounPattern;')(patterns);assert(bank.filter(direct).length===116,'updated feedback recognition');
 const oldDraft=h.preparedImport(state(snapshot('ind-noun-38-gen','adaptive')));assert(oldDraft.activePractice&&h.activeSnapshotStatus(oldDraft.activePractice,oldDraft)==='ready','existing genitive draft');
 console.log('PASS owner review: 48 letter cases, final sigma, five added forms, canonical greetings/Athens, 58 genitive prompts, 116 feedback patterns, compatible draft.');
}

// ERM-016: concept-specific recall hints without Greek answers.
{
 const target=bank.filter(q=>/plurals|genitive|Present tense/.test(q.skill));
 assert(target.length===224,'target hint scope');
 for(const q of target){assert(q.hint!=='Consider the requested grammatical form.'&&q.hint.length>40,'specific hint '+q.id);assert(!/[\p{Script=Greek}]/u.test(q.hint),'no Greek answer disclosed '+q.id);}
 assert(bank.filter(q=>q.hint==='Consider the requested grammatical form.').length===0,'no remaining generic hints');
 assert(new Set(target.map(q=>q.hint)).size>=24,'hint diversity');
 console.log('PASS ERM-016: 224 targeted grammar hints, no remaining generic hints; no Greek answer strings disclosed.');
}

// Remaining generic hints: alphabet, numbers, adjectives, social language and sentences.
{
 const target=bank.filter(q=>['Alphabet & spelling','Numbers','Adjective agreement','Greetings','Conversation','Sentence construction'].includes(q.skill));
 assert(target.length===177,'remaining competency coverage');
 for(const q of target){assert(q.hint.length>30&&q.hint!=='Consider the requested grammatical form.','specific hint '+q.id);assert(!/[\p{Script=Greek}]/u.test(q.hint),'Greek answer not disclosed '+q.id);}
 assert(bank.every(q=>q.hint&&q.hint!=='Consider the requested grammatical form.'),'all hints populated');
 console.log('PASS ERM-016: all 383 generic grammatical hints replaced; 517 populated hints.');
}

{for(const mode of modes){const pool=bank.filter(q=>h.eligibleForMode(q,"lesson",[mode]));assert(pool.length>0&&pool.every(q=>h.topicMatch(q,mode)),"weekly topic scope "+mode);const picks=h.balancedItems(pool,"lesson");assert(picks.every(q=>h.topicMatch(q,mode)),"weekly topic selected scope "+mode);}assert(bank.filter(q=>h.eligibleForMode(q,"lesson",[])).length===0,"empty weekly selection");assert(bank.filter(q=>h.eligibleForMode(q,"lesson",["Present tense"])).every(q=>q.skill==="Present tense"),"saved lesson skill scope");console.log("PASS weekly topic scopes and existing skill-based lessons");}

// Short-set word diversity: repeat only if all eligible lexical families are exhausted.
{
 const key=new Function('seed','unaccent','promptKey',block('function shortWordKey(q)','function recentRotation()')+';return shortWordKey')(bank,s=>s.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase(),h.promptKey);
 const initial=structuredClone(h.S),rng=Math.random;requestedLimit='5';let tested=0;
 try{for(let seedNumber=1;seedNumber<=30;seedNumber++){let n=seedNumber;Math.random=()=>((n=(Math.imul(n,1664525)+1013904223)>>>0)/4294967296);for(const mode of [...modes,'adaptive','vocab','verbs']){const pool=bank.filter(q=>h.eligibleForMode(q,mode));const picks=h.balancedItems(pool,mode);assert(picks.length===Math.min(5,pool.length),'short set length '+mode);assert(new Set(picks.map(key)).size===Math.min(picks.length,new Set(pool.map(key)).size),'short word families '+mode);h.rememberSet(picks,mode);tested++;}}
 const mouth=bank.filter(q=>q.id.startsWith('ind-noun-40-'));assert(new Set(mouth.map(key)).size===1,'same noun family across directions and forms');const picks=h.balancedItems(mouth,'vocab');assert(picks.length===mouth.length,'small pool retains distinct prompts');
 }finally{requestedLimit='20';Math.random=rng;for(const k of Object.keys(h.S))delete h.S[k];Object.assign(h.S,initial)}console.log('PASS short-set variety: '+tested+' seeded selections, lexical families and narrow-pool fallback');
}

// ERM-070: chronological exact-item evidence (no browser/storage or provider data required).
{
 const measure=new Function(block('function metricDate(d)','function dashboardEvidence()')+';return learningEvidence')();
 const today='2026-12-18',ids=new Set(['a','b','c','d','e','f','g','h']);
 const ev=(id,item,date,grade='correct',phase='independent',help='',extra={})=>({id,item,date,time:date+'T12:00:00Z',grade,phase,help,session:'s',gap:99,unseen:true,...extra});
 const fixtures=[ev('a1','a','2026-12-01'),ev('a2','a','2026-12-08'),ev('a3','a','2026-12-18'),ev('b1','b','2026-12-12'),ev('b2','b','2026-12-18'),ev('c1','c','2026-12-01'),ev('c2','c','2026-12-16','correct','reinforcement'),ev('c3','c','2026-12-18'),ev('d1','d','2026-12-01'),ev('d2','d','2026-12-08'),ev('d3','d','2026-12-18','incorrect'),ev('d4','d','2026-12-18','correct','reinforcement','',{time:'2026-12-18T13:00:00Z'}),ev('e1','e','2026-12-18','correct','checkpoint'),ev('f1','f','2026-12-01'),ev('f2','f','2026-12-08','correct','independent','hint'),ev('g1','g','2026-12-01','incorrect'),ev('g2','g','2026-12-08'),ev('g3','g','2026-12-18','incorrect'),ev('h1','h','2026-12-18','correct','independent',undefined,{help:undefined}),ev('future','a','2026-12-19','incorrect'),ev('invalid','a','2026-11-31'),ev('archived','retired','2026-12-18'),ev('active','a','2026-12-18','incorrect','checkpoint','',{session:'open'})];
 const before=JSON.stringify(fixtures);const m=measure([...fixtures].reverse(),ids,today,'open');
 assert(JSON.stringify(fixtures)===before,'no mutation');assert(m.historical.length===20,'dated records including retired');assert(m.current.length===19,'active IDs');assert(m.measured.length===18&&m.unclassified===1,'missing help excluded');assert(m.invalidDates===2,'invalid date/future excluded');
 assert(m.i.length===16&&m.r.length===2,'known independent vs reinforcement');
 assert(m.delayed.map(e=>e.id).sort().join()===['a2','a3','d2','d3','f2','g2','g3'].sort().join(),'real delayed gaps including assisted failures; ignores persisted gap flags and immediate retries');
 assert(m.delayed.filter(e=>e.grade==='correct'&&!e.help).length===4,'correct delayed numerator');assert(m.mastered.size===1&&m.mastered.has('a'),'only a meets mastery, latest reinforcement cannot repair independent lapse');
 assert(m.transfer.length===1&&m.transfer[0].id==='e1','only unseen checkpoint by chronology');assert(m.weekRecalled.size===1&&m.weekRecalled.has('a')&&m.weekEligible.size===3,'weekly distinct eligible IDs and recalled IDs');
 assert(m.missed.size===3&&m.corrected.size===1&&m.corrected.has('g'),'later-day independent correction');assert(m.repeated.length===1&&m.repeated[0].id==='g3','post-correction repeat');
 // Same exact question, controlled dates. Neither stored gap nor a later
 // same-day success should turn a failed delayed check into a success.
 const prior=ev('prior','a','2026-12-11');
 const now=ev('now','a',today,'correct','independent','',{gap:0});
 const repeat={...now,id:'repeat',time:today+'T13:00:00Z'};
 const checkGap=(name,history,total,recalled)=>{
  const result=measure(history,ids,today);
  assert(result.delayed.length===total && result.weekEligible.size===total &&
    result.weekRecalled.size===recalled,name);
 };
 checkGap('six days',[{...prior,date:'2026-12-12',time:'2026-12-12T12:00:00Z'},now],0,0);
 checkGap('seven days',[prior,now],1,1);
 checkGap('missing date',[{...prior,date:null},now],0,0);
 checkGap('same-day revisit',[prior,repeat,now],1,1);
 checkGap('hint then unaided',[prior,{...now,help:'hint'},repeat],1,0);
 checkGap('miss then unaided',[prior,{...now,grade:'incorrect'},repeat],1,0);
 checkGap('intervening review',[prior,ev('review','a','2026-12-15','correct','reinforcement'),now],0,0);
 checkGap('extra review only',[prior,{...now,phase:'reinforcement'}],0,0);
 checkGap('finished checkpoint',[prior,{...now,phase:'checkpoint'}],1,1);
 const blank=measure([],ids,today);assert(blank.i.length===0&&blank.delayed.length===0&&blank.mastered.size===0,'untested and zero denominator');
 const ambiguous=measure([ev('x','a','2026-12-01'),ev('y','a','2026-12-08','correct','independent','',{time:null}),ev('z','a','2026-12-08')],ids,today);assert(ambiguous.delayed.length===0,'ambiguous same-day chronology excluded');
 console.log('PASS ERM-070 hand-calculated metric fixture: chronological gaps, mastery, date quality, missing evidence, corrections, transfer, rolling distinct IDs, no mutation');
}

// New feature candidate is staging-only. Production baseline remains unchanged.
if(script.includes('function adjectiveFormDiagnosis(')){
 const adjective=new Function('seed','normalize','esc',block('function adjectiveFormDiagnosis(q,e)','function wordMeaningFeedback(q,e)')+';return adjectiveFormDiagnosis;')(bank,s=>s.normalize('NFC').trim().toLocaleLowerCase(),String);
 const q=bank.find(q=>q.id==='ind-adj-good-3');
 const actual=adjective(q,{grade:'incorrect',help:'',answer:'καλό'});
 assert(actual.includes('means good')&&actual.includes('neuter singular')&&actual.includes('masculine plural')&&actual.includes('καλοί'),'known adjective feedback');
 assert(!adjective(q,{grade:'incorrect',help:'',answer:'χαζό'}),'unrelated word not conflated');
 assert(!adjective(q,{grade:'correct',help:'',answer:'καλοί'}),'correct excluded');
 assert(!adjective(q,{grade:'incorrect',help:'reveal',answer:'καλό'}),'revealed excluded');
 for(const item of bank.filter(q=>q.skill==='Adjective agreement')){
  const family=item.id.slice(0,-1);
  for(const other of bank.filter(q=>q.id.startsWith(family)&&q.id!==item.id))for(const answer of other.answers)if(!item.answers.includes(answer))assert(adjective(item,{grade:'incorrect',help:'',answer}),'missing agreement diagnosis '+item.id+' '+answer);
 }
 const badges=new Function('topicNames',block(line('function badgeCoveredIds(')?'function badgeCoveredIds(':'function sectionAchievements(bank,independent)','function renderSectionAchievements(m)')+';return sectionAchievements;')({daily:'Daily',body:'Body'});
 let sample=[{id:'a',topic:'daily'},{id:'b',topic:'daily'},{id:'c',topic:'daily',preview:true},{id:'d',topic:'body'}];
 const event=(item,help='',phase='independent',grade='correct')=>({item,help,phase,grade});
 assert(badges(sample,[]).every(b=>!b.earned),'no empty badges');
 assert(!badges(sample,[event('a'),event('b','hint'),event('b','','reinforcement')])[0].earned,'hint and retry excluded');
 assert(badges(sample,[event('a'),event('a'),event('b','','checkpoint')])[0].earned,'complete with independent exact IDs');
 assert(!badges(sample,[event('a'),event('b','','checkpoint'),event('retired')])[1].earned,'other topic remains incomplete');
 console.log('PASS adjective-family feedback and topic badge completion fixtures');
}

if(script.includes('const storyKeyWords=')){
 const story=new Function(block('const storyKeyWords=','function storyTranslation(')+';return {storyKeyWords,storyScenes,storyQuestions,storyScore,storySpeaker,storyHighlightParts,storyVocabCue};')();
 assert(story.storyScenes.every(s=>s.greek.split('\n').length===s.english.split('\n').length),'each story line has an aligned English translation');
 assert(story.storyKeyWords.length===14&&story.storyScenes.length===4&&story.storyQuestions.length===10,'story lesson composition');
 assert(story.storyKeyWords.every(([g,e,c])=>g&&e&&c&&/[A-Z]/.test(c)&&story.storyVocabCue(g)===c),'all 14 vocabulary entries have stress-marked pronunciation');
 assert(story.storyScenes.every(scene=>scene.vocab.every(([g])=>story.storyVocabCue(g))),'all recap vocabulary has pronunciation');
 assert(story.storyVocabCue('Καλά Χριστούγεννα!')==='kah-LAH khree-STOO-yeh-nah'&&story.storyVocabCue('unknown')==='','authored phrase and unknown cue');
 const speakers=story.storyScenes.flatMap(s=>s.greek.split('\n')).map(story.storySpeaker);
 assert(speakers.every(s=>s&&s.name&&s.key&&s.utterance)&&new Set(speakers.map(s=>s.key)).size===5,'five explicit speaker identities, all dialogue lines classified');
 assert(story.storySpeaker('Τι κάνεις;')===null,'quiz text not classified as dialogue');
 const dialogue=story.storyScenes.map(s=>s.greek).join(' ').toLocaleLowerCase('el');
 for(const word of ['καλά χριστούγεννα','καλή χρονιά','χρόνια πολλά','υγεία','χαρά','ευτυχία','με αγάπη','σ’ αγαπώ','αγάπη μου'])assert(dialogue.includes(word),'whiteboard phrase reused '+word);
 for(const q of story.storyQuestions.slice(0,5)){assert(q.options.length===3&&new Set(q.options).size===3&&q.answer>=0&&q.answer<3&&q.explanation&&q.english,'three distinct choices and supported feedback');assert(dialogue.includes(q.options[q.answer].toLocaleLowerCase('el').replace(/[!?]$/,'')),'answer grounded in story '+q.greek);}
 const tf=story.storyQuestions.slice(5);assert(tf.every(q=>q.type==='true-false'&&q.options.join('|')==='Σωστό|Λάθος'&&q.english&&q.explanation)&&tf.map(q=>q.answer).join(',')==='0,1,0,1,0','true/false choices and answer key');
 const marked=story.storyScenes.flatMap(s=>s.greek.split('\n')).flatMap(line=>{const utterance=story.storySpeaker(line).utterance;const parts=story.storyHighlightParts(utterance);assert(parts.join('')===utterance,'highlighting preserves text');return parts.filter((_,i)=>i%2).map(x=>x.toLocaleLowerCase('el'));});
 for(const term of ['καλά χριστούγεννα','καλή χρονιά','χρόνια πολλά','υγεία','χαρά','ευτυχία','με αγάπη','σ’ αγαπώ','αγάπη μου','δώρα','βιβλία','πίνω','πίνεις','τρώω','τρως','έχουμε'])assert(marked.includes(term),'highlighted '+term);
 assert(story.storyHighlightParts('χαράδρα').length===1,'no substring matches');
 assert(story.storyScore([0,1,2,1,0,0,1,0,1,0])===10&&story.storyScore([1,1,2,1,0,0,1,0,1,0])===9&&story.storyScore([])===0,'mixed exercise score');
 console.log('PASS holiday story key words, story-grounded answer options, and score fixtures');
}

require('./reference_logic.cjs');

// ERM-078/040: every exact core ID is reachable by topic practice, not just the
// recently omitted ones. Production remains on the previous selector until promotion.
if(script.includes('function badgeCoveredIds(')){
 const original=structuredClone(h.S),rng=Math.random;let checks=0,completed=0,sets=0;
 const check=(c,m)=>{assert(c,'badge coverage: '+m);checks++;};
 const reset=()=>{for(const k of Object.keys(h.S))delete h.S[k];Object.assign(h.S,h.defaultState());h.setSession(null);h.setPrevious([]);};
 const event=(q,i,grade='correct',help='',phase='independent',extra={})=>({id:'coverage-'+i,item:q.id,skill:q.skill,prompt:q.prompt,date:h.today(),time:h.today()+'T00:00:00Z',due:h.today(),grade,originalGrade:grade,help,phase,session:'coverage-history',...extra});
 try{
  let n=47;Math.random=()=>((n=(Math.imul(n,1664525)+1013904223)>>>0)/4294967296);
  for(const length of [5,10,20]){
   requestedLimit=String(length);
   for(const mode of modes){
    reset();const pool=bank.filter(q=>h.eligibleForMode(q,mode));const covered=new Set();let attempts=0;
    while(covered.size<pool.length&&attempts++<200){
     const picks=h.balancedItems(pool,mode,new Set(h.recentSets().at(-1)?.ids||[]));
     check(picks.length>0&&picks.length<=Math.min(length,pool.length-covered.size),'bounded nonempty remaining set '+mode);
     check(picks.every(q=>!covered.has(q.id)&&h.topicMatch(q,mode)),'only remaining exact IDs '+mode);
     check(new Set(picks.map(h.promptKey)).size===picks.length,'no duplicate prompt in set');
     h.rememberSet(picks,mode);picks.forEach(q=>{covered.add(q.id);h.S.events.push(event(q,covered.size));});sets++;
    }
    check(covered.size===pool.length,'all core IDs reachable '+mode);
    const review=h.balancedItems(pool,mode);check(review.length>0&&review.every(q=>covered.has(q.id)),'normal review resumes after completion');
    completed++;
   }
  }
  requestedLimit='5';
  for(const mode of modes){
   reset();const pool=bank.filter(q=>h.eligibleForMode(q,mode)),missing=pool[0];
   h.S.events=pool.slice(1).map((q,i)=>event(q,i));
   h.S.events.push(event(missing,900,'correct','hint'),event(missing,901,'correct','','reinforcement'),event(missing,902,'incorrect'),event(missing,903,'correct','','checkpoint',{session:'active-checkpoint'}),event(missing,904,'correct','','independent',{date:h.addDays(h.today(),1)}),event(missing,905,'correct','','unknown'));
   h.setSession({mode:'checkpoint',id:'active-checkpoint',queue:[]});
   h.rememberSet([missing],mode);
   const picks=h.balancedItems(pool,mode,new Set([missing.id]));
   check(picks.length===1&&picks[0].id===missing.id,'last uncovered item despite recent exposure, help, retry, future date or active checkpoint '+mode);
   h.setSession(null);
   check(h.balancedItems(pool,mode).length===5,'finished checkpoint counts as coverage '+mode);
  }
 }finally{requestedLimit='20';Math.random=rng;reset();Object.assign(h.S,original)}
 console.log('PASS ERM-078 coverage-first: '+completed+' full section trajectories at 5/10/20, '+sets+' sets, '+checks+' assertions, every last missing ID reachable');
}

// Accent coaching acceptance across the current exact bank and protected distinctions.
if(h.accentAssessment){
 const byId=id=>bank.find(q=>q.id===id);
 const check=(id,a,grade,expected)=>{const q=byId(id);assert(q,id);assert(h.classify(q,a)[0]===grade,id+' '+a+' expected '+grade);if(expected){const m=h.accentAssessment(q,a);assert(m?.expected===expected,id+' correct display form '+expected);assert((m.contrasts.length===0)===(grade==='correct'),id+' contrast status');}};
 check('ind-noun-50-gr','το βιβλιο','correct','το βιβλίο');
 check('ind-noun-50-gr','το βίβλιο','correct','το βιβλίο');
 check('ind-noun-50-gr','το βιβλίο'.normalize('NFD'),'correct');
 assert(h.accentAssessment(byId('ind-noun-50-gr'),'το βιβλίο')===null,'exact answer no coaching');
 check('ind-noun-50-gr','το βιβλϊο','partial');
 check('ind-noun-50-gr','το βιβλια','incorrect');
 check('ind-noun-50-gr','βιβλίο','partial');
 check('ind-noun-1-gr','η κουζινα','correct','η κουζίνα');
 check('ind-noun-1-gr','ή κουζινα','partial','η κουζίνα');
 check('ind-noun-47-gr','ο ωμος','partial','ο ώμος');
 check('ind-noun-47-gr','ο ωμός','partial','ο ώμος');
 check('ind-noun-47-pl','οι ωμοί','partial','οι ώμοι');
 check('ind-noun-47-gen','του ωμού','partial','του ώμου');
 check('ind-noun-37-pl','τα ματιά','partial','τα μάτια');
 check('ind-noun-43-pl','τα χεριά','partial','τα χέρια');
 check('ind-noun-44-pl','τα ποδιά','partial','τα πόδια');
 check('ind-adj-good-0','κάλος','partial','καλός');
 check('ind-adj-good-2','καλο','partial','καλό');
 check('ind-adj-good-3','κάλοι','partial','καλοί');
 check('ind-social-ask-informal','πως είσαι;','partial','πώς είσαι;');
 check('ind-social-ask-informal','πώς εισαι;','correct','πώς είσαι;');
 check('ind-social-ask-informal','τι κανεις;','correct','τι κάνεις;');
 check('verb-eimai-0','εγω ειμαι','correct','εγώ είμαι');
 check('verb-eimai-0','εσύ ειμαι','incorrect');
 check('verb-eimai-0','εγω ειμαι σημερα','incorrect');
 check('letter-1-upper','α','incorrect');
 check('ind-noun-50-en','bóok','partial');
 check('r02','γειά σου','correct','Γεια σου');
 assert(h.greekTonosOnly('αΐ')==='αϊ','diaeresis preserved when tonos removed');
 assert(h.greekTonosOnly('bóok')==='bóok','Latin accent preserved');
 let coached=0,protectedCount=0;
 for(const q of bank){if(q.caseSensitive)continue;for(const a of q.answers){if(!/\p{Script=Greek}/u.test(a))continue;const bare=h.greekTonosOnly(a);const match=h.accentAssessment(q,bare);if(!match)continue;const grade=h.classify(q,bare)[0];if(match.contrasts.length){assert(grade!=='correct',q.id+' ambiguous '+bare);protectedCount++;}else{assert(grade==='correct',q.id+' stress-only '+bare);coached++;}}}
 assert(coached>300&&protectedCount>=10,'all-bank coverage');
 console.log('PASS accent coaching: '+coached+' stress-only bank variants accepted; '+protectedCount+' meaning-sensitive variants retained; exact answers, spellings, articles, pronouns, diaeresis and letter case preserved.');
}

// Legacy 517-ID saves omit built-in questions. Simulate an upgrade straight
// to 518, plus restoring two different sets of earned badges in either order.
if(script.includes('function retainAwards(')){
 const grow=setup.replace('const originalBadgeIds=',"seed.push({...seed[0],id:'future-item'});const originalBadgeIds=");
 const api=new Function('document',grow+';return {preparedImport,mergedBackup,defaultState}')({});
 const old={...api.defaultState(),bank:[],events:bank.map((q,i)=>({id:'legacy-'+i,item:q.id,session:'old',phase:'independent',date:'2026-01-01',grade:'correct',help:''}))};
 const previous=JSON.stringify(old);
 const migrated=api.preparedImport(old);
 assertNode.equal(migrated.bank.length,518);
 assertNode.equal(migrated.earnedBadges.length,9);
 assertNode.equal(JSON.stringify(old),previous);
 assertNode.deepEqual(migrated.events,old.events);
 const pending=structuredClone(old);pending.events[0].phase='checkpoint';pending.activePractice={session:{mode:'checkpoint',id:'old'}};
 assert(!api.preparedImport(pending).earnedBadges.includes('course'),'pending checkpoint is not a completed award');
 const onlyHints=structuredClone(old);onlyHints.events.forEach(e=>e.help='hint');
 assertNode.deepEqual(api.preparedImport(onlyHints).earnedBadges,['course']);
 const left={...api.defaultState(),earnedBadges:['home','daily']},right={...api.defaultState(),earnedBadges:['course','body']};
 for(const [a,b] of [[left,right],[right,left]]){
  const merged=api.mergedBackup(a,b).result;
  assertNode.deepEqual(merged.earnedBadges,['body','course','daily','home']);
  assertNode.deepEqual(api.mergedBackup(merged,b).result.earnedBadges,merged.earnedBadges);
 }
 const fresh=api.preparedImport(api.defaultState());
 fresh.events=old.events;
 assert(!api.preparedImport(fresh).earnedBadges.includes('course'),'new learners finish the current bank');
 console.log('PASS 517 to 518, all prior awards, no early awards, hint-only history, repeated two-way backup merges');
}

{
 const verbs=bank.filter(q=>q.skill==='Present tense');
 assert(verbs.length===108 && new Set(verbs.map(q=>q.lemma)).size===18,'verb coverage');
 const firstPerson=verbs.filter(q=>q.id.endsWith('-0'));
 assert(firstPerson.length===18,'first-person coverage');
 for(const q of firstPerson){
   assert(!/\p{Script=Greek}/u.test(q.prompt),'Greek cue in English recall prompt '+q.id);
   assert(q.answers.every(a=>!q.prompt.includes(a)),'answer shown in prompt '+q.id);
 }
 for(const q of bank.filter(q=>['Present tense','Vocabulary','Numbers','Adjective agreement'].includes(q.skill)||/ (genitive|plurals)$/.test(q.skill))){
  const clue=h.hintCopy(q);
  assert(clue&&clue!==q.hint&&!q.answers.some(a=>clue.toLowerCase().includes(a.toLowerCase())),q.id+' '+clue);
  assert(h.hintCopy({...q,hint:''})==='','missing hint must not use help');
  if(q.skill==='Present tense')assert(clue.includes(['εγώ','εσύ','αυτός','εμείς','εσείς','they'][q.person]),q.id);
 }
 const clueFor=answer=>h.hintCopy(verbs.find(q=>q.answers[0]===answer));
 assert(/πίν-.*γράφουμε/.test(clueFor('πίνουμε')),'regular model');
 assert(/μιλ-.*περπατάς/.test(clueFor('μιλάς')),'contracted model');
 assert(clueFor('είστε').includes('είστ…'),'irregular cue');
 console.log('PASS guided practice hints across all verbs, nouns, adjectives and numbers');
}

{
 const targets=bank.filter(q=>['Alphabet & spelling','Sentence construction'].includes(q.skill));
 assert(targets.length===78,'all sentence and alphabet items');
 for(const q of targets){
  const clue=h.hintCopy(q);
  assert(clue && clue!==q.hint && !q.answers.some(a=>clue.includes(a)),q.id+' '+clue);
 }
 assert(/περπατ-.*κήπ-/.test(h.hintCopy(bank.find(q=>q.id==='ind-phrase-7'))),'garden');
 const protectedIds=new Set();
 for(const q of bank.filter(q=>!q.caseSensitive)){
  for(const a of q.answers){
   const bare=h.greekTonosOnly(a);
   if(h.greekTonosOnly(a)===a.toLowerCase()||!/[άέήίόύώ]/i.test(a))continue;
   if(h.classify(q,bare)[0]!=='correct')protectedIds.add(q.id);
  }
 }
 assertNode.deepEqual([...protectedIds].sort(),[
  'ind-noun-37-pl','ind-noun-43-pl','ind-noun-44-pl','ind-noun-47-gr','ind-noun-47-pl','ind-noun-47-gen',
  'ind-adj-good-0','ind-adj-good-2','ind-adj-good-3','ind-social-ask-informal','ind-social-ask-polite'
 ].sort());
 assert(coachingAudit(),'practice and Talk must protect the same meanings');
 function coachingAudit(){
  const talk=fs.readFileSync(require('node:path').join(__dirname,process.env.ERMIS_PRODUCTION_CANDIDATE?'../conversation/meeting.mjs':'../staging/independent/conversation/meeting.mjs'),'utf8');
  const groups=new Function(block('const accentContrastGroups=', 'const accentContrastByBase=')+'return accentContrastGroups')();
  return groups.map(group=>h.greekTonosOnly(group[0][0])).join(' ')===talk.match(/const contrastBases=new Set\('([^']+)'/)[1];
 }
 console.log('PASS 78 sentence and letter hints, all 11 stress exceptions, matching Talk contrasts');
}

{
 const seed=[];
 const initial=new Function('seed',line('const defaultState=')+';return defaultState()')(seed);
 const lengthFor=new Function('S',line('function preferredPracticeLength()')+';return preferredPracticeLength()');
 assertNode.equal(lengthFor(initial),5);
 assertNode.equal(lengthFor({}),10);
 assertNode.equal(lengthFor({lastPracticeLimit:999}),10);
 for(const n of [5,10,20]){
  const prior={lastPracticeLimit:n,activePractice:{session:{target:10},draft:'test'},events:[{grade:'correct'}]};
  const before=JSON.stringify(prior);
  assertNode.equal(lengthFor(prior),n);
  assertNode.equal(JSON.stringify(prior),before);
 }
 assert(html.includes('data-length="5" aria-pressed="true"'),'Home initial length');
 assert(html.includes('id="limit"><option selected="">5</option><option>10</option>'),'Practice initial length');
 console.log('PASS C1 fresh defaults, existing preferences, legacy fallback and read-only selection');
}

if(!process.env.ERMIS_PRODUCTION_CANDIDATE){
 const why=new Function(block('function practiceReason(','function renderQuestion(')+';return practiceReason')();
 const sample={id:'test'}, set={mode:'adaptive',selectionReasons:{test:'hint'}};
 assertNode.match(why(sample,'independent',set),/used a hint/);
 assertNode.match(why(sample,'reinforcement',set),/extra question/);
 assertNode.match(why(sample,'independent',{mode:'checkpoint'}),/knowledge check/);
 assertNode.match(why(sample,'independent',{mode:'adaptive'}),/saved set/);
 assertNode.match(why(sample,'independent',{selectionReasons:{test:'<script>'}}),/saved set/);
 console.log('PASS C2 reason selection, overrides and legacy fallback');
}
