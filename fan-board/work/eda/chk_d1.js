const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const g = await eda.sch_SourcePrimitiveComponent.get({ projectId, schematicName: sch.name, pageName: page.name, designator: 'D1' });
return g.ok ? { name: g.value.name, pins: g.value.pins.map(p => ({ n: p.pinNumber, nm: p.pinName, x: p.x, y: p.y })) } : g.error;