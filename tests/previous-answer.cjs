// Read-only previous-answer selection regression; production function extracted from index.html.
const fs=require('node:fs'),assert=require('node:assert/strict');
const s=fs.readFileSync(require('node:path').join(__dirname,'../index.html'),'utf8');
const body=s.slice(s.indexOf('function previousAnswerEntries('),s.indexOf('function previousAnswerButton('));
const entries=new Function(body+';return previousAnswerEntries')();
const a={id:'s',mode:'adaptive',events:['e1','e2','e3']},events=[{id:'e3',session:'s'},{id:'other',session:'other'},{id:'e1',session:'s'},{id:'e2',session:'s'}];
const before=JSON.stringify([a,events]);assert.equal(entries(a,false,events).map(x=>x.id).join(','),'e1,e2,e3');assert.equal(entries(a,true,events).map(x=>x.id).join(','),'e1,e2');assert.equal(entries({...a,mode:'checkpoint'},false,events).length,0);assert.equal(entries(null,false,events).length,0);assert.equal(entries({...a,events:['other','missing']},false,events).length,0);assert.equal(entries({...a,events:['e1']},true,events).length,0);assert.equal(JSON.stringify([a,events]),before);
console.log('PASS: previous-answer order, current graded item exclusion, checkpoint concealment, empty and foreign events, immutable session/history.');
