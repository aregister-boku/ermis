// Noun ending reference and diagnosis tests: actual question bank and feedback helpers.
const fs=require('node:fs'),assert=require('node:assert/strict');
const s=fs.readFileSync(require('node:path').join(__dirname,'../index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const ln=p=>s.split('\n').find(x=>x.trimStart().startsWith(p));
const pre=s.slice(0,s.indexOf(' let S,storageOK'));
const norm=ln('function normalize(s)').split('function hint()')[0];
const helpers=s.slice(s.indexOf('const nounEndingPatterns='),s.indexOf('function teachingFeedback(q,e)'));
const h=new Function(pre+'\n'+norm+'\n'+ln('const teachingExplanations=')+'\n'+helpers+'\nconst esc=s=>String(s).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;");return {seed,nounEndingPattern,nounPatternReference,nounPatternDiagnosis,directNounPattern,teachingExplanations}')();
const get=id=>h.seed.find(x=>x.id===id),e=(answer,grade='incorrect',help='')=>({answer,grade,help});
const q=get('l67-feminine-genitive-13'),note=h.nounPatternDiagnosis(q,e('της πορτες'));
assert(note.includes('correct article, της'));assert(note.includes('πόρτες is plural'));assert(note.includes('singular possessive form'));assert(!note.includes('accent'));assert(!note.includes('οι πόρτες'));
assert.equal(h.nounPatternDiagnosis(q,e('της πόρτας','correct')),'');assert.equal(h.nounPatternDiagnosis(q,e('','incorrect','reveal')),'');
assert(h.nounPatternDiagnosis(q,e('της πορτας','partial')).includes('form is right'));
assert(h.nounPatternDiagnosis(get('l67-feminine-plurals-6'),e('οι πόρτας')).includes('singular possessive form'));
assert(h.nounPatternDiagnosis(get('n01'),e('τα βιβλίο')).includes('original singular form'));
assert(h.nounPatternDiagnosis(get('n01'),e('βιβλία','partial')).includes('Include the article τα'));
const qs=h.seed.filter(h.directNounPattern);assert.equal(qs.length,62);
for(const q of qs){assert(h.nounEndingPattern(q),q.id);const ref=h.nounPatternReference(q,e(''));assert.equal((ref.match(/class="required-person"/g)||[]).length,1,q.id);assert(ref.includes(q.answers[0]),q.id);assert.equal(h.nounPatternReference(q,e(q.answers[0],'correct')),'');assert(h.nounPatternReference(q,e('','incorrect','reveal')).includes('Required pattern'));if(q.skill.includes('genitive'))assert(!h.teachingExplanations[q.id].rule);}
assert.equal(h.nounEndingPattern(get('l67-feminine-plurals-7'))[1],'εις');assert.equal(h.nounEndingPattern(get('hw-fpl-4'))[1],'αδες');assert.equal(h.nounEndingPattern(get('m04'))[1],'ουδες');

assert(h.nounPatternDiagnosis(q,e('της πορτας','partial')).includes('accent or diacritic'));
assert(h.nounPatternDiagnosis(q,e('οι πόρτας')).includes('Use the article της instead of οι'));
assert(h.nounPatternDiagnosis(q,e('οι πόρτας')).includes('The noun πόρτας is correct'));
console.log('PASS: 62 noun exercises; correct pattern, highlighted reference, article, accent and cross-form diagnosis; no reference on correct responses.');
