const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const segs = [
  [[125,510],[130,510],'AUD_A'],
  [[165,510],[160,510],'GND'],
  [[375,510],[380,510],'AUD_B'],
  [[415,510],[410,510],'GND'],
];
const out = [];
for (const [p1,p2,net] of segs) {
  const r = await eda.sch_SourcePrimitiveWire.add({ ...id, line: [p1,p2], net });
  out.push({net, p1, p2, ok: r.ok, err: r.ok ? null : JSON.stringify(r.error).slice(0,150)});
}
return out;
