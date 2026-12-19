import json, pathlib
S=39.3701
plan=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A2_plan.json"))
pads=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A2_pads.json"))
ids={'SPK_A':'a63dd7e01c2ee74f','SPK_B':'dcc24e7551c27af2','VBAT':'d8bcfc994173e8bb','J2GND':'fb4f7b0fb51db11a','V5':'7654a4441a4b0dd0','FAN_M':'b617f2a9df11388c','TACH':'6f4b39959a2abfe9','J4GND':'3cfbfa614b84458a','SWIO':'b6b9e321f22d6b18','TX':'798e9ff7c21af9a3','RX':'67b324266e7660af'}
rows=[{"d":k,"x":round(v[0]*S,1),"y":round(-v[1]*S,1),"r":0} for k,v in plan.items()]
prow=[{"id":ids[k],"x":round(v[0]*S,1),"y":round(-v[1]*S,1)} for k,v in pads.items()]
js="const plan="+json.dumps(rows)+";\nconst pads="+json.dumps(prow)+";\n"
js+="""
const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const bad=[]; let moved=0;
for(const p of plan){ const c=byD[p.d]; if(!c){bad.push(p.d);continue;} const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:p.x,y:p.y,rotation:p.r}); if(r) moved++; else bad.push(p.d); }
let pm=0; const pbad=[];
for(const p of pads){ try{ const r=await eda.pcb_PrimitivePad.modify(p.id,{x:p.x,y:p.y}); if(r) pm++; else pbad.push(p.id);}catch(e){pbad.push(p.id);} }
return {moved,pm,bad,pbad};
"""
pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\A2_apply.js").write_text(js, encoding="utf-8")
print("written")
