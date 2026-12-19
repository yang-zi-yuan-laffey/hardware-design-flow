const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const c = comps.find(x=>x.designator==='R1');
const k = Object.keys(c);
const sz = {}; for (const key of k) { if (/size|font|text|designator|name/i.test(key)) sz[key] = c[key]; }
return {keys: k, sz, op: c.otherProperty};
