const pcbs = await eda.dmt_Pcb.getAllPcbsInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const tabs = await eda.dmt_EditorControl.getTabsBySplitScreenId ? 'n/a' : null;
return {pcbs: pcbs.map(p=>({u:p.uuid,n:p.name,b:p.parentBoardName})), schs: schs.map(s=>({u:s.uuid,n:s.name,b:s.parentBoardName}))};
