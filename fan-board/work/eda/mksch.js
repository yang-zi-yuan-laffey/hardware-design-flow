const p = await eda.dmt_Project.getCurrentProjectInfo();
if (!p) return { error: 'no current project' };
const schUuid = await eda.dmt_Schematic.createSchematic();
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1500, r));
const pages = await eda.dmt_Schematic.getAllSchematicPagesInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
return { project: p.friendlyName, schUuid, schematics: schs.map(s => s.name), pages: pages.map(x => x.name) };