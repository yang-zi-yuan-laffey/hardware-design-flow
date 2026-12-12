const p = await eda.dmt_Project.getCurrentProjectInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const res = await eda.sch_SourcePrimitiveComponent.add({
  projectId: p.uuid, schematicName: sch.name, pageName: page.name,
  libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
  name: '0603WAF1002T5E', x: 100, y: 100, designator: 'R1', rotation: 0,
});
return { project: p.uuid, sch: sch.name, page: page.name, res: JSON.parse(JSON.stringify(res)) };