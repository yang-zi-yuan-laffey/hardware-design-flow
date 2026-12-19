const ids = ['C36626211','C5137499','C513772','C6594353','C2096413','C851816','C82865','C2076881','C207015'];
let r;
try { r = await eda.lib_Device.getByLcscIds(ids); } catch(e) { return 'ERR ' + String(e).slice(0,300); }
let arr = Array.isArray(r) ? r : (r && r.value) ? r.value : r;
if (!Array.isArray(arr)) return {type: typeof r, keys: Object.keys(r || {}).slice(0,20)};
return arr.map(x => ({n: x.name, sid: (x.otherProperty && x.otherProperty['Supplier Part']) || x.supplierId, op: x.otherProperty}));
