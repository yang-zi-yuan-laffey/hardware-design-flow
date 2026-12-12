
const items = [{"des": "Q1", "cid": "C5122001", "x": 110, "y": 720}, {"des": "R1", "cid": "C25803", "x": 290, "y": 720}, {"des": "F1", "cid": "C9900013173", "x": 470, "y": 720}, {"des": "C1", "cid": "C19702", "x": 650, "y": 720}, {"des": "U2", "cid": "C18673", "x": 830, "y": 720}, {"des": "L1", "cid": "C52196373", "x": 1010, "y": 720}, {"des": "D2", "cid": "C2943878", "x": 110, "y": 570}, {"des": "C2", "cid": "C15850", "x": 290, "y": 570}, {"des": "R2", "cid": "C25803", "x": 470, "y": 570}, {"des": "R3", "cid": "C22793", "x": 650, "y": 570}, {"des": "C3", "cid": "C15849", "x": 830, "y": 570}, {"des": "R4", "cid": "C25804", "x": 1010, "y": 570}, {"des": "C4", "cid": "C15849", "x": 110, "y": 420}, {"des": "R5", "cid": "C25804", "x": 290, "y": 420}, {"des": "C5", "cid": "C15849", "x": 470, "y": 420}, {"des": "R6", "cid": "C25804", "x": 650, "y": 420}, {"des": "R7", "cid": "C25804", "x": 830, "y": 420}, {"des": "C6", "cid": "C14663", "x": 1010, "y": 420}, {"des": "C7", "cid": "C44369", "x": 110, "y": 270}, {"des": "C8", "cid": "C44369", "x": 290, "y": 270}, {"des": "C9", "cid": "C15850", "x": 470, "y": 270}, {"des": "Q2", "cid": "C700953", "x": 650, "y": 270}, {"des": "R8", "cid": "C22775", "x": 830, "y": 270}, {"des": "R9", "cid": "C25804", "x": 1010, "y": 270}, {"des": "U1", "cid": "C5299908", "x": 110, "y": 120}, {"des": "D1", "cid": "C2931736", "x": 290, "y": 120}, {"des": "C10", "cid": "C14663", "x": 470, "y": 120}, {"des": "C11", "cid": "C14663", "x": 650, "y": 120}, {"des": "R10", "cid": "C22775", "x": 830, "y": 120}];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
// 新建一张原理图，避免污染旧的
const newSchUuid = await eda.dmt_Schematic.createSchematic();
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1500, r));
const all = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = all[all.length - 1];
const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
const results = [];
for (const it of items) {
  const r = await eda.lib_Device.searchByProperties({ supplierId: it.cid }, undefined, undefined, undefined, 1, 1);
  const dev = (r||[])[0];
  if (!dev) { results.push({ d: it.des, err: 'not found' }); continue; }
  const res = await eda.sch_SourcePrimitiveComponent.add({
    ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
    name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0,
  });
  results.push({ d: it.des, ok: res.ok });
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return { schematic: sch.name, page: page.name, total: items.length, ok: results.filter(r=>r.ok).length,
         fails: results.filter(r=>!r.ok) };
