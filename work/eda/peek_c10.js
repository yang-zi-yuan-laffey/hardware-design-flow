const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const out = {};
for (const d of ['C10','C11']) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: d });
  out[d] = g.ok ? {primitiveId: g.value.primitiveId, x: g.value.x, y: g.value.y, props: g.value.properties} : g;
}
return out;
