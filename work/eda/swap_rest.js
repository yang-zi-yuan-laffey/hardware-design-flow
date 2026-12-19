const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const id = { projectId, schematicName: sch.name, pageName: page.name };
const plan = { C7:'C6594353', C8:'C6594353', R2:'C2096413', R4:'C851816', R5:'C851816', R6:'C851816', R7:'C851816', R9:'C851816', R8:'C82865', R10:'C82865', R3:'C2076881' };
const codes = [...new Set(Object.values(plan))];
const devs = await eda.lib_Device.getByLcscIds(codes);
const by = {}; for (const d of devs) by[d.otherProperty['Supplier Part']] = d;
const out = [];
for (const [des, code] of Object.entries(plan)) {
  const d = by[code]; if (!d) { out.push({des, err:'no dev'}); continue; }
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: des });
  if (!g.ok) { out.push({des, err:'get'}); continue; }
  const v = g.value; const oldPins = v.pins.map(p => [p.pinNumber, p.x, p.y]);
  const del = await eda.sch_SourcePrimitiveComponent.remove({ ...id, primitiveId: v.primitiveId });
  const add = await eda.sch_SourcePrimitiveComponent.add({ ...id, libraryUuid: d.libraryUuid, name: d.name, x: v.x, y: v.y, designator: des, rotation: v.rotation || 0 });
  const g2 = await eda.sch_SourcePrimitiveComponent.get({ ...id, designator: des });
  const newPins = g2.ok ? g2.value.pins.map(p => [p.pinNumber, p.x, p.y]) : null;
  out.push({des, name: d.name, del: del.ok, add: add.ok, pinsSame: JSON.stringify(oldPins) === JSON.stringify(newPins), oldPins, newPins, err: add.ok ? null : JSON.stringify(add.error).slice(0,200)});
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return out;
