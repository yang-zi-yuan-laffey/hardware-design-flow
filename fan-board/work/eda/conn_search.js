const qs = ['2.54 1x2','HDR 2P','卧式插座 2P','排针 5P'];
const out = [];
for (const q of qs) {
  try {
    const r = await eda.lib_Device.search(q, undefined, undefined, undefined, 4, 1);
    out.push({ q, hits: (r||[]).map(x => ({ id: (x.otherProperty&&x.otherProperty['Supplier Part'])||x.supplierId, name: x.name, fp: x.otherProperty&&x.otherProperty['Supplier Footprint'] })) });
  } catch(e) { out.push({ q, error: String(e&&e.message||e) }); }
}
return out;