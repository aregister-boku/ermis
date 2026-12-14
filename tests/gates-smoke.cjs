// Run with: node tests/gates-smoke.cjs
// Extract the actual single-file application functions; no browser or network required.
const fs=require('node:fs'), assert=require('node:assert/strict');
const html=fs.readFileSync(require('node:path').join(__dirname,'../index.html'),'utf8');

const script=html.split('<script>')[1].split('</script>')[0];new Function(script);
const prefix=script.slice(0,script.indexOf(' let S,storageOK'));
const line=(start)=>script.split('\n').find(x=>x.trimStart().startsWith(start));
const block=(from,to)=>script.slice(script.indexOf(from),script.indexOf(to,script.indexOf(from)));
const setup=prefix+'\n'+block(' function safeRecordId',' try{const raw=localStorage.getItem(KEY)')+line('function canonicalStorage(')+'\n'+line('const $=id')+'\n'+line('function normalize(s)')+'\n'+line('function classify(q,a)')+'\n'+block('function recentSets()','function start(fresh=')+'\n'+line('function validLesson(x)')+'\n';
const run=new Function('document',setup+`
let S=defaultState(),session=null,lessonFocus=[],previousQuestionSet=new Set();
const lessonFields=['id','date','title','topics','changes','review','privateNote'];
return {seed,S,validState,mergeRecords,mergedBackup,mergeExposure,mergeRecentSets,balancedItems,recentSets,rememberSet,conceptKey,eligibleForMode,classify,promptKey,rotationContext,variedReinforcement,setSession:s=>session=s,setPrevious:s=>previousQuestionSet=new Set(s)};
`);
let limit=20;const h=run({getElementById:id=>({value:String(limit)}),addEventListener:()=>{}});
const {seed,S}=h;assert.equal(seed.length,853);assert.equal(new Set(seed.map(x=>x.id)).size,853);
for(const q of seed)for(const a of q.answers)assert.equal(h.classify(q,a)[0],'correct',q.id+' '+a);
// Textbook p.45: explicitly guard required translations, not just whatever is in the bank.
for(const [id,required,variants] of [
  ['p45-51-vocab-3-en','mom',['mum','mother','the mother','the mom','the mum']],
  ['p45-51-vocab-4-en','and',['also','too']],
  ['p45-51-vocab-5-en','then',['at that time']]
]){
  const q=seed.find(x=>x.id===id);
  assert(q,id);
  assert.equal(q.answers[0],required,id+' textbook primary answer');
  for(const a of [required,...variants])assert.equal(h.classify(q,a)[0],'correct',id+' '+a);
}
console.log('PASS: all three required p.45 textbook translations and eight retained variants.');
// Source-fidelity exceptions: preserve IDs and accept gender/departure variants.
for(const [id,expected] of [
  ['hw-v-25-gr',['άλλος','άλλη','άλλο']],
  ['r05',['αντίο','γεια σου','γειά σου','γεια σας','γειά σας','χαίρετε','στο καλό']]
]){
  const q=seed.find(x=>x.id===id);
  assert(q,id);
  for(const a of expected)assert.equal(h.classify(q,a)[0],'correct',id+' '+a);
}
console.log('PASS: all three genders of other and textbook farewell alternatives.');
assert.equal(h.classify(seed.find(q=>q.id==='n01'),'τα βιβλια')[0],'partial');
assert.equal(h.classify(seed.find(q=>q.id==='n01'),'βιβλία')[0],'partial');
assert.equal(h.classify(seed.find(q=>q.id==='n01'),'wrong')[0],'incorrect');
let checks=0;for(const size of [5,10,20]){limit=size;S.recentQuestionSets=[];S.questionExposure={};for(let j=0;j<12;j++){const pool=seed.filter(q=>h.eligibleForMode(q,'adaptive'));const picked=h.balancedItems(pool,'adaptive');assert.equal(picked.length,size);assert(picked.every(q=>!q.preview));assert.equal(new Set(picked.map(h.promptKey)).size,size);const old=new Set(h.recentSets().flatMap(s=>s.ids));assert(picked.every(q=>!old.has(q.id)));h.rememberSet(picked,'adaptive');checks++}}
limit=20;S.recentQuestionSets=[];for(let j=0;j<8;j++){const pool=seed.filter(q=>h.eligibleForMode(q,'textbook7'));const picked=h.balancedItems(pool,'textbook7');assert(picked.every(q=>h.eligibleForMode(q,'textbook7')));assert.equal(new Set(picked.map(h.promptKey)).size,picked.length);const tier=h.rotationContext().tier;const fresh=new Set(pool.filter(q=>tier(q)===0).map(h.promptKey)).size;assert.equal(picked.filter(q=>tier(q)===0).length,Math.min(fresh,picked.length));h.rememberSet(picked,'textbook7');checks++}
S.recentQuestionSets=[];S.events=[];S.questionExposure={};const q=seed.find(q=>q.id==='n01');h.setSession({id:'test',mode:'adaptive',queue:[]});const alt=h.variedReinforcement(q);assert(alt&&alt.id!==q.id&&h.conceptKey(alt)===h.conceptKey(q));assert.notEqual(h.conceptKey(q),h.conceptKey(seed.find(q=>q.id==='n02')));
const e={id:'event-one',item:'n01',date:'2026-12-10',grade:'correct',time:'2026-12-10T12:00:00Z'};const local={version:1,bank:[],events:[e],sessions:[],lessons:[],recentQuestionSets:[],questionExposure:{n01:1}};const incoming={...local,events:[e],questionExposure:{n01:2},activePractice:{schema:1,session:{id:'unfinished',n:0,max:1,target:1,reinforcements:0,queue:[],events:[],start:Date.now(),mode:'adaptive'},current:{item:'n01',phase:'independent'},checked:false,help:'',draft:'test'}};assert(h.validState(local));assert(!h.validState({...local,events:[e,e]}));const merged=h.mergedBackup(local,incoming).result;assert.equal(merged.events.length,1);assert.equal(merged.activePractice.session.id,'unfinished');assert.equal(merged.questionExposure.n01,2);assert.equal(h.mergedBackup(merged,incoming).result.events.length,1);
console.log('PASS: '+seed.length+' item IDs; every accepted answer; grading sample; '+checks+' rotation sets; concept/scoping; backup merge and deduplication.');
