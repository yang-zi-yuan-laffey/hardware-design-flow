
const items = [{"des": "Q1", "cid": "C5122001", "x": 140, "y": 1050}, {"des": "R1", "cid": "C25803", "x": 390, "y": 1050}, {"des": "F1", "cid": "C9900013173", "x": 640, "y": 1050}, {"des": "C1", "cid": "C19702", "x": 890, "y": 1050}, {"des": "U2", "cid": "C18673", "x": 1140, "y": 1050}, {"des": "L1", "cid": "C52196373", "x": 1390, "y": 1050}, {"des": "D2", "cid": "C2943878", "x": 140, "y": 870}, {"des": "C2", "cid": "C15850", "x": 390, "y": 870}, {"des": "R2", "cid": "C25803", "x": 640, "y": 870}, {"des": "R3", "cid": "C22793", "x": 890, "y": 870}, {"des": "C3", "cid": "C15849", "x": 1140, "y": 870}, {"des": "R4", "cid": "C25804", "x": 1390, "y": 870}, {"des": "C4", "cid": "C15849", "x": 140, "y": 690}, {"des": "R5", "cid": "C25804", "x": 390, "y": 690}, {"des": "C5", "cid": "C15849", "x": 640, "y": 690}, {"des": "R6", "cid": "C25804", "x": 890, "y": 690}, {"des": "R7", "cid": "C25804", "x": 1140, "y": 690}, {"des": "C6", "cid": "C14663", "x": 1390, "y": 690}, {"des": "C7", "cid": "C44369", "x": 140, "y": 510}, {"des": "C8", "cid": "C44369", "x": 390, "y": 510}, {"des": "C9", "cid": "C14663", "x": 640, "y": 510}, {"des": "Q2", "cid": "C700953", "x": 890, "y": 510}, {"des": "R8", "cid": "C22775", "x": 1140, "y": 510}, {"des": "R9", "cid": "C25804", "x": 1390, "y": 510}, {"des": "C10", "cid": "C14663", "x": 140, "y": 330}, {"des": "U1", "cid": "C5299908", "x": 390, "y": 330}, {"des": "C11", "cid": "C14663", "x": 640, "y": 330}, {"des": "R10", "cid": "C22775", "x": 890, "y": 330}, {"des": "D1", "cid": "C2931736", "x": 1140, "y": 330}, {"des": "J1", "cid": "C9900004348", "x": 140, "y": 170}, {"des": "J2", "cid": "C9900004348", "x": 300, "y": 170}, {"des": "J3", "cid": "C9900004258", "x": 460, "y": 170}, {"des": "J4", "cid": "C9900017328", "x": 620, "y": 170}];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3');
const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };

const old = ['Q1','R1','F1','C1','U2','L1','D2','C2','R2','R3','C3','R4','C4','R5','C5','R6','R7','C6','C7','C8','C9','Q2','R8','R9','C10','U1','C11','R10','D1'];
let removed = 0;
for (const d of old) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: d });
  if (!g.ok) continue;
  const r = await eda.sch_SourcePrimitiveComponent.remove({ ...id, primitiveId: g.value.primitiveId, withWires: true });
  if (r.ok) removed++;
}
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w1', 1500, r));

let placed = 0; const fails = [];
for (const it of items) {
  const q = await eda.lib_Device.searchByProperties({ supplierId: it.cid }, undefined, undefined, undefined, 1, 1);
  const dev = (q||[])[0];
  if (!dev) { fails.push({d: it.des, e:'not found'}); continue; }
  const res = await eda.sch_SourcePrimitiveComponent.add({
    ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
    name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0 });
  if (res.ok) placed++; else fails.push({ d: it.des, e: res.error && res.error.code });
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return { removed, placed, total: items.length, fails };
