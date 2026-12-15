// Node 24. Read the exact archived TypeScript source next to this script.
import fs from 'node:fs';
import {stripTypeScriptTypes} from 'node:module';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
const src=fs.readFileSync('hospital-sim.ts','utf8');
assert.equal(createHash('sha1').update('blob '+Buffer.byteLength(src)+'\0').update(src).digest('hex'),'549b22eff807287ce31936f09c68e899b693018d');
const code=stripTypeScriptTypes(src).replaceAll('export ','')
 .replace('const SEED = "srs-hospital-operating-twin-v1";','let SEED;')
 .replace('function calendarWindow(calendar','function calendarWindow(calendar')
 .replace('if (calendar === "office")','if (calendar === "late") return {open:8,close:20}; if (calendar === "office")')
 .replaceAll('? 12 : 0','? (stage.id==="care"?priority:12) : 0')
 .replace('const stageResults = Object.fromEntries','return {episodes,records}; const stageResults = Object.fromEntries');
assert(code.includes('let SEED;') && code.includes('return {episodes,records};') && code.match(/\?priority:12/g).length===2);
const trace=new Function(code+`
let priority;return function(n,variant) {
  priority=variant==="p6"?6:12;
  SEED="srs-hospital-operating-twin-v1-flow4b-"+n;
  STAGE_CONFIGS.at(-1).calendar=variant==="late"?"late":"office";
  const {episodes,records}=simulateHospital(LEVER_SEQUENCE);
  return {episodes,records,clock:STAGE_CONFIGS.at(-1).calendar,nextOpen,addWorkingHours};
}`)();
const [mode,lo,hi]=process.argv.slice(2),eps=1e-6;
assert(['train','blind','reveal'].includes(mode));
if(mode==='reveal')assert(fs.existsSync('locked.csv'));
assert(mode==='train'? +hi<=4000 : +lo>4000);
const output=fs.openSync(mode+lo+'.ndjson','w');
function emit(x){fs.writeSync(output,JSON.stringify(x)+'\n')}
const sum=a=>a.reduce((s,x)=>s+x,0);
const sorted=a=>[...a].sort((x,y)=>x.episodeId-y.episodeId);
function windowOf(c,d,ep){
 const byReady=[...c].sort((a,b)=>a.readyTime-b.readyTime||a.episodeId-b.episodeId);
 const inside=(x,t)=>x.startTime<=t&&x.finishTime>t;
 const pending=(x,t)=>x.readyTime<=t&&x.startTime>t;
 const urgent=x=>+(ep[x.episodeId].priorityBand==='urgent');
 const medical=x=>+(ep[x.episodeId].cohort==='medical');
 // Every care arrival is known >=3h before it is due. No selection on later waits.
 for(let i=0;i<byReady.length;i++){
   let z=byReady[i],t=Math.ceil(z.readyTime)-1;
   if(t<24||t>696||z.readyTime-t<.25||i&&byReady[i-1].readyTime>t||!(byReady[i+1]?.readyTime<=t+1))continue;
   if(c.some(x=>pending(x,t)))continue;
   let ages=c.filter(x=>inside(x,t)).map(x=>t-x.startTime).sort((a,b)=>b-a);
   if(ages.length<17||ages.length>19)continue;
   let due=byReady.filter(x=>x.readyTime>t&&x.readyTime<=t+1);
   for(let x of due)assert(x.readyTime-(medical(x)?10:3)<=t);
   let f={hour:t%24,occ:ages.length,arrivals:due.length,urgent:sum(due.map(urgent)),medical:sum(due.map(medical)),half:due.filter(x=>x.readyTime<=t+.5).length,
      busyDown:d.filter(x=>inside(x,t)).length,waitingDown:d.filter(x=>pending(x,t)).length};
   for(let dt of [.5,1]){f['occ'+dt]=c.filter(x=>inside(x,t-dt)).length;f['queue'+dt]=c.filter(x=>pending(x,t-dt)).length}
   for(let j of [12,18,22,23,24,25,26])f['over'+j]=ages.filter(a=>a>=j).length;
   for(let j=0;j<4;j++)f['age'+j]=ages[j];
   for(let j=0;j<2;j++){let x=due[j];f['eta'+j]=x.readyTime-t;f['urgent'+j]=urgent(x);f['medical'+j]=medical(x)}
   return {t,f,targets:due.slice(0,2).map(x=>x.episodeId)};
 }
}
function trainingLabel(e,c,d,q,order,k){
 const target=c[k],when=target.readyTime,baseline=c.map(x=>x.startTime);
 const live=c.filter(x=>x.startTime<=when&&x.finishTime>when);
 if(target.startTime<=when+eps||live.length>=20)return [0,0,0];
 const starts=baseline.slice(),ends=live.map(x=>x.finishTime);
 starts[k]=when;ends.push(when+target.finishTime-target.startTime);
 for(let i of order){
   if(i===k||c[i].startTime<=when)continue;
   let earliest=Math.min(...ends),s=c[i].startTime;
   if(ends.length===20){s=Math.max(earliest,s);ends.splice(ends.indexOf(earliest),1)}
   starts[i]=s;ends.push(s+c[i].finishTime-c[i].startTime);
 }
 let ready=c.map((x,i)=>starts[i]+(x.finishTime-x.startTime)+6);
 const pr=ready.map((r,i)=>r-(e[i].priorityBand==='urgent'?12:0));
 const seq=ready.map((_,i)=>i).sort((i,j)=>pr[i]-pr[j]||ready[i]-ready[j]||i-j);
 const slots=[0,0,0,0];let gain=0,bad=false;
 for(let i of seq){
   let j=slots.indexOf(Math.min(...slots)),s=q.nextOpen(Math.max(slots[j],ready[i]),q.clock);
   let work=1.4*(.82+e[i].complexityFactor*.18)+(d[i].exception?3.6:0);
   let end=q.addWorkingHours(s,work,q.clock);slots[j]=end;
   let rc=starts[i]-baseline[i],dw=(s-ready[i])-(d[i].startTime-c[i].finishTime-6);
   gain-=rc+dw;
   if(rc>eps||dw>eps||end>d[i].finishTime+eps)bad=true;
 }
 return [gain,+(gain>eps&&!bad),+bad];
}
for(let n=+lo;n<=+hi;n++){
 for(let variant of mode==='train'?['base']:['base','late','p6']){
   let q=trace(n,variant),e=q.episodes,c=sorted(q.records.care),d=sorted(q.records.longitudinal),w=windowOf(c,d,e);
   if(!w)continue;
   let {t,f,targets}=w;
   const item={n,variant,t,f};
   if(mode==='blind'){emit(item);continue}
   const order=q.records.care.map(x=>x.episodeId).sort((a,b)=>c[a].startTime-c[b].startTime);
   const y=+(c.filter(x=>x.readyTime<=t+1&&x.startTime>t+1).length>=2);
   if(mode==='train'){emit({...item,y,labels:targets.map(k=>trainingLabel(e,c,d,q,order,k))});continue}
   emit({n,variant,t,targets,rows:c.map((x,i)=>[x.readyTime,x.startTime,x.finishTime,d[i].startTime,d[i].finishTime,+(e[i].priorityBand==='urgent'),e[i].complexityFactor,+x.exception,+d[i].exception])});
 }
}
fs.closeSync(output);
