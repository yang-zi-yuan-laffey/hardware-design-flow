const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0];
const page = sch.page[0];
const pinfo = await eda.dmt_Schematic.getSchematicPageInfo(page.name);
const c = await eda.sch_SourcePrimitiveComponent.get({ projectId: (await eda.dmt_Project.getCurrentProjectInfo()).uuid, schematicName: sch.name, pageName: page.name, designator: 'U1' });
const r = await eda.sch_SourcePin.getGeometry({ projectId: (await eda.dmt_Project.getCurrentProjectInfo()).uuid, schematicName: sch.name, pageName: page.name, designator: 'U1' });
return { page: JSON.parse(JSON.stringify(pinfo)), u1: c.ok ? { x: c.value.x, y: c.value.y } : c.error, geom: r.ok ? JSON.parse(JSON.stringify(r.value)).slice(0,600) : r.error };