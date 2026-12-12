
const items = [{"des": "C10", "pin": "2", "net": "GND", "x1": 160, "y1": 330, "x2": 210, "y2": 330}, {"des": "C11", "pin": "1", "net": "V5", "x1": 620, "y1": 330, "x2": 580, "y2": 330}, {"des": "C11", "pin": "2", "net": "GND", "x1": 660, "y1": 330, "x2": 700, "y2": 330}];
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = { projectId, schematicName: sch.name, pageName: page.name };
// 删除 C10.2 的错误线（net 标成 V5 那条）
let del = await eda.sch_SourcePrimitiveWire.remove({ ...id, primitiveId: '9b60ea2224d23938' });
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 800, r));
const out = [{ removed: del.ok }];
for (const it of items) {
  const a = await eda.sch_SourcePrimitiveWire.add({ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net });
  const b = await eda.sch_SourcePrimitiveAttribute.addNetLabel({ ...id, net: it.net, x: it.x2, y: it.y2 });
  out.push({ d: it.des, p: it.pin, net: it.net, wire: a.ok, label: b.ok });
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId }).catch(()=>{});
return out;
