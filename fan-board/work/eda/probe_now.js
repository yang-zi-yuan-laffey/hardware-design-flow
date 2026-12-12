await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 6000, r));
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const p = await eda.dmt_Project.getCurrentProjectInfo();
return { project: p ? p.friendlyName : null, schematics: (schs||[]).map(s => s.name) };