const uuid = await eda.dmt_Project.createSchematic('Schematic1');
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w'+Math.random(), 1500, r));
const pages = await eda.dmt_Schematic.getAllSchematicPagesInfo();
return { created: uuid, pages: pages ? pages.map(p => ({ name: p.name, title: p.title })) : null };