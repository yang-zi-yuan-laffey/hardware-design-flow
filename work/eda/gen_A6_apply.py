import json, pathlib
S=39.3701
plan=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A6_plan.json"))
rows=[{"d":k,"x":round(v[0]*S,1),"y":round(-v[1]*S,1),"r":v[2]} for k,v in plan.items()]
js="const plan="+json.dumps(rows)+";\n"+"""
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const bad=[]; let moved=0;
for(const p of plan){ const c=byD[p.d]; if(!c){bad.push(p.d);continue;} const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:p.x,y:p.y,rotation:p.r}); if(r) moved++; else bad.push(p.d); }
return {moved,bad,count:comps.length};
"""
pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\A6_apply.js").write_text(js, encoding="utf-8")
print("written")
