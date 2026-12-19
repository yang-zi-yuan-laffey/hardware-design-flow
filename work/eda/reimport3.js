const ids0 = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
let comps = await eda.pcb_PrimitiveComponent.get(ids0);
const bad = comps.filter(c => ['C9','C6','C10','C11'].includes(c.designator)).map(c => c.primitiveId);
let del = false; try { del = await eda.pcb_PrimitiveComponent.delete(bad); } catch(e) { del = 'ERR ' + String(e).slice(0,150); }
const ok = await eda.pcb_Document.importChanges(undefined, true);
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
comps = await eda.pcb_PrimitiveComponent.get(ids);
const pc = comps.filter(c => ['C9','C6','C10','C11'].includes(c.designator)).map(c => ({d:c.designator, sid: c.supplierId, op: c.otherProperty && {Footprint: c.otherProperty['Footprint'], SF: c.otherProperty['Supplier Footprint'], Value: c.otherProperty['Value']}}));
return {del, ok, n: comps.length, pc};
