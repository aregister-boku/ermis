// Run node scripts/build-delivery.cjs from the repository root.
const fs=require('node:fs'), assert=require('node:assert/strict');
const read=p=>fs.readFileSync(p,'utf8').trim();
const rows=f=>read('docs/ERM-105_'+f+'.csv').split(/\r?\n/).slice(1);
const days=Array(21).fill(0),seen=new Set();
for(const line of rows('COMMITS')){
 const [day,sha]=line.split(',');
 assert.match(day,/^2026-12-(09|1\d|2\d)$/);
 assert.match(sha,/^[a-f0-9]{40}$/);
 seen.add(sha); days[Number(day.slice(-2))-9]++;
}
assert.equal(seen.size,372);assert.equal(days.reduce((a,b)=>a+b),372);
const info=new Map();
for(const line of rows('REWORK')){
 const [,id,category,title]=line.match(/^(\d+),(\w+),"(.*)",https:\/\/github.com\/aregister-boku\/ermis\/pull\/\1$/);
 info.set(id,{category,title:title.replaceAll('""','"')});
}
const report=read('docs/ERM-105_RELEASE_QUALITY.md');
const quality=new Map([...report.matchAll(/^\| \[#(\d+)\]\([^)]+\) \| (Released|Candidate|Unknown|Control) \| (.*) \|$/gm)].map(([,id,status,note])=>[id,{status,note:note.replace(/\[([^\]]+)\]\([^)]+\)/g,'$1')}]));
const prs=rows('PR_HISTORY').map(line=>{
 const [id,open,merge,seconds,version]=line.split(',');
 assert(info.has(id));assert.equal(Date.parse(merge)-Date.parse(open),Number(seconds)*1000);
 assert.match(merge,/^2026-12-(09|1\d|2\d)T/);
 assert.equal(quality.has(id),['Correction','Mixed'].includes(info.get(id).category));
 return {id:+id,day:+merge.slice(8,10),seconds:+seconds,version,...info.get(id),...quality.get(id)};
});
assert.equal(info.size,125);assert.equal(prs.length,125);assert.equal(new Set(prs.map(p=>p.id)).size,125);
assert.equal(prs.filter(p=>p.version).length,23);assert.equal(quality.size,26);
const paths=[...report.matchAll(/^\| \[#(\d+)\]\([^)]+\) \| \[#(\d+)\]\([^)]+\) \| [\d.]+ \| (\d+) \|$/gm)].map(m=>m.slice(1).map(Number));
assert.equal(paths.length,3);
const page=read('scripts/delivery.template.html').replace('/*DATA*/',()=>JSON.stringify({days,prs,paths}).replaceAll('<','\\u003c'));
assert(page.includes('"prs":['));
fs.mkdirSync('delivery',{recursive:true});
fs.writeFileSync('delivery/index.html',page+'\n');
