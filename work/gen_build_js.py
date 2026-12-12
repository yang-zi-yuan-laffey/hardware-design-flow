import json, pathlib

# 位号, 立创编号, 列, 行
items = [
 ("Q1","C5122001",0,0), ("R1","C25803",1,0), ("F1","C9900013173",2,0), ("C1","C19702",3,0),
 ("U2","C18673",0,1), ("L1","C52196373",1,1), ("D2","C2943878",2,1), ("C2","C15850",3,1),
 ("R2","C25803",0,2), ("R3","C22793",1,2), ("C3","C15849",2,2), ("C4","C15849",3,2),
 ("R4","C25804",0,3), ("R5","C25804",1,3), ("C5","C15849",2,3), ("C6","C14663",3,3),
 ("R6","C25804",0,4), ("R7","C25804",1,4), ("C7","C44369",2,4), ("C8","C44369",3,4),
 ("U1","C5299908",0,5), ("Q2","C700953",2,5), ("R8","C22775",3,5),
 ("R9","C25804",0,6), ("D1","C2931736",1,6), ("C9","C15850",2,6), ("C10","C14663",3,6),
 ("C11","C14663",0,7), ("R10","C22775",1,7),
]
layout = [{"des": d, "cid": c, "x": 300 + col*600, "y": 300 + row*500} for (d,c,col,row) in items]

js = f'''
const items = {json.dumps(layout, ensure_ascii=False)};
const p = await eda.dmt_Project.getCurrentProjectInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const sch = schs[0];
const page = sch.page[0];
const projectId = p ? p.uuid : null;
if (!projectId) return {{ error: 'no projectId' }};
const id = {{ projectId, schematicName: sch.name, pageName: page.name }};

const results = [];
for (const it of items) {{
  try {{
    const r = await eda.lib_Device.searchByProperties({{ supplierId: it.cid }}, undefined, undefined, undefined, 1, 1);
    const dev = (r||[])[0];
    if (!dev) {{ results.push({{ des: it.des, error: 'device not found' }}); continue; }}
    const res = await eda.sch_SourcePrimitiveComponent.add({{
      ...id, libraryUuid: '0819f05c4eef4c71ace90d822a990e87',
      name: dev.name, x: it.x, y: it.y, designator: it.des, rotation: 0,
    }});
    results.push({{ des: it.des, name: dev.name, ok: res.ok, err: res.ok ? null : res.error }});
  }} catch (e) {{
    results.push({{ des: it.des, error: String(e && e.message || e) }});
  }}
}}
const okCount = results.filter(r => r.ok).length;
return {{ total: items.length, ok: okCount, fails: results.filter(r => !r.ok) }};
'''

out = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda\build_components.js")
out.write_text(js, encoding="utf-8")
print("written", out, len(js), "chars")
