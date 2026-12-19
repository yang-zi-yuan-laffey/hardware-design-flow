const out = {};
const devs = await eda.lib_Device.getByLcscIds(['C207015']);
out.f1 = devs.map(d => ({n: d.name, u: d.libraryUuid, op: d.otherProperty}));
let r = null;
try { r = await eda.lib_Device.searchByProperties({ partNumber: 'PIM201610S2R2MBCA' }, undefined, undefined, undefined, 10, 1); } catch(e) { out.err = String(e).slice(0,200); }
out.l1 = (r || []).slice(0,10).map(x => ({n: x.name, sid: x.otherProperty && x.otherProperty['Supplier Part'], op: x.otherProperty && {v: x.otherProperty['Value'], cls: x.otherProperty['JLCPCB Part Class'], fp: x.otherProperty['Supplier Footprint']}}));
return out;
