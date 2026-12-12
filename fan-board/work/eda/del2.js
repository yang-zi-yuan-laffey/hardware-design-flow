const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const dump = (schs||[]).map(s => ({ name: s.name, uuid: s.uuid }));
const target = (schs||[]).find(s => s.name === 'Schematic2');
let deleted = null;
if (target && target.uuid) deleted = await eda.dmt_Schematic.deleteSchematic(target.uuid);
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1200, r));
const after = await eda.dmt_Schematic.getAllSchematicsInfo();
return { before: dump, deleted, after: (after||[]).map(s => s.name) };