import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
items = json.loads((base/"wires3.json").read_text(encoding="utf-8"))
js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3');
const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
let w = 0, l = 0; const fails = [];
for (const it of items) {{
  const a = await eda.sch_SourcePrimitiveWire.add({{ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net }});
  if (a.ok) w++; else fails.push({{ d: it.des, p: it.pin, e: a.error }});
  const b = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{ ...id, net: it.net, x: it.x2, y: it.y2 }});
  if (b.ok) l++;
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ total: items.length, wires: w, labels: l, fails: fails.slice(0,5) }};
'''
(base/"rebuild3_wires.js").write_text(js, encoding="utf-8")
print("ok")
