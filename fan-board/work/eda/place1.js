const p = await eda.dmt_Project.getCurrentProjectInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0];
const page = sch.page[0];
const res = await eda.sch_SourcePrimitiveComponent.add({
  projectId: p.uuid,
  schematicName: sch.name,
  pageName: page.name,
  libraryUuid: '',
  name: '0603WAF1002T5E',
  x: 100,
  y: 100,
  designator: 'R1',
  rotation: 0,
});
return { identity: { projectId: p.uuid, schematicName: sch.name, pageName: page.name }, result: JSON.parse(JSON.stringify(res)) };