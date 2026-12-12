const p = await eda.dmt_Project.getCurrentProjectInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const id = { projectId: p.uuid, schematicName: sch.name, pageName: page.name };

const w1 = await eda.sch_SourcePrimitiveWire.add({ ...id, line: [[80,100],[40,100]], net: 'VBAT' });
const w2 = await eda.sch_SourcePrimitiveWire.add({ ...id, line: [[120,100],[160,100]], net: 'GND' });
const l1 = await eda.sch_SourcePrimitiveAttribute.addNetLabel({ ...id, net: 'VBAT', x: 40, y: 100 });
const l2 = await eda.sch_SourcePrimitiveAttribute.addNetLabel({ ...id, net: 'GND', x: 160, y: 100 });

return {
  wire1: JSON.parse(JSON.stringify(w1)),
  wire2: JSON.parse(JSON.stringify(w2)),
  label1: JSON.parse(JSON.stringify(l1)),
  label2: JSON.parse(JSON.stringify(l2)),
};