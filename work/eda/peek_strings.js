let strs = null;
try { strs = await eda.pcb_PrimitiveString.getAll(); } catch(e) { return 'ERR ' + String(e).slice(0,200); }
if (!strs) return 'null';
const sample = strs.slice(0,5).map(s => ({t:s.text||s.content||s.string, size:s.fontSize||s.size, layer:s.layer, x:s.x, y:s.y}));
return {n: strs.length, sample, keys: Object.keys(strs[0]||{}).slice(0,20)};
