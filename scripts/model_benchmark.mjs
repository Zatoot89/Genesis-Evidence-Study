// Schedule the crossed model x Genesis benchmark and summarize terminal run records.
import {readFileSync} from 'node:fs';
const TASKS=["branched-animal","quadruped-walk","seeded-layout","interactive-lesson","architecture-pool-light"];
function makeSchedule(seed,taskIds, repetitions=3){
 if(!Number.isInteger(seed)||seed<1||seed>4294967295)throw Error("seed must be a nonzero uint32");
 let state=seed>>>0;
 function random(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296;}
 function shuffle(a){a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
 if(!Array.isArray(taskIds)||!taskIds.length||new Set(taskIds).size!==taskIds.length||!Number.isInteger(repetitions)||repetitions<1)throw Error("invalid task design");
 const blocks=shuffle(taskIds.flatMap(task_id=>Array.from({length:repetitions},(_,i)=>({task_id,repetition:i+1}))));
 let order=0;return blocks.flatMap(block=>shuffle([{model_slot:"A",genesis:false},{model_slot:"A",genesis:true},{model_slot:"B",genesis:false},{model_slot:"B",genesis:true}]).map(arm=>({run_id:"R"+String(++order).padStart(3,"0"),execution_order:order,...block,...arm})));
}
function analyzeSchedule(schedule,records){
 const ids=new Set(schedule.map(r=>r.run_id));if(ids.size!==schedule.length)throw Error("duplicate scheduled ID");
 const rows=new Map();const statuses=new Set(["completed","timeout","budget_exhausted","tool_failure","incomplete"]);
 for(const r of records){
 if(!ids.has(r.run_id)||rows.has(r.run_id))throw Error("unexpected or duplicate run ID: "+r.run_id);
 if(!statuses.has(r.status))throw Error("invalid status: "+r.status);
 for(const stage of ["first","final"]){const v=r[stage];if(v!=null&&(!v||typeof v.technical_pass!=="boolean"||typeof v.review_pass!=="boolean"||typeof v.artifact_sha256!=="string"||!/^[a-f0-9]{64}$/.test(v.artifact_sha256)))throw Error("invalid "+stage+" evidence: "+r.run_id);}
 rows.set(r.run_id,r);
 }
 const accepted=(r,stage)=>!!(r?.[stage]?.technical_pass&&r?.[stage]?.review_pass);
 function cell(set){return {scheduled:set.length,terminal:set.filter(s=>rows.has(s.run_id)).length,missing:set.filter(s=>!rows.has(s.run_id)).length,first_pass:set.filter(s=>accepted(rows.get(s.run_id),"first")).length,final_pass:set.filter(s=>accepted(rows.get(s.run_id),"final")).length,terminal_failures:set.filter(s=>rows.has(s.run_id)&&!accepted(rows.get(s.run_id),"final")).length};}
 function summarize(set){const cells={};for(const model of ["A","B"])for(const g of [false,true])cells[model+(g?"_genesis":"_control")]=cell(set.filter(s=>s.model_slot===model&&s.genesis===g));
 const complete=Object.values(cells).every(c=>c.scheduled>0&&c.missing===0);
 function delta(model,stage){const a=cells[model+"_genesis"],b=cells[model+"_control"];return a[stage]/a.scheduled-b[stage]/b.scheduled;}
 return {cells,complete,first_pass_delta:complete?{A:delta("A","first_pass"),B:delta("B","first_pass"),interaction_B_minus_A:delta("B","first_pass")-delta("A","first_pass")}:null,final_pass_delta:complete?{A:delta("A","final_pass"),B:delta("B","final_pass"),interaction_B_minus_A:delta("B","final_pass")-delta("A","final_pass")}:null};}
 return {scope:"descriptive, conditional on frozen fixtures; no statistical generalization",scheduled:schedule.length,terminal:rows.size,missing:schedule.length-rows.size,overall:summarize(schedule),by_task:Object.fromEntries([...new Set(schedule.map(s=>s.task_id))].map(t=>[t,summarize(schedule.filter(s=>s.task_id===t))]))};
}
function selfTest(taskIds){
 const s=makeSchedule(20261207,taskIds);const sha="a".repeat(64);const yes={technical_pass:true,review_pass:true,artifact_sha256:sha};const no={technical_pass:true,review_pass:false,artifact_sha256:sha};
 const synthetic=s.map(r=>({run_id:r.run_id,status:r.genesis?"completed":"timeout",first:r.genesis?yes:null,final:r.genesis?yes:null}));
 const report=analyzeSchedule(s,synthetic);const partial=analyzeSchedule(s,synthetic.slice(1));const throws=f=>{try{f();return false}catch(e){return true}};
 const test=[
 ["60-run schedule",s.length===60],
 ["15 blocks of four arms",new Set(s.map(x=>x.task_id+":"+x.repetition)).size===15&&s.every(x=>s.filter(y=>y.task_id===x.task_id&&y.repetition===x.repetition).length===4)],
 ["balanced cells",Object.values(report.overall.cells).every(x=>x.scheduled===15)],
 ["deterministic seed",JSON.stringify(s)===JSON.stringify(makeSchedule(20261207,taskIds))],
 ["different seed changes schedule",JSON.stringify(s)!==JSON.stringify(makeSchedule(20261208,taskIds))],
 ["timeout counts as failure",report.overall.cells.A_control.terminal_failures===15],
 ["missing row remains pending",partial.missing===1&&partial.overall.first_pass_delta===null],
 ["reject duplicate row",throws(()=>analyzeSchedule(s,[synthetic[0],synthetic[0]]))],
 ["reject unknown ID",throws(()=>analyzeSchedule(s,[{...synthetic[0],run_id:"unknown"}]))],
 ["reject invalid artifact evidence",throws(()=>analyzeSchedule(s,[{...synthetic[0],first:{...yes,artifact_sha256:"fake"}}]))],
 ["review rejection blocks acceptance",analyzeSchedule(s,[{...synthetic[0],first:no,final:no}]).overall.cells[s[0].model_slot+(s[0].genesis?"_genesis":"_control")].first_pass===0],
 ["retain valid first snapshot despite later timeout",analyzeSchedule(s,[{...synthetic[0],status:"timeout",first:yes,final:null}]).overall.cells[s[0].model_slot+(s[0].genesis?"_genesis":"_control")].first_pass===1],
 ["synthetic delta arithmetic",report.overall.first_pass_delta.A===1&&report.overall.first_pass_delta.B===1&&report.overall.first_pass_delta.interaction_B_minus_A===0],
 ["no records means no effect estimate",analyzeSchedule(s,[]).overall.first_pass_delta===null]
 ];
 return {scope:"synthetic software tests only; not AI-agent observations",planned_runs:s.length,checks:test.map(([name,pass])=>({name,pass})),passed:test.filter(t=>t[1]).length,total:test.length,actual_model_trials:0};
}
const [cmd,arg1,arg2]=process.argv.slice(2);
let output;if(cmd==="schedule")output=makeSchedule(Number(arg1),TASKS);else if(cmd==="analyze")output=analyzeSchedule(JSON.parse(readFileSync(arg1,'utf8')),JSON.parse(readFileSync(arg2,'utf8')));else if(cmd==="self-test"){output=selfTest(TASKS);if(output.passed!==output.total)process.exitCode=1;}else{console.error("Usage: node scripts/model_benchmark.mjs schedule SEED | analyze schedule.json records.json | self-test");process.exit(2);}console.log(JSON.stringify(output,null,2));
