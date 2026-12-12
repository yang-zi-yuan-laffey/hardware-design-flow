import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
d = json.loads((base/"pins5.json").read_text(encoding="utf-8-sig"))
lst = d if isinstance(d, list) else d["value"]
d1 = next(x for x in lst if x["d"]=="D1")
js = f'''
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
const g = await eda.sch_SourcePrimitiveComponent.get({{ ...id, designator: 'D1' }});
if (!g.ok) return {{ error: 'D1 not found' }};
await eda.sch_SourcePrimitiveComponent.remove({{ ...id, primitiveId: g.value.primitiveId, withWires: true }});
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 800, r));
const q = await eda.lib_Device.searchByProperties({{ supplierId: 'C2943878' }}, undefined, undefined, undefined, 1, 1);
const dev = (q||[])[0];
const res = await eda.sch_SourcePrimitiveComponent.add({{
  ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
  name: dev.name, x: {d1["x"]}, y: {d1["y"]}, designator: 'D1', rotation: 0 }});
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ swapped: res.ok, name: dev.name }};
'''
(base/"swap_d1.js").write_text(js, encoding="utf-8")
print("ok")
