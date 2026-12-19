// 删除旧 PCB1 并重建一个空 PCB，重新从原理图导入（清掉 stale 状态）
const del = await eda.dmt_Pcb.deletePcb('ca23615b0a17368f');
await eda.dmt_Project.waitForReady();
let boards = await eda.dmt_Board.getAllBoardsInfo();
const b = boards.find(x => x.name === 'Board3');
const schUuid = '0bce9edb1bcb39b6';
let pcbUuid = null;
try { pcbUuid = await eda.dmt_Pcb.createPcb('Board3'); } catch(e) { return 'createPcb err ' + String(e).slice(0,200); }
await eda.dmt_Project.waitForReady();
const pcbs = await eda.dmt_Pcb.getAllPcbsInfo();
return {del, pcbUuid, pcbs: pcbs.map(p=>({u:p.uuid,n:p.name,b:p.parentBoardName}))};
