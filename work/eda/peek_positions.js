const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const rows = comps.map(c => ({d:c.designator, x:Math.round(c.x*10)/10, y:Math.round(c.y*10)/10, r:c.rotation})).sort((a,b)=>a.d<b.d?-1:1);
let outlineN = null;
try { const lines = await eda.pcb_PrimitiveLine.getAll(); outlineN = lines ? lines.length : null; } catch(e) { outlineN = 'ERR ' + String(e).slice(0,100); }
return {rows, outlineN};
