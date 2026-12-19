const S=39.3701;
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const c9=comps.find(c=>c.designator==='C9');
const r1=await eda.pcb_PrimitiveComponent.modify(c9.primitiveId,{x:Math.round(11.42*S*10)/10});
const r2=await eda.pcb_PrimitivePad.modify('d8bcfc994173e8bb',{x:Math.round(3.75*S*10)/10});
const r3=await eda.pcb_PrimitivePad.modify('fb4f7b0fb51db11a',{x:Math.round(4.95*S*10)/10});
return {r1:!!r1,r2:!!r2,r3:!!r3};
