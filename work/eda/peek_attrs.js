let a = null; try { a = await eda.pcb_PrimitiveAttribute.getAll(); } catch(e) { return 'ERR ' + String(e).slice(0,200); }
if (!a) return 'null';
const hit = a.filter(x => JSON.stringify(x).includes('"R1"') || JSON.stringify(x).includes('R1'));
return {n: a.length, sample: hit.slice(0,3)};
