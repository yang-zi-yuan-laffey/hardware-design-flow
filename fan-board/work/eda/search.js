const groups = await eda.lib_Device.batchSearchDevices({
  queries: [{ wd: '10k 0603', limit: 3 }],
});
if (!groups || !groups.length) return { error: 'no result' };
const g = groups[0];
const d = g.devices[0];
return {
  total: g.total,
  wd: g.wd,
  keys: Object.keys(d),
  sample: {
    uuid: d.uuid,
    displayTitle: d.displayTitle,
    name: d.name,
    libraryUuid: d.libraryUuid,
    symbolKeys: d.symbol ? Object.keys(d.symbol) : null,
    symbol: d.symbol ? { uuid: d.symbol.uuid, name: d.symbol.name, libraryUuid: d.symbol.libraryUuid, displayTitle: d.symbol.displayTitle } : null,
    footprint: d.footprint ? { uuid: d.footprint.uuid, name: d.footprint.name } : null,
  },
};