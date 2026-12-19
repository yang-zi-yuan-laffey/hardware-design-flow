const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const j1 = comps.find(c => c.designator === 'J1');
let pins = null, err = null;
try { pins = await eda.pcb_PrimitiveComponent.getAllPinsByPrimitiveId(j1.primitiveId); } catch(e) { err = String(e).slice(0,200); }
const first = pins && pins.length ? pins[0] : null;
return {err, n: pins ? pins.length : 0, first: first ? JSON.parse(JSON.stringify(first)) : null};
