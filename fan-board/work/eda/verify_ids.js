const ids = ['C25804','C25803','C22775','C15849','C14663','C1523','C19702','C15850'];
const out = [];
for (const id of ids) {
  try {
    const r = await eda.lib_Device.searchByProperties({ supplierId: id }, undefined, undefined, undefined, 1, 1);
    const x = (r||[])[0];
    if (!x) { out.push({ id, found: false }); continue; }
    out.push({ id, found: true, name: x.name, mfr: x.manufacturer, value: x.otherProperty && x.otherProperty['Value'], fp: x.otherProperty && x.otherProperty['Supplier Footprint'], cls: x.otherProperty && x.otherProperty['JLCPCB Part Class'] });
  } catch (e) { out.push({ id, error: String(e && e.message || e) }); }
}
return out;