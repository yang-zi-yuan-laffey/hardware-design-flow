const schUuid = '0bce9edb1bcb39b6';
const pcbUuid = 'ca23615b0a17368f';
const boardName = await eda.dmt_Board.createBoard(schUuid, pcbUuid);
await eda.dmt_Project.waitForReady();
const boards = await eda.dmt_Board.getAllBoardsInfo();
const pcbs = await eda.dmt_Pcb.getAllPcbsInfo();
return { boardName, boards: boards.map(b => ({name: b.name, schematic: b.schematic && b.schematic.name, pcb: b.pcb && b.pcb.name})), pcbs: pcbs.map(p => ({name: p.name, board: p.parentBoardName})) };
