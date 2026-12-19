const plan = [{"d": "C4", "x": 39.4, "y": -86.6, "r": 90}, {"d": "R4", "x": 39.4, "y": -144.5, "r": 90}, {"d": "C7", "x": 39.4, "y": -202.4, "r": 90}, {"d": "C5", "x": 90.6, "y": -86.6, "r": 90}, {"d": "R5", "x": 90.6, "y": -144.5, "r": 90}, {"d": "C8", "x": 90.6, "y": -202.4, "r": 90}, {"d": "R6", "x": 153.5, "y": -86.6, "r": 90}, {"d": "R7", "x": 153.5, "y": -144.5, "r": 90}, {"d": "C6", "x": 153.5, "y": -202.4, "r": 90}, {"d": "F1", "x": 271.7, "y": -66.9, "r": 0}, {"d": "R1", "x": 196.9, "y": -74.8, "r": 0}, {"d": "Q1", "x": 405.5, "y": -90.6, "r": 0}, {"d": "C1", "x": 200.8, "y": -126.0, "r": 90}, {"d": "L1", "x": 259.8, "y": -137.8, "r": 0}, {"d": "D2", "x": 326.8, "y": -181.1, "r": 90}, {"d": "C10", "x": 192.9, "y": -189.0, "r": 0}, {"d": "U2", "x": 405.5, "y": -208.7, "r": 0}, {"d": "C2", "x": 354.3, "y": -287.4, "r": 0}, {"d": "C3", "x": 425.2, "y": -291.3, "r": 0}, {"d": "R2", "x": 271.7, "y": -232.3, "r": 0}, {"d": "R3", "x": 271.7, "y": -255.9, "r": 0}, {"d": "U1", "x": 181.1, "y": -338.6, "r": 0}, {"d": "C11", "x": 283.5, "y": -342.5, "r": 90}, {"d": "R10", "x": 283.5, "y": -405.5, "r": 90}, {"d": "R8", "x": 204.7, "y": -429.1, "r": 0}, {"d": "R9", "x": 141.7, "y": -431.1, "r": 0}, {"d": "Q2", "x": 78.7, "y": -494.1, "r": 0}, {"d": "D1", "x": 236.2, "y": -468.5, "r": 0}, {"d": "C9", "x": 181.1, "y": -531.5, "r": 0}];
const pads = [{"id": "a63dd7e01c2ee74f", "x": 47.2, "y": -35.4}, {"id": "dcc24e7551c27af2", "x": 98.4, "y": -35.4}, {"id": "d8bcfc994173e8bb", "x": 141.7, "y": -35.4}, {"id": "fb4f7b0fb51db11a", "x": 189.0, "y": -35.4}, {"id": "7654a4441a4b0dd0", "x": 47.2, "y": -565.0}, {"id": "b617f2a9df11388c", "x": 94.5, "y": -565.0}, {"id": "6f4b39959a2abfe9", "x": 141.7, "y": -565.0}, {"id": "3cfbfa614b84458a", "x": 259.8, "y": -565.0}, {"id": "b6b9e321f22d6b18", "x": 307.1, "y": -565.0}, {"id": "798e9ff7c21af9a3", "x": 354.3, "y": -565.0}, {"id": "67b324266e7660af", "x": 401.6, "y": -565.0}];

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
