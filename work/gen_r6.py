import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
items = json.loads((base/"layout4.json").read_text(encoding="utf-8"))
js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[schs.length-1];
const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};

// 1. 取 ID 后删除（连带导线）
let removed = 0; const rmFail = [];
for (const it of items) {{
  const g = await eda.sch_SourcePrimitiveComponent.get({{ ...id, designator: it.des }});
  if (!g.ok) {{ rmFail.push({{ d: it.des, e: g.error && g.error.code }}); continue; }}
  const pid = g.value.primitiveId;
  const r = await eda.sch_SourcePrimitiveComponent.remove({{ ...id, primitiveId: pid, withWires: true }});
  if (r.ok) removed++; else rmFail.push({{ d: it.des, e: r.error && r.error.code }});
}}
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w1', 1500, r));

// 2. 重新放置
let placed = 0; const addFail = [];
for (const it of items) {{
  const q = await eda.lib_Device.searchByProperties({{ supplierId: it.cid }}, undefined, undefined, undefined, 1, 1);
  const dev = (q||[])[0];
  if (!dev) {{ addFail.push({{d: it.des, e:'nf'}}); continue; }}
  const res = await eda.sch_SourcePrimitiveComponent.add({{
    ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
    name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0 }});
  if (res.ok) placed++; else addFail.push({{ d: it.des, e: res.error && res.error.code }});
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ sch: sch.name, removed, rmFail: rmFail.slice(0,4), placed, addFail: addFail.slice(0,4) }};
'''
(base/"rebuild6.js").write_text(js, encoding="utf-8")
print("ok")
