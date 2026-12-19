const pcbUuid = 'ca23615b0a17368f';
const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
await eda.dmt_EditorControl.activateDocument(tabId);
const ok = await eda.pcb_Document.importChanges(undefined, true);
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const rows = comps.map(c => ({ d: c.designator, fp: (c.otherProperty && (c.otherProperty.Footprint || c.otherProperty["Supplier Footprint"])) || "", sid: c.supplierId || (c.otherProperty && c.otherProperty["Supplier Part"]) || "" }));
return { ok, n: rows.length, rows };
