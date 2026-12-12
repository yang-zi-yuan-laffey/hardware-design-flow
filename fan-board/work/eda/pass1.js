const tries = [
  { value: '10kΩ', supplierFootprint: '0603' },
  { value: '100kΩ', supplierFootprint: '0603' },
  { value: '100nF', supplierFootprint: '0603' },
];
const out = [];
for (const props of tries) {
  try {
    const r = await eda.lib_Device.searchByProperties(props, undefined, undefined, undefined, 3, 1);
    out.push({ props, hits: (r||[]).map(x => ({ id: x.supplierId || (x.otherProperty && x.otherProperty['Supplier Part']), name: x.name, mfr: x.manufacturer })) });
  } catch (e) {
    out.push({ props, error: String(e && e.code || '') + ' ' + String(e && e.message || e) });
  }
}
return out;