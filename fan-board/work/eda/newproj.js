const uuid = await eda.dmt_Project.createProject('fan_board', 'fanboard', undefined, undefined, '手机风扇调试板', undefined, 'eprj3');
if (!uuid) return { error: 'create failed' };
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w1', 2000, r));
await eda.dmt_Schematic.createSchematic();
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w2', 1500, r));
const pages = await eda.dmt_Schematic.getAllSchematicPagesInfo();
const p = await eda.dmt_Project.getCurrentProjectInfo();
return { project: p.friendlyName, uuid, pages: pages.map(x => x.name) };