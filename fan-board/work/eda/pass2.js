const tries = [
  { value: '10kΩ', supplierFootprint: '0603' },
  { value: '100kΩ', supplierFootprint: '0603' },
  { value: '100Ω', supplierFootprint: '0603' },
];
const out = [];
for (const props of tries) {
  try {
    const r = await eda.lib_Device.searchByProperties(props, undefined, undefined, undefined, 20, 1);
    const basics = (r||[]).filter(x => x.otherProperty && x.otherProperty['JLCPCB Part Class'] === 'Basic Part')
      .map(x => ({ id: x.otherProperty['Supplier Part'], name: x.name, mfr: x.manufacturer }));
    out.push({ props: props.value, total: (r||[]).length, basics: basics.slice(0,3) });
  } catch (e) {
    out.push({ props, error: String(e && e.message || e) });
  }
}
return out;