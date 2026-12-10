const r = await eda.lib_Device.search('10k 0603', undefined, undefined, undefined, 5, 1);
if (!r || !r.length) return { error: 'empty' };
return {
  count: r.length,
  keys: Object.keys(r[0]),
  items: r.slice(0,3).map(x => ({
    name: x.name, uuid: x.uuid, supplierId: x.supplierId,
    libraryUuid: x.libraryUuid, displayTitle: x.displayTitle,
    symbolUuid: x.symbolUuid, symbolName: x.symbolName,
  })),
};