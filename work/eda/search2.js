const out = {};
const queries = [
  [{ value: '10uF', supplierFootprint: '0402' }],
  [{ value: '100nF', supplierFootprint: '0402' }],
  [{ value: '10kΩ', supplierFootprint: '0402' }],
];
for (const [q] of queries) {
  const key = JSON.stringify(q);
  try {
    const r = await eda.lib_Device.searchByProperties(q, undefined, undefined, undefined, 8, 1);
    out[key] = (r || []).slice(0,8).map(x => ({n: x.name, sid: x.otherProperty && x.otherProperty['Supplier Part'], sp: x.otherProperty && x.otherProperty['Supplier Footprint'], fp: x.footprintName || '', v: x.otherProperty && x.otherProperty['Value']}));
  } catch(e) { out[key] = 'ERR ' + String(e).slice(0,200); }
}
return out;
