import assert from 'node:assert/strict';
import {scenario,evaluate,createSession,submit,advance,summary,revealHelp} from './meeting.mjs';
let count=0;
function test(label,fn){fn();count++;console.log("PASS",label);}
test("graph references and finite path",()=>{let node=scenario.start;const seen=new Set();while(node){assert(scenario.nodes[node]);assert(!seen.has(node));seen.add(node);node=scenario.nodes[node].next;}assert.equal(seen.size,4);});
test("greeting alternatives, casing and punctuation",()=>{for(const a of ["Γεια σου!","ΓΕΙΑ ΣΟΥ","Χαίρετε","Καλημέρα"])assert.equal(evaluate("greeting",a),"accepted");});
test("accent-only distinction",()=>{assert.equal(evaluate("greeting","Καλημερα"),"accent");assert.equal(evaluate("feeling","Καλα, ευχαριστω"),"accent");});
test("proper introduction pattern is not graded as name",()=>{for(const a of ["Με λένε Άννα","Με λένε Andrea","Το όνομά μου είναι Νίκος"])assert.equal(evaluate("name",a),"pattern");assert.equal(evaluate("name","Με λενε Αννα"),"pattern-accent");assert.equal(evaluate("name","Άννα"),"unsupported");});
test("unexpected alternatives stay unsupported",()=>{assert.equal(evaluate("feeling","Είμαι κουρασμένη"),"unsupported");assert.equal(evaluate("farewell","<script>"),"unsupported");assert.equal(evaluate("greeting",""),"empty");assert.equal(evaluate("greeting","α".repeat(161)),"empty");});
test("guided path, assistance and completion",()=>{let s=createSession();s=advance(submit(s,"Γεια σου"));s=advance(submit(s,"Με λένε Άννα"));s=revealHelp(s);s=advance(submit(s,"Καλά"));s=advance(submit(s,"Αντίο"));assert(s.finished);assert.deepEqual(summary(s),{completed:4,acceptedIndependent:2,pattern:1,assisted:1,unsupported:0,skipped:0});});
test("unsupported guided retry remains same node",()=>{let s=submit(createSession(),"μήλο");assert.equal(advance(s),s);s=revealHelp(s);s=advance(submit(s,"Γεια σου"));assert.equal(s.node,"name");assert.equal(summary(s).unsupported,1);assert.equal(summary(s).acceptedIndependent,0);});
test("independent mode does not reveal hints and advances unsupported",()=>{let s=createSession("independent");assert.equal(revealHelp(s),s);s=advance(submit(s,"μήλο"));assert.equal(s.node,"name");assert.equal(summary(s).unsupported,1);assert.equal(summary(s).acceptedIndependent,0);});
test("skip can recover all turns",()=>{let s=createSession();for(let i=0;i<4;i++)s=advance(s,{skip:true});assert(s.finished);assert.equal(summary(s).skipped,4);});
test("completed sessions are idempotent",()=>{let s=createSession();for(let i=0;i<4;i++)s=advance(s,{skip:true});assert.equal(submit(s,"Γεια"),s);assert.equal(advance(s),s);assert.equal(revealHelp(s),s);});
test("reject invalid modes",()=>assert.throws(()=>createSession("bad")));
console.log(count+" tests passed");
