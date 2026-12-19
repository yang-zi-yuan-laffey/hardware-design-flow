const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: 'C10' });
const upd = await eda.sch_SourcePrimitiveComponent.update({ ...id, primitiveId: g.value.primitiveId, x: 140, y: 360 });
const g2 = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: 'C10' });
return {upd: upd.ok, err: upd.ok ? null : JSON.stringify(upd.error).slice(0,200), x: g2.ok ? g2.value.x : null, y: g2.ok ? g2.value.y : null};
