let consist = null;
try { consist = await eda.sch_Document.waitForAllDocsConsistent({ timeoutMs: 30000 }); } catch(e) { consist = String(e && e.message || e); }
await new Promise(r => eda.sys_Timer.setTimeoutTimer('w', 3000, r));
let txt = '';
try { txt = await eda.sch_Netlist.getNetlist('Protel2'); } catch(e) { txt = 'ERR:' + (e && e.message); }
let jl = '';
try { jl = await eda.sch_Netlist.getNetlist('JLCEDA'); } catch(e) { jl = 'ERR'; }
return { consist: JSON.parse(JSON.stringify(consist)), protelLen: (txt||'').length, jlcLen: (jl||'').length,
         protelHead: (txt||'').slice(0,400) };