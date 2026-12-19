let ok = null, err = null;
try { ok = await eda.pcb_Document.importChanges('0bce9edb1bcb39b6', true); } catch(e) { err = String(e).slice(0,200); }
await new Promise(r => setTimeout(r, 800));
const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const pick = comps.filter(c => ['C9','C10','C11'].includes(c.designator)).map(c => ({d:c.designator, fp: c.otherProperty && c.otherProperty['Footprint'], v: c.otherProperty && c.otherProperty['Value']}));
return {ok, err, n: comps.length, pick};
