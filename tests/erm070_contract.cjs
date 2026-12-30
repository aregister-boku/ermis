// Offline contract tests. Run node tests/erm070_contract.cjs from repository root.
const fs=require('node:fs'), assert=require('node:assert/strict'), vm=require('node:vm');
for(const file of ['index.html','staging/independent/index.html']){
  const html=fs.readFileSync(file,'utf8');
  function part(start,end){
    const i=start.includes("7+ days")?html.lastIndexOf(start):html.indexOf(start),j=html.indexOf(end,i);
    assert(i>=0 && j>i,start);
    return html.slice(i,j);
  }
  const source=part('function metricDate(','const sectionBadgeFigures')+
    part('const MIN_RATE_SAMPLE','function answerBreakdown')+
    part('const fmt=(a,b)','const num=')+part('const full=e=>e.grade','const independent=')+
    'function cards(evidence){const d=evidence.delayed;return ['+
    part("metric('Remembered after 7+ days'","),metric('Questions remembered this week'") + "),"+part("metric('Questions remembered this week'","metric('Remembered on 3+ days'")+']}';
  const {cards,learningEvidence}=vm.runInNewContext(source+';({cards,learningEvidence})',{metric:(...args)=>args});
  const seedIDs=new Set(['a','b']),today=()=>'2026-12-29';
  const addDays=(date,n)=>new Date(Date.parse(date)+86400000*n).toISOString().slice(0,10);
  const [a,b]=[...seedIDs], day=n=>addDays(today(),-n);
  let seq=0;
  const e=(n,item=a,extra={})=>({id:String(++seq),item,date:day(n),
    time:day(n)+'T12:00:00Z',phase:'independent',grade:'correct',help:'',gap:99,...extra});
  function check(rows,total,hits,master=0,active=null){
    const m=learningEvidence(rows,seedIDs,today(),active);
    if(m.delayed.length!==total || m.weekRecalled.size!==hits || m.mastered.size!==master)
      throw Error(JSON.stringify(rows));
  }
  for(const n of [1,6]) check([e(n),e(0)],0,0);
  check([e(0)],0,0);
  check([e(8),e(2,a,{phase:'reinforcement'}),e(0)],0,0);
  check([e(7),e(0,a,{help:'hint'})],1,0);
  check([e(7),e(0,a,{help:'reveal',grade:'incorrect'})],1,0);
  check([e(7),e(0,a,{phase:'reinforcement'})],0,0);
  check([e(7),e(0,a,{phase:'checkpoint',session:'open'})],0,0,0,'open');
  check([e(7),e(0,a,{phase:'checkpoint'})],1,1);
  check([e(7),e(0),e(0)],0,0);
  check([e(7),e(0,a,{grade:'incorrect'}),e(0,a,{time:day(0)+'T14:00:00Z'})],1,0);
  check([e(7,a,{date:null}),e(0),e(-8),e(7,'gone'),e(0,'gone')],0,0);
  check([e(7),e(0,a,{help:null})],0,0);
  check([e(0),e(14),e(7)],2,1,1);

  const result=rows=>cards(learningEvidence(rows,seedIDs,today()));
  assert.equal(result([])[0][1],'Not yet checked');
  const [attempts,weekly]=result([e(14),e(7),e(0),e(7,b),e(0,b,{help:'hint'})]);
  assert.match(attempts[2],/^2 of 3 right without help/);
  assert.equal(weekly[1],1);
  assert.match(weekly[2],/^1 \/ 2 /);
  const legacy=vm.runInNewContext('(gap,help,current)=>'+part('delayed_recall:gap','});').split(':')[1]);
  assert.equal(legacy(1,'',{phase:'independent'}),true);
  assert.equal(legacy(7,'hint',{phase:'independent'}),false);
  assert.equal(legacy(7,'',{phase:'reinforcement'}),false);
  assert.match(html,/function capture\(event,p=\{\}\)\{\s*try\{\s*if\(read\(\)!=='yes'\)return;/);
  let consent=null, writes=0, flushes=0;
  const capture=vm.runInNewContext(part('function capture(event','function open()')+';capture',{
    read:()=>consent,schema:()=>({}),crypto:{randomUUID:()=> 'test'},getID:()=> 'test',
    env:'synthetic',version:'fixture',pending:()=>[],store:()=>writes++,
    render:()=>{},flush:()=>flushes++
  });
  for(const [choice,total] of [[null,0],['no',0],['yes',1],['no',1]]){
    consent=choice;
    capture('question_answered');
    assert.deepEqual([writes,flushes],[total,total]);
  }
  console.log(file,'PASS legacy flag, consent guard, dated histories, mastery and dashboard expressions');
}
