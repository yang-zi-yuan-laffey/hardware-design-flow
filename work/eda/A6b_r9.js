const plan=[{d:'R9',x:334.6,y:-661.4,r:0}];

const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const c=comps.find(x=>x.designator==='R9');
const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:plan[0].x,y:plan[0].y});
return !!r;
