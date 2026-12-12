import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
layout = json.loads((base/"layout3.json").read_text(encoding="utf-8"))  # 仅取位号列表
# 重新定义 A3 布局
rows = [
 [("Q1","C5122001"),("R1","C25803"),("F1","C9900013173"),("C1","C19702"),("U2","C18673"),("L1","C52196373")],
 [("D2","C2943878"),("C2","C15850"),("R2","C25803"),("R3","C22793"),("C3","C15849"),("R4","C25804")],
 [("C4","C15849"),("R5","C25804"),("C5","C15849"),("R6","C25804"),("R7","C25804"),("C6","C14663")],
 [("C7","C44369"),("C8","C44369"),("C9","C15850"),("Q2","C700953"),("R8","C22775"),("R9","C25804")],
 [("C10","C14663"),("U1","C5299908"),("C11","C14663"),("R10","C22775"),("D1","C2931736")],
]
COLS = [140, 390, 640, 890, 1140, 1390]
ROWS = [1050, 870, 690, 510, 330]
items = []
for r,row in enumerate(rows):
    for c,(d,cid) in enumerate(row):
        items.append({"des": d, "cid": cid, "x": COLS[c], "y": ROWS[r]})
(base/"layout4.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")

js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[schs.length-1];
const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};

// 1. 清空已有器件（连带导线）
let removed = 0, rmFail = [];
for (const it of items) {{
  const r = await eda.sch_SourcePrimitiveComponent.remove({{ ...id, designator: it.des, withWires: true }});
  if (r.ok) removed++; else rmFail.push({{ d: it.des, e: r.error }});
}}
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w1', 1200, r));

// 2. 按 A3 坐标重新放置
let placed = 0; const addFail = [];
for (const it of items) {{
  const q = await eda.lib_Device.searchByProperties({{ supplierId: it.cid }}, undefined, undefined, undefined, 1, 1);
  const dev = (q||[])[0];
  if (!dev) {{ addFail.push({{d: it.des, e:'nf'}}); continue; }}
  const res = await eda.sch_SourcePrimitiveComponent.add({{
    ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
    name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0 }});
  if (res.ok) placed++; else addFail.push({{ d: it.des, e: res.error }});
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ sch: sch.name, removed, rmFail: rmFail.slice(0,3), placed, addFail: addFail.slice(0,3) }};
'''
(base/"rebuild5.js").write_text(js, encoding="utf-8")
print("ok", len(items))
