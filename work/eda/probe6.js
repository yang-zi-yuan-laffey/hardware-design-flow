const pcbs = await eda.dmt_Pcb.getAllPcbsInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
return {pcbs: pcbs.map(p=>({u:p.uuid,n:p.name,b:p.parentBoardName})), schs: schs.map(s=>({u:s.uuid,n:s.name,b:s.parentBoardName, pages:(s.page||[]).map(p=>p.name)}))};
