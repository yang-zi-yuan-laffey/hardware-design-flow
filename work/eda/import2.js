const pcbUuid = 'ca23615b0a17368f';
const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
await eda.dmt_EditorControl.activateDocument(tabId);
const ok = await eda.pcb_Document.importChanges(undefined, true);
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
let sample = null;
try {
  const c = comps[0];
  const fns = Object.keys(c).filter(k => k.startsWith('getState_'));
  sample = fns.map(k => [k, (()=>{try{return c[k]()}catch(e){return 'ERR'}})()]);
} catch(e) { sample = String(e); }
return { ok, n: ids ? ids.length : 0, sample };
