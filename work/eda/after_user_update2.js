const tab = await eda.dmt_EditorControl.openDocument('b8e1f367b0db3d2d');
await eda.dmt_EditorControl.waitForDocumentReady(tab);
await eda.dmt_EditorControl.activateDocument(tab);
await new Promise(r => setTimeout(r, 500));
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const rows = comps.map(c => ({d:c.designator, fp: c.otherProperty && c.otherProperty['Footprint'], v: c.otherProperty && c.otherProperty['Value'], fpUuid: c.footprint && c.footprint.uuid}));
const pick = rows.filter(r => ['C6','C9','C10','C11','C1'].includes(r.d)).sort((a,b)=>a.d<b.d?-1:1);
return {n: rows.length, has: rows.map(r=>r.d).sort(), pick};
