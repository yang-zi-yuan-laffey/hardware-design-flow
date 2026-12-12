const r = await eda.dmt_Schematic.createSchematic('Schematic1');
await new Promise(res => eda.sys_Timer.setTimeoutTimer('w'+Math.random(), 1500, res));
const pages = await eda.dmt_Schematic.getAllSchematicPagesInfo();
return { created: r, pages: pages ? pages.map(p => ({ name: p.name, title: p.title })) : null };