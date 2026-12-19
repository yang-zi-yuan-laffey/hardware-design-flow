const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const pick = comps.filter(c => ['C1','C6','C9','C10','C11'].includes(c.designator));
return pick.map(c => ({d:c.designator, fpUuid: c.footprint && c.footprint.uuid, fpName: c.footprint && c.footprint.name, model3D: c.model3D, sid: c.supplierId, opFP: c.otherProperty && c.otherProperty['Footprint'], opTitle: c.otherProperty && c.otherProperty['3D Model Title']}));
