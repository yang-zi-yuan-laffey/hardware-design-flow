const pcbUuid = 'ca23615b0a17368f';
const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
await eda.dmt_EditorControl.activateDocument(tabId);
const ok = await eda.pcb_Document.importChanges(undefined, true);
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const pc = comps.filter(c => ['C9','C6','C10','C11','C1','C2','C3'].includes(c.designator)).map(c => ({d:c.designator, sid: c.supplierId, fp: c.otherProperty && c.otherProperty['Footprint'], sf: c.otherProperty && c.otherProperty['Supplier Footprint'], v: c.otherProperty && c.otherProperty['Value']}));
return {ok, n: comps.length, pc};
