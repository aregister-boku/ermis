// Candidate-only checks. No network or learner data. Run: node tests/independent-curriculum.cjs
const fs=require('node:fs');const assertNode=require('node:assert/strict');
const html=fs.readFileSync(require('node:path').join(__dirname,'../staging/independent/index.html'),'utf8');
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];new Function(script);
const assert=(x,m)=>assertNode.ok(x,m);
const line=start=>script.split('\n').find(x=>x.trimStart().startsWith(start)),block=(from,to)=>script.slice(script.indexOf(from),script.indexOf(to,script.indexOf(from)));
const setup=block('const seed=',' let S,storageOK')+'\n'+block(' function safeRecordId',' try{const raw=localStorage.getItem(KEY)')+'\n'+line('function canonicalStorage(')+'\n'+line('const $=id')+'\n'+line('function normalize(s)')+'\n'+line('function classify(q,a)')+'\n'+block('function recentSets()','function start(fresh=')+'\n'+line('function validLesson(x)')+'\n';
const h=new Function('document',setup+"let S=defaultState(),session=null,lessonFocus=[],previousQuestionSet=new Set();const lessonFields=['id','date','title','topics','changes','review','privateNote'];return {seed,S,validState,mergeCurriculum,mergedBackup,preparedImport,mergeArchivedPractice,migrationReason,activeSnapshotStatus,balancedItems,rememberSet,promptKey,rotationContext,eligibleForMode,classify,canonicalStorage,topicMode,topicMatch};")({getElementById:()=>({value:'20'}),addEventListener:()=>{}});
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
for(const q of reverseNumbers){assert(q.sourceGreek===q.prompt.match(/^What number is (.+?)\\? /)[1],'source expression '+q.id);assert(q.sourceGreek.normalize('NFC').toLowerCase().split(/\\s+/).every(w=>Object.hasOwn(cueMap,w)),'source cue '+q.id);}
console.log('PASS: 21 reverse number source pronunciation checks.');

// Display glosses must describe the newly accepted meanings while canonical inflection glosses stay stable.
const displayGlosses=JSON.parse(script.match(/const englishMeaningAlternatives=(\{[^\n]+\});/)[1]);
for(const [id,meaning] of Object.entries(displayGlosses)){assert(bank.some(q=>q.id===id),'display gloss item '+id);assert(meaning.length>0,'display gloss '+id);}
assert(displayGlosses['ind-noun-45-en']==='finger or toe','toe meaning');
assert(displayGlosses['ind-noun-42-en']==='tongue or language','language meaning');
assert(meanings['ind-noun-45-en'].english==='finger','canonical inflection gloss retained');
console.log('PASS: expanded meaning display and canonical gloss consistency');
