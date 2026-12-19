import json, pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\pad_plan.json")
pads = json.loads(p.read_text())
pads['VBAT']=(3.6,0.9); pads['J2GND']=(4.8,0.9)
p.write_text(json.dumps(pads))
plan = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\placement_plan.json").read_text())
S = 39.3701
rows = [{"d":d, "x": round(x*S,1), "y": round(-y*S,1), "r": r} for d,(x,y,r) in plan.items()]
ids = {'SPK_A':'a63dd7e01c2ee74f','SPK_B':'dcc24e7551c27af2','VBAT':'d8bcfc994173e8bb','J2GND':'fb4f7b0fb51db11a','V5p':'7654a4441a4b0dd0','FAN_Mp':'b617f2a9df11388c','TACH':'6f4b39959a2abfe9','J4GND':'3cfbfa614b84458a','SWIO':'b6b9e321f22d6b18','TX':'798e9ff7c21af9a3','RX':'67b324266e7660af'}
padrows = [{"id":ids[k], "x": round(v[0]*S,1), "y": round(-v[1]*S,1)} for k,v in pads.items()]
js = "const plan = " + json.dumps(rows) + ";\nconst pads = " + json.dumps(padrows) + ";\n"
js += """
const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD = {}; for (const c of comps) byD[c.designator] = c;
const res = [];
for (const p of plan) {
  const c = byD[p.d];
  if (!c) { res.push({d:p.d, err:'missing'}); continue; }
  try { const r = await eda.pcb_PrimitiveComponent.modify(c.primitiveId, { x: p.x, y: p.y, rotation: p.r }); res.push({d:p.d, ok: !!r}); }
  catch(e) { res.push({d:p.d, err: String(e).slice(0,120)}); }
}
const pres = [];
for (const p of pads) {
  try { const r = await eda.pcb_PrimitivePad.modify(p.id, { x: p.x, y: p.y }); pres.push({ok: !!r}); }
  catch(e) { pres.push({err: String(e).slice(0,120)}); }
}
return {n: res.length, bad: res.filter(r => !r.ok), padOk: pres.filter(r=>r.ok).length, padBad: pres.filter(r=>!r.ok)};
"""
pathlib.Path(r"D:\大肥鱼工作区\circuit\work\eda\apply_placement.js").write_text(js, encoding="utf-8")
print("js written", len(js))
