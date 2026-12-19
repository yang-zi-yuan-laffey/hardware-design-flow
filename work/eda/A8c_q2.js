const S=39.3701;
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const c=comps.find(x=>x.designator==='Q2');
const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:Math.round(3.7*S*10)/10,y:Math.round(-15.9*S*10)/10,rotation:180});
return !!r;
