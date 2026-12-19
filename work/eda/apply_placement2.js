const plan=[{"d": "C4", "x": 38.2, "y": -77.6, "r": 0}, {"d": "C5", "x": 101.2, "y": -77.6, "r": 0}, {"d": "R4", "x": 40.2, "y": -109.1, "r": 0}, {"d": "R5", "x": 107.1, "y": -109.1, "r": 0}, {"d": "C7", "x": 38.2, "y": -140.6, "r": 0}, {"d": "C8", "x": 101.2, "y": -140.6, "r": 0}, {"d": "R6", "x": 40.2, "y": -172.0, "r": 0}, {"d": "R7", "x": 107.1, "y": -172.0, "r": 0}, {"d": "C6", "x": 38.2, "y": -203.5, "r": 0}, {"d": "U2", "x": 268.5, "y": -109.4, "r": 0}, {"d": "Q1", "x": 385.8, "y": -93.7, "r": 0}, {"d": "D2", "x": 263.0, "y": -208.7, "r": 0}, {"d": "L1", "x": 407.5, "y": -190.9, "r": 0}, {"d": "F1", "x": 411.8, "y": -253.1, "r": 0}, {"d": "C1", "x": 199.6, "y": -250.8, "r": 0}, {"d": "C10", "x": 262.6, "y": -250.8, "r": 0}, {"d": "C2", "x": 325.6, "y": -250.8, "r": 0}, {"d": "C3", "x": 183.9, "y": -93.3, "r": 90}, {"d": "R2", "x": 292.1, "y": -282.3, "r": 0}, {"d": "R3", "x": 270.5, "y": -331.5, "r": 90}, {"d": "R1", "x": 431.9, "y": -311.8, "r": 90}];

const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD = {}; for (const c of comps) byD[c.designator] = c;
const bad=[];
for (const p of plan) { const c=byD[p.d]; if(!c){bad.push(p.d+' missing');continue;}
  const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:p.x,y:p.y,rotation:p.r}); if(!r) bad.push(p.d); }
// 丝印位号字号：45 -> 18
const attrs = await eda.pcb_PrimitiveAttribute.getAll();
let changed=0;
for (const a of attrs) { if (a.key==='Designator') { try { const r=await eda.pcb_PrimitiveAttribute.modify(a.primitiveId,{fontSize:18}); if(r) changed++; } catch(e){} } }
return {n:plan.length, bad, attrChanged:changed};
