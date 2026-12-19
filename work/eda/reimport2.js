const pcbUuid = 'ca23615b0a17368f';
const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
await eda.dmt_EditorControl.activateDocument(tabId);
const ok = await eda.pcb_Document.importChanges(undefined, true);
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const pc = comps.filter(c => ['C9','C6','C10','C11','C1'].includes(c.designator)).map(c => ({d:c.designator, sid: c.supplierId, op: c.otherProperty && {Footprint: c.otherProperty['Footprint'], SF: c.otherProperty['Supplier Footprint'], Value: c.otherProperty['Value'], SP: c.otherProperty['Supplier Part']}}));
return {ok, n: comps.length, pc};
