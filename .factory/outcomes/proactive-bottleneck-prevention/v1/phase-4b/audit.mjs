// Separate check of locked action codes, aggregate results and the two base proposals.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const read=p=>fs.readFileSync(p,'utf8').trim().split('\n');
function rows(p){
 const [header,...rest]=read(p),names=header.split(',');
 return rest.map(r=>Object.fromEntries(r.split(',').map((v,i)=>[names[i],isNaN(+v)?v:+v])));
}
const plans=rows('locked.csv'),observed=rows('outcomes.csv'),m=JSON.parse(fs.readFileSync('metrics.json'));
assert.equal(plans.length,observed.length);
const audit={};
for(let i=0;i<plans.length;i++){
 const p=plans[i],x=observed[i],k=p.variant;
 for(const id of ['seed','hour','variant'])assert.equal(p[id],x[id]);
 assert.equal(p.rule,+(p.occupied+p.due>20));
 const top=p.gain1>=p.gain2?1:2;
 if(p.gain1!==p.gain2&&p.positive)assert.equal(top,p.positive);
 assert.equal(p.positive>0,Math.max(p.gain1,p.gain2)>0);
 let a=p.positive;
 if(a && (p['harm'+a]>.1||p['win'+a]<.1))a=-1;
 assert.equal(a,p.ai);
 for(let j of [1,2]){
   assert.equal(x['strict'+j],+(x['gain'+j]>1e-6&&!x['care_later'+j]&&!x['downstream_later'+j]&&!x['later'+j]));
   if(!x['moved'+j])assert.equal(x['gain'+j],0);
 }
 const z=audit[k]??={n:0,equal_estimates:0,strict:0,policies:{}};
 z.n++;
 z.equal_estimates+=+(p.gain1===p.gain2);
 z.strict+=+(x.strict1||x.strict2);
 for(let j of ['rule','ai','positive']){
   let r=z.policies[j]??={net:0,proposed:0,urgent_cases:0,moved:0,strict:0,worse:0,later:0};
   let choice=p[j];
   if(choice<=0)continue;
   r.net+=x['gain'+choice];r.proposed++;r.urgent_cases+=+(x['urgent'+choice]>0);r.moved+=x['moved'+choice];r.strict+=x['strict'+choice];r.worse+=+(x['gain'+choice]<-1e-6);r.later+=x['later'+choice];
 }
}
for(let [k,z] of Object.entries(audit)){
 assert.equal(z.n,m[k].eligible);assert.equal(z.strict,m[k].strict_available);
 for(let [j,o] of Object.entries(z.policies))for(let [field,v] of Object.entries(o))assert(Math.abs(v-m[k].policies[j][field])<1e-6);
}
let details=[];
for(let shard of [4001,5001]){
 const r=read('reveal'+shard+'.ndjson');
 const b=read('blind'+shard+'.ndjson');
 assert.equal(r.length,b.length);
 for(let i=0;i<r.length;i++){
  const trial=JSON.parse(b[i]);
  if(trial.variant!=='base'||![4167,4815,4867,5880].includes(trial.n))continue;
  const {n,variant,rows,t,targets}=JSON.parse(r[i]);
  assert(n===trial.n&&variant===trial.variant&&t===trial.t);
  details.push({seed:n,t,features:trial.f,baseline_recovery_wait_hours:targets.map(j=>rows[j][1]-rows[j][0])});
 }
}
assert.equal(details.length,4);
console.log(JSON.stringify({audit,details},null,2));
