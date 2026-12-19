const S=39.3701;
// {designator: new rotation} - 180° flips only, positions unchanged
const flips = {"C5":270,"C8":90,"R5":90,"C11":270,"R8":270,"C1":90};
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const out=[];
for (const d in flips){ const c=byD[d]; const res=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{rotation:flips[d]}); out.push([d,!!res]); }
return out;
