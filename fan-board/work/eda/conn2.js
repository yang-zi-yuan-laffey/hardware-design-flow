await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 3000, r));
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const qs = ['2.54 1x2','HDR 2P','排针 5P','XH2.54 3P'];
const out = { schematics: (schs||[]).map(s=>s.name) };
const res = [];
for (const q of qs) {
  try {
    const r = await eda.lib_Device.search(q, undefined, undefined, undefined, 4, 1);
    res.push({ q, hits: (r||[]).map(x => ({ id: (x.otherProperty&&x.otherProperty['Supplier Part'])||x.supplierId, name: x.name, fp: x.otherProperty&&x.otherProperty['Supplier Footprint'] })) });
  } catch(e) { res.push({ q, error: String(e&&e.message||e) }); }
}
out.search = res;
return out;