const pads = await eda.pcb_PrimitivePad.getAll();
const out = pads.filter(p => (p.pad||[])[1] && Math.abs((p.pad||[])[1]-39.4)<0.5).map(p => ({id:p.primitiveId, net:p.net, no:p.padNumber, x:Math.round(p.x), y:Math.round(p.y)}));
return out;
