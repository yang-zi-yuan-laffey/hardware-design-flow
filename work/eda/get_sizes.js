const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const out = [];
for (const c of comps) {
  const pins = await eda.pcb_PrimitiveComponent.getAllPinsByPrimitiveId(c.primitiveId);
  let xmin=Infinity,xmax=-Infinity,ymin=Infinity,ymax=-Infinity;
  for (const p of pins) {
    const pad = p.pad || []; const w = pad[1]||0, h = pad[2]||0;
    const hw = p.rotation===90||p.rotation===270 ? h/2 : w/2, hh = p.rotation===90||p.rotation===270 ? w/2 : h/2;
    xmin=Math.min(xmin,p.x-hw); xmax=Math.max(xmax,p.x+hw); ymin=Math.min(ymin,p.y-hh); ymax=Math.max(ymax,p.y+hh);
  }
  out.push({d:c.designator, w:Math.round((xmax-xmin)*10)/10, h:Math.round((ymax-ymin)*10)/10, n:pins.length});
}
return out;
