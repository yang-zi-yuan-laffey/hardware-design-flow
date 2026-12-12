import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")

seq = [
 ("Q1","C5122001"),("R1","C25803"),("F1","C9900013173"),("C1","C19702"),("U2","C18673"),
 ("L1","C52196373"),("D2","C2943878"),("C2","C15850"),("R2","C25803"),("R3","C22793"),
 ("C3","C15849"),("R4","C25804"),("C4","C15849"),("R5","C25804"),("C5","C15849"),
 ("R6","C25804"),("R7","C25804"),("C6","C14663"),("C7","C44369"),("C8","C44369"),
 ("C9","C15850"),("Q2","C700953"),("R8","C22775"),("R9","C25804"),("D1","C2931736"),
 ("C10","C14663"),("C11","C14663"),("R10","C22775"),("U1","C5299908"),
]
COLS_X = [110, 290, 470, 650, 830]
ROWS_Y = [770, 660, 550, 440, 330, 220]
layout = []
for i,(d,c) in enumerate(seq):
    col, row = i % 5, i // 5
    layout.append({"des": d, "cid": c, "x": COLS_X[col], "y": ROWS_Y[row]})

js = f'''
const items = {json.dumps(layout, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const newUuid = await eda.dmt_Schematic.createSchematic();
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1500, r));
const all = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = all.find(s => s.uuid === newUuid) || all[all.length-1];
const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
const fails = [];
for (const it of items) {{
  const r = await eda.lib_Device.searchByProperties({{ supplierId: it.cid }}, undefined, undefined, undefined, 1, 1);
  const dev = (r||[])[0];
  if (!dev) {{ fails.push({{d: it.des, e:'nf'}}); continue; }}
  const res = await eda.sch_SourcePrimitiveComponent.add({{
    ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
    name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0 }});
  if (!res.ok) fails.push({{d: it.des, e: res.error}});
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ sch: sch.name, page: page.name, placed: items.length - fails.length, fails }};
'''
(base/"rebuild3.js").write_text(js, encoding="utf-8")
# 记录位号顺序供下一步使用
(base/"layout3.json").write_text(json.dumps(layout, ensure_ascii=False), encoding="utf-8")
print("written rebuild3.js, items:", len(layout))
