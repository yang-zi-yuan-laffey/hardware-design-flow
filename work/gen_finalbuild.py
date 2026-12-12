import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
ids=[]
for ln in lines:
    if ln.startswith('{"type":"WIRE"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        ids.append(json.loads(ln.split("||",1)[0]).get("id"))
wires = json.loads((base/"wires9.json").read_text(encoding="utf-8"))
js = f'''
const wireIds = {json.dumps(ids, ensure_ascii=False)};
const items = {json.dumps(wires, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
// 1) 移动 U1
const g = await eda.sch_SourcePrimitiveComponent.get({{ ...id, designator: 'U1' }});
let moved = false;
if (g.ok) moved = (await eda.sch_SourcePrimitiveComponent.update({{ ...id, primitiveId: g.value.primitiveId, x: 395, y: 250 }})).ok;
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w1', 1000, r));
// 2) 删旧线
let removed = 0;
for (const wid of wireIds) {{
  if ((await eda.sch_SourcePrimitiveWire.remove({{ ...id, primitiveId: wid }})).ok) removed++;
}}
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w2', 1200, r));
// 3) 重建
let w=0,l=0; const fails=[];
for (const it of items) {{
  const a = await eda.sch_SourcePrimitiveWire.add({{ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net }});
  if (a.ok) w++; else fails.push({{d:it.des,p:it.pin,e:a.error&&a.error.code}});
  const b = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{ ...id, net: it.net, x: it.x2, y: it.y2 }});
  if (b.ok) l++;
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ moved, removed, wires: w, labels: l, fails: fails.slice(0,5) }};
'''
(base/"final_build.js").write_text(js, encoding="utf-8")
print("待删导线:", len(ids), "待建:", len(wires))
