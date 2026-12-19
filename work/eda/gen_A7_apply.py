import json, pathlib
p=r"D:\大肥鱼工作区\circuit\work\eda\A7_plan.json"
plan=json.load(open(p)); plan["F1"]=[15.0,3.2,90]; json.dump(plan,open(p,"w"))
S=39.3701
js="const plan=[{d:'F1',x:%s,y:%s,r:90},{d:'R1',x:%s,y:%s,r:-90}];\n" % (round(15.0*S,1), round(-3.2*S,1), round(12.0*S,1), round(-1.7*S,1))
js+="""
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const out=[];
for(const p of plan){ const c=byD[p.d]; const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:p.x,y:p.y,rotation:p.r}); out.push([p.d,!!r]); }
return out;
"""
pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\A7_apply.js").write_text(js,encoding="utf-8")
