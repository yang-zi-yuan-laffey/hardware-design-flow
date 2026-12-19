import json, pathlib
S=39.3701
fixed = {"U1":(3.55,9.3,0),"C11":(5.95,8.4,90),"R10":(5.95,10.2,90),"Q2":(8.9,9.1,0),"D1":(8.9,11.45,0),"C9":(11.5,9.9,90),"R8":(8.3,12.7,0),"R9":(10.1,12.7,0)}
rows=[{"d":k,"x":round(v[0]*S,1),"y":round(-v[1]*S,1),"r":v[2]} for k,v in fixed.items()]
padmoves={"dcc24e7551c27af2":(2.5,0.9),"d8bcfc994173e8bb":(3.8,0.9),"fb4f7b0fb51db11a":(5.1,0.9),"7654a4441a4b0dd0":(1.2,14.2),"b617f2a9df11388c":(2.4,14.2),"6f4b39959a2abfe9":(3.6,14.2),"3cfbfa614b84458a":(6.6,14.2),"b6b9e321f22d6b18":(7.8,14.2),"798e9ff7c21af9a3":(9.0,14.2),"67b324266e7660af":(10.2,14.2)}
pads=[{"id":k,"x":round(v[0]*S,1),"y":round(-v[1]*S,1)} for k,v in padmoves.items()]
js="const plan="+json.dumps(rows)+";\nconst pads="+json.dumps(pads)+";\n"+"""
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const bad=[]; for(const p of plan){ const c=byD[p.d]; if(!c){bad.push(p.d);continue;} const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:p.x,y:p.y,rotation:p.r}); if(!r) bad.push(p.d); }
const pbad=[]; for(const p of pads){ const r=await eda.pcb_PrimitivePad.modify(p.id,{x:p.x,y:p.y}); if(!r) pbad.push(p.id); }
return {moved:plan.length,bad,pbad};
"""
pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\apply_fixed8.js").write_text(js, encoding="utf-8")
print("written")
