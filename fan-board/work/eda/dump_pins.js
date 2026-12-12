const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
const list = ['Q1','R1','F1','C1','U2','L1','D2','C2','R2','R3','C3','C4','R4','R5','C5','C6','R6','R7','C7','C8','U1','Q2','R8','R9','D1','C9','C10','C11','R10'];
const out = [];
for (const d of list) {
  const r = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: d });
  if (!r.ok) { out.push({ d, error: r.error }); continue; }
  out.push({ d, x: r.value.x, y: r.value.y, pins: (r.value.pins||[]).map(p => ({ n: p.pinNumber, nm: p.pinName, x: p.x, y: p.y })) });
}
return out;