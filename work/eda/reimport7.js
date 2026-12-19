// 打开原理图页（触发网表重算），再回到 PCB 导入
const pages = await eda.dmt_Schematic.getAllSchematicPagesInfo();
const pg = pages.find(p => p.name === 'P1');
const tab = await eda.dmt_EditorControl.openDocument(pg.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tab);
await new Promise(r => setTimeout(r, 1500));
// 再激活 PCB
const pcbUuid = 'b8e1f367b0db3d2d';
const t2 = await eda.dmt_EditorControl.openDocument(pcbUuid);
await eda.dmt_EditorControl.waitForDocumentReady(t2);
await eda.dmt_EditorControl.activateDocument(t2);
const ok = await eda.pcb_Document.importChanges(undefined, true);
await new Promise(r => setTimeout(r, 1200));
const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const d = comps.map(c => c.designator).sort();
const pick = comps.filter(c => ['C9','C10','C11','C6'].includes(c.designator)).map(c => ({d:c.designator, fp: c.otherProperty && c.otherProperty['Footprint'], fpUuid: c.footprint && c.footprint.uuid}));
return {ok, n: comps.length, hasC10: d.includes('C10'), pick};
