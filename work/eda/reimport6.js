const ok = await eda.pcb_Document.importChanges(undefined, true);
await new Promise(r => setTimeout(r, 1500));
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const d = comps.map(c => c.designator).sort();
const pick = comps.filter(c => ['C10','C9','C11','C6'].includes(c.designator)).map(c => ({d:c.designator, fpUuid: c.footprint && c.footprint.uuid, fp: c.otherProperty && c.otherProperty['Footprint'], sf: c.otherProperty && c.otherProperty['Supplier Footprint'], v: c.otherProperty && c.otherProperty['Value']}));
return {ok, n: comps.length, hasC10: d.includes('C10'), pick};
