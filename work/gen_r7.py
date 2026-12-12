import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")

# 29 器件 + 4 连接器；C9 改为 100nF（C14663）
comp = [
 ("Q1","C5122001",140,1050),("R1","C25803",390,1050),("F1","C9900013173",640,1050),("C1","C19702",890,1050),("U2","C18673",1140,1050),("L1","C52196373",1390,1050),
 ("D2","C2943878",140,870),("C2","C15850",390,870),("R2","C25803",640,870),("R3","C22793",890,870),("C3","C15849",1140,870),("R4","C25804",1390,870),
 ("C4","C15849",140,690),("R5","C25804",390,690),("C5","C15849",640,690),("R6","C25804",890,690),("R7","C25804",1140,690),("C6","C14663",1390,690),
 ("C7","C44369",140,510),("C8","C44369",390,510),("C9","C14663",640,510),("Q2","C700953",890,510),("R8","C22775",1140,510),("R9","C25804",1390,510),
 ("C10","C14663",140,330),("U1","C5299908",390,330),("C11","C14663",640,330),("R10","C22775",890,330),("D1","C2931736",1140,330),
 # 连接器
 ("J1","C9900004348",140,170),("J2","C9900004348",300,170),("J3","C9900004258",460,170),("J4","C9900017328",620,170),
]
items = [{"des":d,"cid":c,"x":x,"y":y} for (d,c,x,y) in comp]
(base/"layout5.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")

js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3');
const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};

const old = ['Q1','R1','F1','C1','U2','L1','D2','C2','R2','R3','C3','R4','C4','R5','C5','R6','R7','C6','C7','C8','C9','Q2','R8','R9','C10','U1','C11','R10','D1'];
let removed = 0;
for (const d of old) {{
  const g = await eda.sch_SourcePrimitiveComponent.get({{ ...id, designator: d }});
  if (!g.ok) continue;
  const r = await eda.sch_SourcePrimitiveComponent.remove({{ ...id, primitiveId: g.value.primitiveId, withWires: true }});
  if (r.ok) removed++;
}}
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w1', 1500, r));

let placed = 0; const fails = [];
for (const it of items) {{
  const q = await eda.lib_Device.searchByProperties({{ supplierId: it.cid }}, undefined, undefined, undefined, 1, 1);
  const dev = (q||[])[0];
  if (!dev) {{ fails.push({{d: it.des, e:'not found'}}); continue; }}
  const res = await eda.sch_SourcePrimitiveComponent.add({{
    ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
    name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0 }});
  if (res.ok) placed++; else fails.push({{ d: it.des, e: res.error && res.error.code }});
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ removed, placed, total: items.length, fails }};
'''
(base/"rebuild7.js").write_text(js, encoding="utf-8")
print("items:", len(items))
