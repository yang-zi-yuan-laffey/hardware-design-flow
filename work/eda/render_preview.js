const tab = await eda.dmt_EditorControl.openDocument('b8e1f367b0db3d2d');
await eda.dmt_EditorControl.waitForDocumentReady(tab);
await eda.dmt_EditorControl.activateDocument(tab);
try { await eda.pcb_Document.zoomToBoardOutline(); } catch(e) {}
await new Promise(r => setTimeout(r, 1500));
const img = await eda.dmt_EditorControl.getCurrentRenderedAreaImage(tab);
if (!img) return 'no image';
const buf = await img.arrayBuffer();
const bytes = new Uint8Array(buf);
let bin = '';
for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
const b64 = btoa(bin);
return { size: img.size, type: img.type, len: b64.length, b64 };
