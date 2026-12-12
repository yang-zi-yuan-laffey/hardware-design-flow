import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
pins = json.loads((base/"pins8.json").read_text(encoding="utf-8-sig"))
lst = pins if isinstance(pins, list) else pins["value"]
by = {x["d"]: x for x in lst}

# 重接：C10.2 -> GND（注意用不同长度避开吸附），C11.1 -> V5，C11.2 -> GND
items = []
c10 = by["C10"]; cx, cy = c10["x"], c10["y"]
p2 = next(p for p in c10["pins"] if p["n"]=="2")
items.append({"des":"C10","pin":"2","net":"GND","x1":p2["x"],"y1":p2["y"],"x2":p2["x"]+50,"y2":p2["y"]})

c11 = by["C11"]; cx, cy = c11["x"], c11["y"]
for pin in c11["pins"]:
    net = "V5" if pin["n"]=="1" else "GND"
    dx = 1 if pin["x"]>cx else (-1 if pin["x"]<cx else 0)
    L = 40
    items.append({"des":"C11","pin":pin["n"],"net":net,"x1":pin["x"],"y1":pin["y"],"x2":pin["x"]+dx*L,"y2":pin["y"]})

js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
// 删除 C10.2 的错误线（net 标成 V5 那条）
let del = await eda.sch_SourcePrimitiveWire.remove({{ ...id, primitiveId: '9b60ea2224d23938' }});
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 800, r));
const out = [{{ removed: del.ok }}];
for (const it of items) {{
  const a = await eda.sch_SourcePrimitiveWire.add({{ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net }});
  const b = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{ ...id, net: it.net, x: it.x2, y: it.y2 }});
  out.push({{ d: it.des, p: it.pin, net: it.net, wire: a.ok, label: b.ok }});
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return out;
'''
(base/"fix_c10c11.js").write_text(js, encoding="utf-8")
print("items:", len(items))
