const plan=[{d:'F1',x:590.6,y:-126.0,r:90},{d:'R1',x:472.4,y:-66.9,r:-90}];

const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const out=[];
for(const p of plan){ const c=byD[p.d]; const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:p.x,y:p.y,rotation:p.r}); out.push([p.d,!!r]); }
return out;
