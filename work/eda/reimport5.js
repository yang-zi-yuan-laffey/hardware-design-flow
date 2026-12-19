await eda.pcb_Document.importChanges(undefined, true);
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const pick = comps.filter(c => ['C1','C6','C9','C10','C11','C3','R1','F1','L1'].includes(c.designator));
return {n: comps.length, rows: pick.map(c => ({d:c.designator, fpUuid: c.footprint && c.footprint.uuid, fp: c.otherProperty && c.otherProperty['Footprint'], sf: c.otherProperty && c.otherProperty['Supplier Footprint'], v: c.otherProperty && c.otherProperty['Value'], sid: c.supplierId}))};
