// Run node tests/delivery.cjs after rebuilding the snapshot.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync('delivery/index.html','utf8').split('<script>')[1].split('</script>')[0];
const nodes={},document={getElementById:id=>nodes[id]??={value:'',focus(){},scrollIntoView(){}},querySelectorAll:()=>[],addEventListener:(_,fn)=>document.click=key=>fn({target:{closest:()=>({dataset:{key}})}})};
const el=document.getElementById;
el('period').value='9,29';el('measure').value='PR merges';
const ctx={document,AbortSignal};vm.runInNewContext(source,ctx);
for(const v of ['372','125','23','3m 46s'])assert(nodes.stats.innerHTML.includes('<b>'+v+'</b>'));
assert.match(nodes.share.textContent,/16.0%.*20.8%/);
for(const [k,n] of Object.entries({'category:Correction':20,'status:Released':3,'status:Unknown':12,'status:Candidate':8,'day:17':19})){
 document.click(k);assert(nodes.count.textContent.endsWith('· '+n+' of 125 PRs'));
}
nodes.clear.onclick();nodes.next.onclick();assert.equal(nodes.page.textContent,'Page 2 of 13');
nodes.search.value='#137';nodes.search.oninput();assert.match(nodes.body.innerHTML,/early exit/i);
nodes.search.value='unmatched-keyword';nodes.search.oninput();assert.equal(nodes.page.textContent,'No matches');
let total=0;
for(const range of ['9,15','16,22','23,29']){
 nodes.period.value=range;nodes.period.onchange();total+=parseInt(nodes.count.textContent);
}
assert.equal(total,125);
nodes.period.value='9,29';nodes.measure.value='Commits';nodes.measure.onchange();
assert.match(nodes.chart.innerHTML,/Dec 17, 105 Commits/);
console.log('PASS totals, periods, daily counts, evidence, search and paging');

assert.match(nodes.fresh.textContent,/144/);
nodes.f0.value='5';nodes.f1.value='4';nodes.f2.value='100';nodes.f3.value='20';nodes.f4.value='12.50';
nodes.f5.value='5';nodes.f6.value='4';nodes.f7.value='10';nodes.f8.value='7';nodes.f8.oninput();
assert.match(nodes.effort.textContent,/80.0%.*20.0%.*\$2.50/);
assert.match(nodes.outcome.textContent,/80.0%.*70.0%/);
nodes.f8.value='11';nodes.f8.oninput();assert.match(nodes.outcome.textContent,/Check inputs/);
nodes.erase.onclick();assert.match(nodes.outcome.textContent,/Awaiting counts/);
(async()=>{
 const row={number:150,title:'<test>',merged_at:'2026-12-31T01:00:00Z',base:{ref:'main'}};
 ctx.fetch=async()=>({ok:true,json:async()=>[row,{...row,number:151,merged_at:null},{...row,number:152,base:{ref:'other'}}]});
 await nodes.refresh.onclick();
 assert.match(nodes.recent.innerHTML,/&lt;test&gt;/);assert.doesNotMatch(nodes.recent.innerHTML,/#151|#152/);
 ctx.fetch=async()=>({ok:false});await nodes.refresh.onclick();assert.match(nodes.fresh.textContent,/unavailable/);
 console.log('PASS API filters, escaping, fallback, economics and benefits');
})().catch(e=>{console.error(e);process.exitCode=1});
