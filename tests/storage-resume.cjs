// Regression for issue #9; exercises production storage/session functions with an in-memory storage and minimal DOM.
const fs=require('node:fs'), assert=require('node:assert/strict');
const html=fs.readFileSync(require('node:path').join(__dirname,'../index.html'),'utf8');
const s=html.split('<script>')[1].split('</script>')[0], lines=s.split('\n');
const ln=p=>lines.find(x=>x.trimStart().startsWith(p));
const pre=s.slice(0,s.indexOf('const $=id'));
const block=[ln('const $=id'),ln('let session=null'),ln('function snapshotPractice('),ln('function persistPractice('),ln('function pausePracticeClock('),ln('function restorePractice('),ln('function next(')].join('\n');
const build=new Function('document','window','localStorage',pre+'\n'+block+`
let lessonFocus=[],previousQuestionSet=new Set();
function renderQuestion(){document.getElementById('answer').value=''}
function syncPracticeUI(){} function feedback(){} function checkpointFeedback(){}
function finish(){throw Error('unexpected finish')}
return {set:(a,b)=>{session=a;current=b;checked=true},advance:next,save:persistPractice,restore:restorePractice,state:()=>({session,current,checked,draft:$('answer').value,storageOK,storageProblem}),S:()=>S,events:()=>S.events};
`);
function storage(){let raw=null,writes=0;return {getItem:()=>raw,setItem:(k,v)=>{raw=v;writes++},raw:()=>JSON.parse(raw),writes:()=>writes}}
function tab(st){const els={},listeners={};const d={getElementById:k=>els[k]??={value:'',hidden:false,style:{},options:[{value:'adaptive'}],classList:{toggle(){}},querySelectorAll:()=>[]}};d.getElementById('answer');const t=build(d,{addEventListener:(k,cb)=>listeners[k]=cb},st);return {...t,els,listeners}}
function prepare(){const st=storage(),t=tab(st),[q1,q2,q3]=t.S().bank,e={id:'test-one',session:'test-session',item:q1.id,date:'2026-12-11',grade:'correct'};t.events().push(e);t.set({id:'test-session',n:1,max:3,target:3,reinforcements:0,mode:'adaptive',requestedLimit:5,queue:[{q:q2,phase:'independent'},{q:q3,phase:'independent'}],events:[e.id],start:Date.now()},{q:q1,phase:'independent'});t.els.answer.value='first';t.save();return {st,t,q1,q2}}
for(const mode of ['refresh','read-only tab','timestamp-only update','queued stale event']){
 const {st,t,q2}=prepare(),before=st.writes();
 if(mode==='read-only tab'){tab(st);assert.equal(st.writes(),before);t.listeners.storage({key:'athena-class-v1',newValue:st.getItem()});}
 if(mode==='timestamp-only update'){st.setItem('athena-class-v1',JSON.stringify({...st.raw(),savedAt:'2000-01-01T00:00:00Z'}));t.listeners.storage({key:'athena-class-v1',newValue:st.getItem()});}
 if(mode==='queued stale event'){t.listeners.storage({key:'athena-class-v1',newValue:'older notification'});}
 t.advance();t.els.answer.value='draft answer';t.save();assert.equal(t.state().storageOK,true,mode);
 const restored=tab(st);restored.restore();assert.equal(restored.state().current.q.id,q2.id,mode);assert.equal(restored.state().checked,false);assert.equal(restored.state().draft,'draft answer');assert.equal(restored.events().length,1);
}
for(const deliver of [false,true]){const {st,t}=prepare();const latest=st.raw();latest.events.push({id:'new-answer',session:'another-session',item:'v03',date:'2026-12-11',grade:'correct'});st.setItem('athena-class-v1',JSON.stringify(latest));if(deliver)t.listeners.storage({key:'athena-class-v1',newValue:st.getItem()});const before=st.getItem();t.advance();t.els.answer.value='unsaved';t.save();assert.equal(t.state().storageOK,false);assert.equal(st.getItem(),before);assert.equal(t.state().draft,'unsaved');}
console.log('PASS: four resume scenarios, two real-conflict guards; history and draft preserved in simulation.');
