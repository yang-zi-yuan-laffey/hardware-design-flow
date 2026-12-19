import json, pathlib
res = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\pack_result.json").read_text())
S=39.3701
rows=[{"d":k,"x":round(v[0]*S,1),"y":round(-v[1]*S,1),"r":v[2]} for k,v in res.items()]
js = "const plan=" + json.dumps(rows) + ";\n"
js += """
const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD = {}; for (const c of comps) byD[c.designator] = c;
const bad=[];
for (const p of plan) { const c=byD[p.d]; if(!c){bad.push(p.d+' missing');continue;}
  const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:p.x,y:p.y,rotation:p.r}); if(!r) bad.push(p.d); }
// 丝印位号字号：45 -> 18
const attrs = await eda.pcb_PrimitiveAttribute.getAll();
let changed=0;
for (const a of attrs) { if (a.key==='Designator') { try { const r=await eda.pcb_PrimitiveAttribute.modify(a.primitiveId,{fontSize:18}); if(r) changed++; } catch(e){} } }
return {n:plan.length, bad, attrChanged:changed};
"""
pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\apply_placement2.js").write_text(js, encoding="utf-8")
print("ok", len(rows))
