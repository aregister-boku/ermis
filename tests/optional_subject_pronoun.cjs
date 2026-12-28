const fs=require('fs'),assert=require('assert/strict');
for(const file of ['index.html','staging/independent/index.html']){
 const html=fs.readFileSync(file,'utf8');
 const seed=JSON.parse(html.match(/const seed=(\[.*?\]);/s)[1]);
 const persons=JSON.parse(html.match(/const persons=(\[.*?\]);/s)[1]);
 const normal=html.slice(html.indexOf('function normalize('),html.indexOf('// ERM-100:'));
 const classifier=html.slice(html.indexOf('// ERM-100:'),html.indexOf('let submissionBusy='));
 const predicate=html.match(/function isConjugation\(q\)\{[^\n]+\}/)[0];
 const {classify,isConjugation,unaccent}=new Function('persons',normal+classifier+predicate+';return {classify,isConjugation,unaccent}')(persons);
 const rows=seed.filter(isConjugation),groups=persons.map(x=>x.split(' / '));
 const stats={bare:0,matching:0,mismatch:0,normalized:0,accent:0,extra:0,wrongForm:0,unrelated:0};
 if(file.startsWith('staging/')){
  const first=rows.filter(q=>q.person===0);
  assert.equal(first.length,18);
  for(const q of first){
   assert.match(q.prompt,/“I [^”]+”/);
   assert.doesNotMatch(q.prompt,/\p{Script=Greek}/u,q.id);
  }
  console.log("PASS 18 first-person prompts require recall");
 }
 assert.equal(rows.length,108);assert.equal(seed.length,517);
 function check(q,a,grade,error){const g=classify(q,a);assert.equal(g[0],grade,q.id+' '+a);if(error!==undefined)assert.equal(g[1],error,q.id+' '+a);}
 for(const q of rows){
  assert.ok(q.prompt.includes('subject pronoun optional'));
  for(const a of q.answers){
   check(q,a,'correct');stats.bare++;
   for(let i=0;i<groups.length;i++)for(const pro of groups[i]){
    if(i!==q.person){check(q,pro+' '+a,'incorrect','Subject pronoun');stats.mismatch++;continue;}
    check(q,pro+' '+a,'correct');stats.matching++;
    check(q,'  '+pro.toUpperCase()+'   '+a.toUpperCase()+'!  ','correct');stats.normalized++;
    check(q,unaccent(pro+' '+a),html.includes('function accentAssessment(')?'correct':'partial',html.includes('function accentAssessment(')?'':'Accent / diacritic');stats.accent++;
    check(q,pro+' '+pro+' '+a,'incorrect');check(q,pro+' '+a+' σήμερα','incorrect');stats.extra+=2;
    check(q,pro+' γατάκι','incorrect');stats.wrongForm++;
   }
  }
 }
 for(const q of seed.filter(q=>!isConjugation(q)))for(const a of q.answers){check(q,a,'correct');assert.equal(classify(q,'εγώ '+a)[0]==='correct',q.answers.some(v=>v.toLowerCase()==='εγώ '+a.toLowerCase()),q.id);stats.unrelated++;}
 console.log(file,stats);
}
