let err = null, uuid = null;
try { uuid = await eda.dmt_Schematic.createSchematic(); } catch(e) { err = String(e && e.message || e); }
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 1500, r));
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const pages = await eda.dmt_Schematic.getAllSchematicPagesInfo();
return { uuid, err, schematics: (schs||[]).map(s=>s.name), pages: (pages||[]).map(x=>x.name) };