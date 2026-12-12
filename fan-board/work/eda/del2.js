const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const old = schs.find(s => s.name === 'Schematic2');
let del = null;
if (old) del = await eda.dmt_Schematic.deleteSchematic(old.uuid);
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1500, r));
const after = await eda.dmt_Schematic.getAllSchematicsInfo();
return { deleted: del, remaining: (after||[]).map(s=>s.name) };