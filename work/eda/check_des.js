const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const pcbD = comps.map(c => c.designator).sort();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const out = {};
for (const d of ['C6','C9','C10','C11']) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: d });
  out[d] = g.ok ? {x: g.value.x, y: g.value.y} : 'MISSING';
}
return {n: comps.length, pcbD, out};
