const p = await eda.dmt_Project.getCurrentProjectInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const one = await eda.sch_SourcePrimitiveComponent.get({
  projectId: p.uuid, schematicName: sch.name, pageName: page.name, designator: 'R1',
});
return { ok: one.ok, value: one.ok ? JSON.parse(JSON.stringify(one.value)) : one.error };