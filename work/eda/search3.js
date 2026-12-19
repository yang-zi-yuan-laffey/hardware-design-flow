const r = await eda.lib_Device.searchByProperties({ value: '10uF', supplierFootprint: '0402' }, undefined, undefined, undefined, 3, 1);
return r.slice(0,2).map(x => ({name: x.name, sid: x.otherProperty && x.otherProperty['Supplier Part'], op: x.otherProperty}));
