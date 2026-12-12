import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
pins = json.loads((base/"pins4.json").read_text(encoding="utf-8-sig"))
if not isinstance(pins, list): pins = pins["value"]
c11 = next(x for x in pins if x["d"] == "C11")
cx, cy = c11["x"], c11["y"]
items = []
for pin in c11["pins"]:
    net = "V5" if pin["n"] == "1" else "GND"
    px, py = pin["x"], pin["y"]
    dx = 1 if px > cx else (-1 if px < cx else 0)
    dy = 1 if py > cy else (-1 if py < cy else 0)
    if dx != 0 and dy != 0: dy = 0
    if dx == 0 and dy == 0: dy = 1
    items.append({"des":"C11","pin":pin["n"],"net":net,"x1":px,"y1":py,"x2":px+dx*34,"y2":py+dy*34})
(base/"fix_c11.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[schs.length-1]; const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
const out = [];
for (const it of items) {{
  const a = await eda.sch_SourcePrimitiveWire.add({{ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net }});
  const b = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{ ...id, net: it.net, x: it.x2, y: it.y2 }});
  out.push({{ pin: it.pin, wire: a.ok, label: b.ok }});
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return out;
'''
(base/"fix_c11.js").write_text(js, encoding="utf-8")
print("ok")
