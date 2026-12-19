const out = {};
for (const k of ['PIM201610S2R2MBCA','PIM201610']) {
  try {
    const r = await eda.lib_Device.search(k, undefined, undefined, undefined, 10, 1);
    out[k] = (r||[]).slice(0,10).map(x => ({n: x.name, sid: x.otherProperty && x.otherProperty['Supplier Part'], fp: x.otherProperty && x.otherProperty['Supplier Footprint'], v: x.otherProperty && x.otherProperty['Value']}));
  } catch(e) { out[k] = 'ERR ' + String(e).slice(0,200); }
}
return out;
