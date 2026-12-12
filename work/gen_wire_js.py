import json, pathlib

items = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda\wires.json").read_text(encoding="utf-8-sig"))

js = f'''
const items = {json.dumps(items, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0]; const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};

let wireOk = 0, labelOk = 0; const fails = [];
for (const it of items) {{
  try {{
    const w = await eda.sch_SourcePrimitiveWire.add({{
      ...id, line: [[it.x1, it.y1], [it.x2, it.y2]], net: it.net,
    }});
    if (w.ok) wireOk++; else fails.push({{ des: it.des, pin: it.pin, stage: 'wire', err: w.error }});
    const l = await eda.sch_SourcePrimitiveAttribute.addNetLabel({{
      ...id, net: it.net, x: it.x2, y: it.y2,
    }});
    if (l.ok) labelOk++; else fails.push({{ des: it.des, pin: it.pin, stage: 'label', err: l.error }});
  }} catch (e) {{
    fails.push({{ des: it.des, pin: it.pin, stage: 'exception', err: String(e && e.message || e) }});
  }}
}}
try {{ await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}); }} catch (e) {{}}
return {{ total: items.length, wires: wireOk, labels: labelOk, failCount: fails.length, fails: fails.slice(0, 10) }};
'''
out = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda\build_wires.js")
out.write_text(js, encoding="utf-8")
print("written", len(js))
