const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const s = JSON.stringify(comps[0]);
return { n: comps.length, first: s.slice(0, 1200) };
