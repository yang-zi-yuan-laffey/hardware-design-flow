await new Promise(r => eda.sys_Timer.setTimeoutTimer('libwait', 4000, r));
const queries = ['AO3401A','AO3400A','FP6291','B5819W','BAT54','CH32V003F4U6'];
const out = [];
for (const q of queries) {
  try {
    const r = await eda.lib_Device.search(q, undefined, undefined, undefined, 4, 1);
    out.push({ q, hits: (r||[]).map(x => ({ id: x.supplierId, name: x.name, mfr: x.manufacturer })) });
  } catch (e) {
    out.push({ q, error: String(e && e.message || e) });
  }
}
return out;