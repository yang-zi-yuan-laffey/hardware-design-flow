const r = await eda.lib_Device.searchByProperties({ supplierId: 'C25804' });
const x = r[0];
return { keys: Object.keys(x), dump: JSON.parse(JSON.stringify(x)) };