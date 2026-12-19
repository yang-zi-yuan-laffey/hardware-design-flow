const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const u2=comps.find(c=>c.designator==='U2');
const pins=await eda.pcb_PrimitiveComponent.getAllPinsByPrimitiveId(u2.primitiveId);
const pads=await eda.pcb_PrimitivePad.getAll();
const g=pads.find(p=>p.primitiveId==='fb4f7b0fb51db11a');
const c9=comps.find(c=>c.designator==='C9');
return {u2:{x:u2.x,y:u2.y,r:u2.rotation}, pins:pins.map(p=>({no:p.padNumber,x:Math.round(p.x*10)/10,y:Math.round(p.y*10)/10,net:p.net})), gndPad:{x:g.x,y:g.y}, c9:{x:c9.x,y:c9.y,r:c9.rotation}};
