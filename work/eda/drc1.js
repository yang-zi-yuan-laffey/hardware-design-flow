let d = null, err = null;
try { d = await eda.pcb_Drc.check(true, false, true); } catch(e) { err = String(e).slice(0,300); }
if (err) return err;
if (!Array.isArray(d)) return {type: typeof d, v: d};
const s = JSON.stringify(d);
return {len: d.length, sample: d.slice(0, 30), totalChars: s.length};
