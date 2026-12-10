const p = await eda.dmt_Project.getCurrentProjectInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const comps = await eda.sch_SourcePrimitiveComponent.get({
  projectId: p.uuid, schematicName: sch.name, pageName: page.name,
});
return { ok: comps.ok, count: comps.ok ? comps.value.length : -1,
         items: comps.ok ? comps.value.map(c => ({ id: c.primitiveId, des: c.designator, name: c.name, x: c.x, y: c.y })) : comps.error };