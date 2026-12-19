const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: 'R1' });
return JSON.parse(JSON.stringify(g.value, (k,v) => typeof v === 'function' ? undefined : v)).x !== undefined ? g.value : g.value;
