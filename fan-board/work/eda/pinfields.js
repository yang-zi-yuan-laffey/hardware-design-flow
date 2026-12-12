const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
const r = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: 'U1' });
return { primitiveId: r.value.primitiveId, pinKeys: Object.keys(r.value.pins[0]||{}), pinSample: r.value.pins[0] };