let out = {};
for (const k of ['0402 10uF 10V', '0402 100nF 50V']) {
  try {
    const r = await eda.lib_Device.search(k, undefined, undefined, undefined, 6, 1);
    out[k] = (r || []).slice(0,6).map(x => ({n: x.name, sid: x.supplierId, fp: x.footprint && (x.footprint.name || x.footprint.title || '') , keys: Object.keys(x).slice(0,12)}));
  } catch(e) { out[k] = 'ERR ' + e; }
}
return out;
