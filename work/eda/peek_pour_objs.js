let pours = null;
try { pours = await eda.pcb_PrimitivePour.getAll(); } catch(e) { return 'ERR '+String(e).slice(0,200); }
if (!pours) return 'null';
const out = pours.map(p => { const o = {}; for (const k of Object.keys(p)) { if (typeof p[k] !== 'object' || p[k]===null) o[k]=p[k]; else o[k]=(Array.isArray(p[k])? '[array '+p[k].length+']' : '[obj keys:'+Object.keys(p[k]).slice(0,12).join(',')+']'); } return o; });
return out;
