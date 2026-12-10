const r = await eda.lib_Device.searchByProperties({ supplierId: 'C25804' });
if (!r || !r.length) return { error: 'empty', got: r };
const x = r[0];
return { count: r.length, item: { name: x.name, supplierId: x.supplierId, libraryUuid: x.libraryUuid, symbolUuid: x.symbolUuid, footprintName: x.footprintName } };