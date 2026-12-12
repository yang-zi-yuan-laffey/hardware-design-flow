const qs = ['0603WAF1372T5E','0603B102K500NT','2.2uH 3x3','0.5A 1206 自恢复保险丝'];
const out = [];
for (const q of qs) {
  try {
    const r = await eda.lib_Device.search(q, undefined, undefined, undefined, 5, 1);
    out.push({ q, hits: (r||[]).map(x => ({
      id: (x.otherProperty && x.otherProperty['Supplier Part']) || x.supplierId,
      name: x.name,
      fp: x.otherProperty && x.otherProperty['Supplier Footprint'],
      val: x.otherProperty && x.otherProperty['Value'],
      cls: x.otherProperty && x.otherProperty['JLCPCB Part Class'],
    })) });
  } catch (e) { out.push({ q, error: String(e && e.message || e) }); }
}
return out;