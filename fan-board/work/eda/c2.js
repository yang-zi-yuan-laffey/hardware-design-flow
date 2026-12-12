const p = await eda.dmt_Project.getCurrentProjectInfo();
if (!p) return { error: 'no project' };
await eda.dmt_Schematic.createSchematic();
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1500, r));
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const pages = await eda.dmt_Schematic.getAllSchematicPagesInfo();
return { project: p.friendlyName, schematics: schs.map(s=>s.name), pages: pages.map(x=>x.name) };