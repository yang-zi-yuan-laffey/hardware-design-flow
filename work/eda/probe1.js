const proj = await eda.dmt_Project.getCurrentProjectInfo();
let pcbs = null, err = null;
try { pcbs = await eda.dmt_Pcb.getAllPcbsInfo(); } catch(e) { err = String(e); }
return { proj, pcbs, err };
