const S=39.3701;
const ch = {"Q2":[4.4,16.3,0],"L1":[12.0,9.7,0]};
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const out=[];
for (const d in ch){ const [x,y,r]=ch[d]; const c=byD[d]; const res=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:Math.round(x*S*10)/10,y:Math.round(-y*S*10)/10,rotation:r}); out.push([d,!!res]); }
return out;
