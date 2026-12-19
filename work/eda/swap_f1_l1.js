const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const plan = { F1: '0603L050YR', L1: 'PIM201610S2R2MBCA' };
const out = [];
for (const [des, nm] of Object.entries(plan)) {
  let d = null, lu = null;
  if (des === 'F1') { const devs = await eda.lib_Device.getByLcscIds(['C207015']); d = devs[0].name; lu = devs[0].libraryUuid; }
  else { const r = await eda.lib_Device.search('PIM201610S2R2MBCA', undefined, undefined, undefined, 3, 1); const it = r.find(x => x.name === nm); d = it.name; lu = it.libraryUuid; }
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: des });
  const v = g.value; const oldPins = v.pins.map(p => [p.pinNumber, p.x, p.y]);
  const del = await eda.sch_SourcePrimitiveComponent.remove({ ...id, primitiveId: v.primitiveId });
  const add = await eda.sch_SourcePrimitiveComponent.add({ ...id, libraryUuid: lu, name: d, x: v.x, y: v.y, designator: des, rotation: v.rotation || 0 });
  const g2 = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: des });
  const newPins = g2.ok ? g2.value.pins.map(p => [p.pinNumber, p.x, p.y]) : null;
  out.push({des, name: d, del: del.ok, add: add.ok, oldPins, newPins, err: add.ok ? null : JSON.stringify(add.error).slice(0,200)});
}
return out;
