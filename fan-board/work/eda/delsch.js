const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const target = schs.find(s => s.name === 'Schematic2');
let del = null;
if (target) del = await eda.dmt_Schematic.deleteSchematic(target.name);
await eda.dmt_Project.waitForReady();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1200, r));
const after = await eda.dmt_Schematic.getAllSchematicsInfo();
return { deleted: del, remaining: after.map(s => s.name) };