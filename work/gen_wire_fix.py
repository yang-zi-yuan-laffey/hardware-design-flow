import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
items = json.loads((base/"wires.json").read_text(encoding="utf-8-sig"))
pins = json.loads((base/"pins.json").read_text(encoding="utf-8-sig"))["value"]
by_des = {x["d"]: x for x in pins}

fixed = []
for it in items:
    info = by_des[it["des"]]
    cx, cy = info["x"], info["y"]
    px, py = it["x1"], it["y1"]
    dx = 1 if px > cx else (-1 if px < cx else 0)
    dy = 1 if py > cy else (-1 if py < cy else 0)
    # 斜向 → 只走水平
    if dx != 0 and dy != 0:
        length = 60 if it["des"] != "U1" else 60 + 25 * 3
        fixed.append({**it, "x2": px + dx*length, "y2": py})
print("需修补:", len(fixed))
(base/"wires_fix.json").write_text(json.dumps(fixed, ensure_ascii=False), encoding="utf-8")

js = f'''
const items = {json.dumps(fixed, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
let wireOk = 0, labelOk = 0; const fails = [];
for (const it of items) {{
  const w = await eda.sch_SourcePrimitiveWire.add({{ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net }});
  if (w.ok) wireOk++; else fails.push({{ des: it.des, pin: it.pin, err: w.error }});
  const l = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{ ...id, net: it.net, x: it.x2, y: it.y2 }});
  if (l.ok) labelOk++;
}}
try {{ await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}); }} catch (e) {{}}
return {{ total: items.length, wires: wireOk, labels: labelOk, fails }};
'''
(base/"build_wires_fix.js").write_text(js, encoding="utf-8")
print("js written")
