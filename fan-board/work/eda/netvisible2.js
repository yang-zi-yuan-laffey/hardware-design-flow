await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 6000, r));
const out = {};
try { out.ready = await eda.dmt_Project.waitForReady(undefined, 20000); } catch(e) { out.readyErr = String(e && e.message); }
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w2', 2000, r));
try { const s = await eda.dmt_Schematic.getAllSchematicsInfo(); out.schematics = (s||[]).map(x=>x.name); } catch(e) { out.schErr = String(e && e.message); }
let net = '';
try { net = await eda.sch_Netlist.getNetlist('Protel2'); } catch(e) { net = 'ERR:' + (e && e.message); }
out.netLen = (net||'').length;
out.netHead = (net||'').slice(0, 400);
return out;