await eda.dmt_Project.waitForReady(undefined, 30000).catch(()=>false);
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 2500, r));
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const out = { schematics: (schs||[]).map(s=>s.name) };
const qs = ['XH2.54-2P','XH2.54-5P','排针2.54 5P'];
const res = [];
for (const q of qs) {
  try {
    const r = await eda.lib_Device.search(q, undefined, undefined, undefined, 4, 1);
    res.push({ q, hits: (r||[]).map(x => ({ id:(x.otherProperty&&x.otherProperty['Supplier Part'])||x.supplierId, name:x.name, fp:x.otherProperty&&x.otherProperty['Supplier Footprint'] })) });
  } catch(e){ res.push({q, error:String(e&&e.message||e)}); }
}
out.search = res;
return out;