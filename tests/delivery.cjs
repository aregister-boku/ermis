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

const cutoff=fs.readFileSync('docs/RELEASE_STATUS.md','utf8').match(/Dashboard fallback through PR #(\d+)/)[1];
const latest=JSON.parse(source.match(/^const saved=(\[.*\]);$/m)[1])[0];
assert.equal(nodes.fresh.textContent,'Saved '+latest[2].slice(0,10)+' UTC snapshot through PR #'+cutoff);
for(const interval of ['3h 40m','1h 31m','4h 33m'])assert(nodes.paths.innerHTML.includes(interval));
const log=fs.readFileSync('delivery/register.html','utf8');
assert.match(log,/Not recorded/);assert.doesNotMatch(log,/<input|<textarea|localStorage.setItem/);
(async()=>{
 const row={number:150,title:'<test>',merged_at:new Date(Date.parse(latest[2])+1000).toISOString(),base:{ref:'main'}};
 ctx.fetch=async()=>({ok:true,json:async()=>[row,{...row,number:151,merged_at:null},{...row,number:152,base:{ref:'other'}}]});
 await nodes.refresh.onclick();
 assert.match(nodes.recent.innerHTML,/&lt;test&gt;/);assert.doesNotMatch(nodes.recent.innerHTML,/#151|#152/);
 ctx.fetch=async()=>({ok:true,json:async()=>[{...row,merged_at:'2026-12-31T01:00:00Z'}]});
 await nodes.refresh.onclick();assert(nodes.recent.innerHTML.includes('#'+cutoff+'<'));assert.equal(nodes.refresh.disabled,false);
 ctx.fetch=async()=>({ok:false});await nodes.refresh.onclick();assert.match(nodes.fresh.textContent,/unavailable/);
 console.log('PASS API filters, escaping, fallback, release times and public log');
})().catch(e=>{console.error(e);process.exitCode=1});
