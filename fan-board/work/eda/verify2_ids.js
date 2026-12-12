const ids = ['C15127','C5122001','C700953','C18673','C2943878','C2931736','C52196373','C9900013173'];
const out = [];
for (const id of ids) {
  try {
    const r = await eda.lib_Device.searchByProperties({ supplierId: id }, undefined, undefined, undefined, 1, 1);
    const x = (r||[])[0];
    if (!x) { out.push({ id, found: false }); continue; }
    const p = x.otherProperty || {};
    out.push({ id, name: x.name, mfr: x.manufacturer, fp: p['Supplier Footprint'], cls: p['JLCPCB Part Class'], desc: (p['Description']||'').slice(0,50) });
  } catch (e) { out.push({ id, error: String(e && e.message || e) }); }
}
return out;