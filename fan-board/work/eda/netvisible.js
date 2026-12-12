await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 4000, r));
let net = '';
try { net = await eda.sch_Netlist.getNetlist('Protel2'); } catch(e) { net = 'ERR:' + (e && e.message); }
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
return { len: (net||'').length, head: (net||'').slice(0,300), schematics: schs.map(s=>s.name) };