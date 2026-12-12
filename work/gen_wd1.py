import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
items = [
 {"des":"D1","pin":"1","net":"V5","x1":1120,"y1":330,"x2":1086,"y2":330},
 {"des":"D1","pin":"2","net":"FAN_M","x1":1160,"y1":330,"x2":1194,"y2":330},
]
(base/"wire_d1.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
const out=[];
for (const it of items) {{
  const a = await eda.sch_SourcePrimitiveWire.add({{ ...id, line: [[it.x1,it.y1],[it.x2,it.y2]], net: it.net }});
  const b = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{ ...id, net: it.net, x: it.x2, y: it.y2 }});
  out.push({{pin:it.pin, wire:a.ok, label:b.ok}});
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return out;
'''
(base/"wire_d1.js").write_text(js, encoding="utf-8")
print("ok")
