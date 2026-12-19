import json, pathlib
p=r"D:\大肥鱼工作区\circuit\work\eda\A6_plan.json"
plan=json.load(open(p)); plan["R9"]=[8.5,16.8,0]; json.dump(plan,open(p,"w"))
S=39.3701
js="const plan=[{d:'R9',x:%s,y:%s,r:0}];\n" % (round(8.5*S,1), round(-16.8*S,1))
js+="""
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const c=comps.find(x=>x.designator==='R9');
const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:plan[0].x,y:plan[0].y});
return !!r;
"""
pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\A6b_r9.js").write_text(js,encoding="utf-8")
