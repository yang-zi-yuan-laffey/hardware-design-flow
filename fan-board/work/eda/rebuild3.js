
const items = [{"des": "Q1", "cid": "C5122001", "x": 110, "y": 770}, {"des": "R1", "cid": "C25803", "x": 290, "y": 770}, {"des": "F1", "cid": "C9900013173", "x": 470, "y": 770}, {"des": "C1", "cid": "C19702", "x": 650, "y": 770}, {"des": "U2", "cid": "C18673", "x": 830, "y": 770}, {"des": "L1", "cid": "C52196373", "x": 110, "y": 660}, {"des": "D2", "cid": "C2943878", "x": 290, "y": 660}, {"des": "C2", "cid": "C15850", "x": 470, "y": 660}, {"des": "R2", "cid": "C25803", "x": 650, "y": 660}, {"des": "R3", "cid": "C22793", "x": 830, "y": 660}, {"des": "C3", "cid": "C15849", "x": 110, "y": 550}, {"des": "R4", "cid": "C25804", "x": 290, "y": 550}, {"des": "C4", "cid": "C15849", "x": 470, "y": 550}, {"des": "R5", "cid": "C25804", "x": 650, "y": 550}, {"des": "C5", "cid": "C15849", "x": 830, "y": 550}, {"des": "R6", "cid": "C25804", "x": 110, "y": 440}, {"des": "R7", "cid": "C25804", "x": 290, "y": 440}, {"des": "C6", "cid": "C14663", "x": 470, "y": 440}, {"des": "C7", "cid": "C44369", "x": 650, "y": 440}, {"des": "C8", "cid": "C44369", "x": 830, "y": 440}, {"des": "C9", "cid": "C15850", "x": 110, "y": 330}, {"des": "Q2", "cid": "C700953", "x": 290, "y": 330}, {"des": "R8", "cid": "C22775", "x": 470, "y": 330}, {"des": "R9", "cid": "C25804", "x": 650, "y": 330}, {"des": "D1", "cid": "C2931736", "x": 830, "y": 330}, {"des": "C10", "cid": "C14663", "x": 110, "y": 220}, {"des": "C11", "cid": "C14663", "x": 290, "y": 220}, {"des": "R10", "cid": "C22775", "x": 470, "y": 220}, {"des": "U1", "cid": "C5299908", "x": 650, "y": 220}];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const newUuid = await eda.dmt_Schematic.createSchematic();
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1500, r));
const all = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = all.find(s => s.uuid === newUuid) || all[all.length-1];
const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
const fails = [];
for (const it of items) {
  const r = await eda.lib_Device.searchByProperties({ supplierId: it.cid }, undefined, undefined, undefined, 1, 1);
  const dev = (r||[])[0];
  if (!dev) { fails.push({d: it.des, e:'nf'}); continue; }
  const res = await eda.sch_SourcePrimitiveComponent.add({
    ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
    name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0 });
  if (!res.ok) fails.push({d: it.des, e: res.error});
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return { sch: sch.name, page: page.name, placed: items.length - fails.length, fails };
