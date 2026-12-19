const pcbUuid = 'ca23615b0a17368f';
const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
await eda.dmt_EditorControl.waitForDocumentReady(pcbUuid);
const comps = await eda.pcb_PrimitiveComponent.getAll();
return { tabId, n: comps ? comps.length : null, sample: comps ? comps.slice(0,1) : null };
