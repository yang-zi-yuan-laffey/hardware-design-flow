const S=39.3701;
const ring = {"R10":[13.4,8.8,0],"C4":[13.4,10.0,180],"C7":[13.4,11.2,0],"R4":[13.4,12.4,0],"C5":[8.6,6.4,90],"C8":[10.4,6.4,-90],"R5":[12.2,6.4,-90],"C11":[9.2,13.6,90],"R8":[10.8,13.6,90],"R6":[6.6,8.8,0],"R7":[6.6,10.0,180],"C6":[6.6,11.2,180]};
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const bad=[], done=[];
for (const d in ring) { const [x,y,r]=ring[d]; const c=byD[d]; if(!c){bad.push(d);continue;}
  const res=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:Math.round(x*S*10)/10,y:Math.round(-y*S*10)/10,rotation:r});
  if(res) done.push(d); else bad.push(d); }
return {done:done.length,bad};
