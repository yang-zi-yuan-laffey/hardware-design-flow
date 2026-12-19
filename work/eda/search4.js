const specs = [
 ['10uF','0402'], ['1uF','0402'], ['100nF','0402'], ['1nF','0402'],
 ['100kΩ','0402'], ['10kΩ','0402'], ['100Ω','0402'], ['13.7kΩ','0402'],
];
const out = {};
for (const [val, fp] of specs) {
  let list = [];
  for (let pg = 1; pg <= 4; pg++) {
    try { const r = await eda.lib_Device.searchByProperties({ value: val, supplierFootprint: fp }, undefined, undefined, undefined, 20, pg); if (!r || !r.length) break; list = list.concat(r); } catch(e) { break; }
  }
  const seen = new Set();
  const rows = [];
  for (const x of list) {
    const op = x.otherProperty || {};
    const sid = op['Supplier Part'];
    if (seen.has(sid)) continue; seen.add(sid);
    const vr = op['Voltage Rating'] || '', tol = op['Tolerance'] || '', tc = op['Temperature Coefficient'] || '', cls = op['JLCPCB Part Class'] || '';
    rows.push({n: x.name, sid, vr, tol, tc, cls});
  }
  out[val] = rows.slice(0, 12);
}
return out;
