const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
const des = ['Q1','R1','F1','C1','U2','L1','D2','C2','R2','R3','C3','R4','C4','R5','C5','R6','R7','C6','C7','C8','C9','Q2','R8','R9','C10','U1','C11','R10','D1','J1','J2','J3','J4'];
const out = [];
for (const d of des) {
  const r = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: d });
  if (!r.ok) { out.push({ d, error: r.error && r.error.code }); continue; }
  out.push({ d, x: r.value.x, y: r.value.y, name: r.value.name,
             pins: (r.value.pins||[]).map(p => ({ n: p.pinNumber, x: p.x, y: p.y })) });
}
return out;