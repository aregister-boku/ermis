// Offline release acceptance. Run with node tests/release-docs.cjs
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const read = file => fs.readFileSync(path.join(__dirname, '..', file), 'utf8');
const files = {
  home: 'index.html', talk: 'conversation/index.html',
  stage: 'staging/independent/index.html', stageTalk: 'staging/independent/conversation/index.html',
  register: 'docs/RELEASE_STATUS.md', study: 'docs/CASE_STUDY.md',
  scope: 'docs/PRD_BACKLOG_v1.20_SCOPE.md', readme: 'README.md',
  template: 'scripts/delivery.template.html', dashboard: 'delivery/index.html'
};
const current = Object.fromEntries(Object.entries(files).map(([k,file]) => [k,read(file)]));

function check(d) {
  function expect(k, fragment, area=d[k]) {
    assert(area.includes(fragment), files[k]+' must contain '+fragment);
  }
  function capture(k, re, area=d[k]) {
    const m = area.match(re);
    assert(m, files[k]+' missing release field '+re);
    return m.slice(1);
  }
  const [prod] = capture('home', /class="release-version">(v\d+\.\d+\.\d+) ·/);
  const [stage,base,n] = capture('stage', /class="release-version">((v\d+\.\d+\.\d+)-rc\.(\d+)) ·/);
  const register = d.register.split('\n## ')[0];
  const [prodTitle] = capture('home', /What’s new in v\d+\.\d+\.\d+ · ([^<]+)<\/summary>/);
  expect('home','What’s new in '+prod+' · '+prodTitle+'</summary>');
  const [title] = capture('stage', /What’s new in v[\d.]+-rc\.\d+ · ([^<]+)<\/summary>/);
  expect('stage','What’s new in '+stage+' · '+title+'</summary>');
  const baseline = 'Staging '+n+' · Production baseline '+prod;
  for (const k of ['stage','stageTalk']) {
    expect(k,'STAGING · '+base+' release candidate '+n+' · '+title+' ·');
    expect(k,baseline+'<');
  }
  expect('talk','Conversation preview · '+prod+' · No saved history');
  expect('talk','>'+prod+'</footer>');
  expect('stageTalk','>'+stage+' · Staging '+n+' · No saved history');
  expect('stageTalk','>'+stage+' · '+baseline+'</footer>');
  expect('register','](https://aregister-boku.github.io/ermis/) | '+prod+' · '+prodTitle+' ·',register);
  expect('register','](https://aregister-boku.github.io/ermis/staging/independent/) | Staging '+n+' / '+stage+' · '+title+' ·',register);
  expect('register','production baseline '+prod+'. |',register);
  expect('readme','(docs/RELEASE_STATUS.md)');
  for(const v of d.readme.match(/\bv\d+\.\d+\.\d+(?:-rc\.\d+)?\b/g)||[])
    assert([stage,prod].includes(v),'README.md stale version '+v);
  expect('scope','## Product requirements and remaining work · '+prod+' ·',d.scope.split('\n### ')[0]);
  expect('scope','[Current environments](RELEASE_STATUS.md)');
  const header = d.study.split('\n\n[Try')[0];
  expect('study','Production **'+prod+'**',header);
  // #167 dates the review instead of claiming that the old RC is still live.
  const [label,number] = capture('study', /\[(Live staging|Staging at the [A-Z][a-z]+ \d{1,2} review ·) rc\.(\d+)\]/,header);
  if(label==='Live staging') assert.equal(number,n,files.study+' live staging differs from Home');
  const [before,after] = d.template.trim().split('/*DATA*/');
  assert(after && d.dashboard.startsWith(before) && d.dashboard.trimEnd().endsWith(after),
    'Rebuild delivery/index.html with node scripts/build-delivery.cjs');
  expect('template',' · Production '+prod+' · <a href=');
  const [json] = capture('template', /^const saved=(\[.*\]);$/m);
  const rows = JSON.parse(json);
  assert.equal(new Set(rows.map(row=>row[0])).size,5,'Expected five distinct saved merges');
  assert(rows.length===5 && rows.every(([id,title,date],i)=>Number.isInteger(id) && title &&
    Number.isFinite(Date.parse(date)) && (!i || date<=rows[i-1][2])), 'Check saved merge order');
  const [through] = capture('register', /Dashboard fallback through PR #(\d+)/,register);
  assert.equal(rows[0][0],Number(through),'Dashboard fallback differs from release evidence');
  return {prod,stage,n};
}

const {prod,stage,n} = check(current);
function reject(k,from,to) {
  const changed = current[k].replace(from,to);
  assert.notEqual(changed,current[k], 'Update stale fixture for '+k);
  assert.throws(()=>check({...current,[k]:changed}),assert.AssertionError,k+' accepted stale evidence');
}
reject('register',stage,'v0.0.0-rc.0');
reject('stageTalk',stage,'v0.0.0-rc.0');
reject('home','What’s new in '+prod,'What’s new in v0.0.0');
reject('study',/\[(?:Live staging|Staging at the .*? review ·) rc\.\d+\]/,'[Live staging rc.'+(Number(n)+1)+']');
reject('study','Production **'+prod,'Production **v0.0.0');
reject('scope','remaining work · '+prod,'remaining work · v0.0.0');
reject('register',/Dashboard fallback through PR #\d+/,'Dashboard fallback through PR #0');
reject('dashboard',' · Production '+prod,' · Production v0.0.0');
console.log('PASS documentation freshness',prod,stage,'and eight drift examples');
