// Pool mesh technical gate: calibration only; not a visual or structural certification.
import {readFileSync} from 'node:fs';
function parseOBJ(s){
 const vs=[], groups={};let g=null;
 for(const raw of s.split(/\r?\n/)){const l=raw.trim();if(!l||l[0]==="#")continue;const [tag,...a]=l.split(/\s+/);if(tag==="v"){if(a.length!==3||a.some(x=>!Number.isFinite(Number(x))))throw Error("bad vertex");vs.push(a.map(Number));}
 else if(tag==="o"){g=a.join(" ");if(!g||Object.hasOwn(groups,g))throw Error("bad group");groups[g]=[];}
 else if(tag==="f"){if(!g||a.length!==3)throw Error("triangles and named objects required");const f=a.map(x=>Number(x.split("/")[0])-1);if(f.some(x=>!Number.isInteger(x)||x<0||x>=vs.length))throw Error("bad index");groups[g].push(f);}
 }
 return {vs,groups};
}
function evaluateOBJ(s,expected){
 try{
 const {vs,groups}=parseOBJ(s), checks={};const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const dot=(a,b)=>a.reduce((sum,v,i)=>sum+v*b[i],0), sub=(a,b)=>a.map((x,i)=>x-b[i]);
 checks.named_solids=Object.keys(groups).sort().join("|")===Object.keys(expected).sort().join("|");
 const details={};
 for(const [name,fs] of Object.entries(groups)){
 const edges={},ids=[...new Set(fs.flat())];let vol=0,degenerate=0;
 for(const f of fs){const [a,b,c]=f.map(i=>vs[i]);const n=cross(sub(b,a),sub(c,a));if(dot(n,n)<1e-16)degenerate++;vol+=dot(a,cross(b,c))/6;
 for(let i=0;i<3;i++){const p=f[i],q=f[(i+1)%3];const k=[Math.min(p,q),Math.max(p,q)].join(":");const e=edges[k]??[0,0];e[0]++;e[1]+=p<q?1:-1;edges[k]=e;}}
 const bounds=[0,1,2].map(i=>[Math.min(...ids.map(j=>vs[j][i])),Math.max(...ids.map(j=>vs[j][i]))]);
 const adjacency=new Map(ids.map(i=>[i,new Set()]));for(const [a,b,c] of fs){adjacency.get(a).add(b).add(c);adjacency.get(b).add(a).add(c);adjacency.get(c).add(a).add(b);}
 const visited=new Set(),stack=ids.length?[ids[0]]:[];while(stack.length){const v=stack.pop();if(visited.has(v))continue;visited.add(v);for(const n of adjacency.get(v))stack.push(n);}
 const exp=expected[name];
 details[name]={faces:fs.length,volume:+vol.toFixed(8),closed:fs.length>0&&Object.values(edges).every(e=>e[0]===2),consistent:fs.length>0&&Object.values(edges).every(e=>e[1]===0),connected:ids.length>0&&visited.size===ids.length,nondegenerate:degenerate===0,positive:vol>0,bounds_match:!!exp&&bounds.every((b,i)=>b.every((v,j)=>Math.abs(v-exp.bounds[i][j])<=.005)),volume_match:!!exp&&Math.abs(vol-exp.volume)<=Math.max(.002,exp.volume*.005)};
 }
 for(const k of ["closed","consistent","connected","nondegenerate","positive","bounds_match","volume_match"])checks[k]=Object.keys(details).length>0&&Object.values(details).every(x=>x[k]);
 return {pass:Object.values(checks).every(Boolean),checks,details};
 }catch(e){return {pass:false,error:String(e.message),checks:{parse:false}};}
}
const expected={
  "pool_basin_floor": {
    "bounds": [
      [
        -9.6,
        11.6
      ],
      [
        -1.28,
        -1.06
      ],
      [
        8.8,
        12.5
      ]
    ],
    "volume": 17.2568
  },
  "pool_basin_wall": {
    "bounds": [
      [
        -9.6,
        11.6
      ],
      [
        -1.06,
        0.32
      ],
      [
        8.8,
        12.5
      ]
    ],
    "volume": 14.852112
  },
  "pool_entry_step_0": {
    "bounds": [
      [
        -9.38,
        -9.02
      ],
      [
        -1.06,
        0.09
      ],
      [
        9.02,
        12.28
      ]
    ],
    "volume": 1.34964
  },
  "pool_entry_step_1": {
    "bounds": [
      [
        -9.020000000000001,
        -8.66
      ],
      [
        -1.06,
        -0.14
      ],
      [
        9.02,
        12.28
      ]
    ],
    "volume": 1.079712
  },
  "pool_entry_step_2": {
    "bounds": [
      [
        -8.66,
        -8.299999999999999
      ],
      [
        -1.06,
        -0.37
      ],
      [
        9.02,
        12.28
      ]
    ],
    "volume": 0.809784
  },
  "pool_entry_step_3": {
    "bounds": [
      [
        -8.3,
        -7.9399999999999995
      ],
      [
        -1.06,
        -0.6000000000000001
      ],
      [
        9.02,
        12.28
      ]
    ],
    "volume": 0.5398559999999998
  },
  "pool_entry_step_4": {
    "bounds": [
      [
        -7.940000000000001,
        -7.58
      ],
      [
        -1.06,
        -0.8300000000000001
      ],
      [
        9.02,
        12.28
      ]
    ],
    "volume": 0.26992799999999983
  }
};
const obj=readFileSync(new URL('../models/architecture/r02b-basin-subset.obj',import.meta.url),'utf8');
const lines=obj.split("\n");const fi=lines.findIndex(x=>x.startsWith("f "));
const variants=[["archived-intact",true,obj],["missing-face",false,lines.filter((_,i)=>i!==fi).join("\n")],["reversed-face",false,lines.map((l,i)=>i===fi?"f "+l.slice(2).split(" ").reverse().join(" "):l).join("\n")],["duplicated-face",false,lines.map((l,i)=>i===fi?l+"\n"+l:l).join("\n")],["degenerate-face",false,lines.map((l,i)=>i===fi?l.replace(/^f (\d+) (\d+) (\d+)$/,"f $1 $1 $3"):l).join("\n")],["shifted-vertex",false,obj.replace(/^v ([^ ]+) ([^ ]+) ([^\n]+)/m,(_,x,y,z)=>"v "+(+x+.4)+" "+y+" "+z)],["missing-step",false,obj.replace(/\no pool_entry_step_4[\s\S]*$/,"\n")],["invalid-index",false,lines.map((l,i)=>i===fi?"f 999999 2 3":l).join("\n")],["nonfinite-coordinate",false,obj.replace(/^v [^ ]+/m,"v NaN")],["global-scale-error",false,obj.replace(/^v (.*)$/gm,(_,rest)=>"v "+rest.trim().split(/\s+/).map(v=>+v*1.1).join(" "))]];
const results=variants.map(([id,expected_pass,source])=>{const r=evaluateOBJ(source,expected);return {id,expected_pass,observed_pass:r.pass,test_pass:r.pass===expected_pass,failed_checks:Object.entries(r.checks).filter(x=>!x[1]).map(x=>x[0]),...(r.error?{error:r.error}:{})};});
const report={scope:"sacrificial archived geometry and injected defects; not a model trial",source:"models/architecture/r02b-basin-subset.obj",cases:results,passed:results.filter(x=>x.test_pass).length,total:results.length,original_details:evaluateOBJ(obj,expected).details};
console.log(JSON.stringify(report,null,2));if(report.passed!==report.total)process.exitCode=1;
export {evaluateOBJ};
