const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
let comps = await eda.pcb_PrimitiveComponent.get(ids);
const out = [];
for (const des of ['J1','J2','J3','J4']) {
  const c = comps.find(x => x.designator === des);
  const pins = await eda.pcb_PrimitiveComponent.getAllPinsByPrimitiveId(c.primitiveId);
  out.push({des, x:c.x, y:c.y, pins: pins.map(p => ({no:p.padNumber, x:p.x, y:p.y, net:p.net, pad:p.pad, rot:p.rotation, layer:p.layer}))});
}
return out;
