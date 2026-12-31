
const phases=['planning','implementation','review','rework'];
const C={name:'Requirement and scope',start:'Started UTC',decision:['In progress','Accepted','Abandoned'],end:'Decision UTC',first:['Unknown','Accepted first pass','Revision required'],planning:'Planning min',implementation:'Implementation min',review:'Review min',rework:'Correction and retest min',cost:'AI cost USD',release:'Released version',published:'Published UTC',evidence:'PR and acceptance evidence'};
const D={name:'Symptom and impact',change:['Unlinked','C1','C2','C3','C4','C5'],severity:['Untriaged','S1 Critical','S2 Major','S3 Moderate','S4 Minor'],env:['Unknown','Production','Staging','Local'],source:['Unknown','Automated','Owner','Instructor','Learner','Audit'],release:'Affected version',detected:'Detected UTC',state:['Reported','Confirmed','Fixed','Verified','Duplicate','Dismissed'],evidence:'Reproduction and evidence',fix:'Fix PR or commit',verified:'Verified UTC',guard:'Preventive test or duplicate ID'};
const dates=['start','end','published','detected','verified'],nums=[...phases,'cost'];
function blank(schema){return Object.fromEntries(Object.entries(schema).map(([k,v])=>[k,Array.isArray(v)?v[0]:'']))}
function fresh(){return {version:1,changes:Array.from({length:5},()=>blank(C)),defects:[]}}
function validate(s){
 if(Object.keys(s).length!==3||s.version!==1||!Array.isArray(s.changes)||s.changes.length!==5||!Array.isArray(s.defects)||s.defects.length>1000)throw Error('Invalid register format');
 for(const [rows,schema] of [[s.changes,C],[s.defects,D]])rows.forEach((r,i)=>{
 const fail=x=>{throw Error((schema===C?'C':'D')+(i+1)+' · '+x)};
 if(Object.keys(r).length!==Object.keys(schema).length)fail('Unexpected fields');
 for(const [k,v] of Object.entries(schema)){
 const x=r[k];
 if(typeof x!=='string'||x.length>2000||(Array.isArray(v)&&!v.includes(x)))fail('Invalid '+k);
 if(x&&nums.includes(k)&&(!/^\d+(\.\d+)?$/.test(x)||!Number.isFinite(+x)))fail('Invalid '+k);
 if(x&&dates.includes(k)&&(!/^\d{4}-\d\d-\d\dT\d\d:\d\d$/.test(x)||!Number.isFinite(Date.parse(x+'Z'))||new Date(x+'Z').toISOString().slice(0,16)!==x))fail('Invalid UTC date');
 }
 if(schema===C){
 if(!r.name.trim()&&JSON.stringify({...blank(C),...r})!==JSON.stringify(blank(C)))fail('Add requirement');
 if(r.name.trim()&&!r.start)fail('Add start time');
 if(r.start&&i&&(!rows[i-1].start||rows[i-1].start>r.start))fail('Use consecutive start order');
 if((r.decision==='In progress')!==!r.end||r.end&&r.end<r.start)fail('Check decision and start times');
 if(r.published&&(!r.release.trim()||r.published<r.start))fail('Check release version and time');
 }else{
 if(!r.name.trim()||!r.detected)fail('Add symptom and detection time');
 if((r.state==='Verified')!==!!r.verified||r.verified&&r.verified<r.detected)fail('Check verification time and status');
 if(r.state==='Verified'&&(!r.fix.trim()||!r.evidence.trim()))fail('Add fix and verification evidence');
 }
 });
 return s;
}
const median=a=>{a.sort((x,y)=>x-y);return a.length?((a[Math.floor((a.length-1)/2)]+a[Math.floor(a.length/2)])/2).toFixed(1):'Pending'};
const sum=a=>a.reduce((x,y)=>x+y,0);
const ratio=(a,b)=>b?a+' / '+b+' · '+(100*a/b).toFixed(1)+'%':'Pending';
const stamp=x=>Date.parse(x+'Z');
function metrics(s,now=Date.now()){
 const active=s.changes.filter(r=>r.start),accepted=active.filter(r=>r.decision==='Accepted'),complete=r=>phases.every(k=>r[k]!==''),minutes=r=>sum(phases.map(k=>+r[k]));
 const full=accepted.filter(complete),known=active.filter(r=>r.first!=='Unknown'),cost=active.filter(r=>r.cost!==''),abandoned=active.filter(r=>r.decision==='Abandoned');
 const prod=s.defects.filter(d=>d.env==='Production'&&['Confirmed','Fixed','Verified'].includes(d.state));
 const releases=new Map();
 for(const r of active)if(r.published){
 const t=stamp(r.published),end=t+14*86400000;
 if(releases.has(r.release)&&releases.get(r.release).t!==t)throw Error('Conflicting publication times for one version');
 releases.set(r.release,{t,count:now<end?'Pending':prod.filter(d=>d.release===r.release&&stamp(d.detected)>=t&&stamp(d.detected)<end).length});
 }
 return [['Requirements started',active.length+' / 5'],['Accepted',accepted.length+' / 5'],['First pass',ratio(known.filter(r=>r.first==='Accepted first pass').length,known.length)],['Median active minutes',median(full.map(minutes))+' · '+full.length+' complete'],['Rework minutes',ratio(sum(full.map(r=>+r.rework)),sum(full.map(minutes)))],['Median cycle hours',median(accepted.map(r=>(stamp(r.end)-stamp(r.start))/3600000))],['AI spend · all started',cost.length?'$'+sum(cost.map(r=>+r.cost)).toFixed(2)+' · '+cost.length+'/'+active.length+' known':'Pending'],['Abandoned minutes',abandoned.some(r=>!complete(r))?'Incomplete':sum(abandoned.map(minutes))],['Confirmed production defects',s.defects.some(d=>d.name.trim())?prod.length:'Not recorded'],['Median recovery hours',median(prod.filter(d=>d.verified).map(d=>(stamp(d.verified)-stamp(d.detected))/3600000))],...Array.from(releases,([v,r])=>[v+' · 14-day defects',s.defects.some(d=>d.name.trim())?r.count:'Not recorded'])];
}
module.exports={fresh,metrics,validate,defect:blank(D)};
