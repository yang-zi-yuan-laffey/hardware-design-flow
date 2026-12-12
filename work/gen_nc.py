import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
NC = {
 "U2":["6"], "U1":["1","2","3","5","7","8","9","12","13","14","16","18"],
 "J1":["3","4"], "J2":["3","4"], "J3":["3","4","5"], "J4":["1"],
}
js = f'''
const NC = {json.dumps(NC, ensure_ascii=False)};
const projectId = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs.find(s => s.name === 'Schematic3'); const page = sch.page[0];
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};
let ok = 0; const fails = [];
for (const [des, nums] of Object.entries(NC)) {{
  const g = await eda.sch_SourcePrimitiveComponent.get({{ ...id, designator: des }});
  if (!g.ok) {{ fails.push({{des, e:'get fail'}}); continue; }}
  const pid = g.value.primitiveId;
  for (const n of nums) {{
    const pin = (g.value.pins||[]).find(p => p.pinNumber === n);
    if (!pin) {{ fails.push({{des, n, e:'pin not found'}}); continue; }}
    const r = await eda.sch_SourcePin.setNoConnect({{ ...id, primitiveId: pid, pinId: pin.pinId, noConnect: true }});
    if (r.ok) ok++; else fails.push({{des, n, e: r.error && r.error.code}});
  }}
}}
await eda.sch_SourceDocument.waitForPersistReady({{ projectId }}).catch(()=>{{}});
return {{ ok, total: {sum(len(v) for v in NC.values())}, fails }};
'''
(base/"set_nc.js").write_text(js, encoding="utf-8")
print("目标:", sum(len(v) for v in NC.values()))
