const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const plan = { C6: 'CS1005X7R104K500NR', C10: 'CS1005X7R104K500NR', C11: 'CS1005X7R104K500NR', C9: 'GRM155R61A106ME18D' };
const out = [];
for (const [des, nm] of Object.entries(plan)) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: des });
  const v = g.value; const oldPins = v.pins.map(p => [p.pinNumber, p.x, p.y]);
  const del = await eda.sch_SourcePrimitiveComponent.remove({ ...id, primitiveId: v.primitiveId });
  const add = await eda.sch_SourcePrimitiveComponent.add({ ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87', name: nm, x: v.x, y: v.y, designator: des, rotation: v.rotation || 0 });
  const g2 = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: des });
  out.push({des, del: del.ok, add: add.ok, oldPins, newPins: g2.ok ? g2.value.pins.map(p=>[p.pinNumber,p.x,p.y]) : null, err: add.ok ? null : JSON.stringify(add.error).slice(0,200)});
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return out;
