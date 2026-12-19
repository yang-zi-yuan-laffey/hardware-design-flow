const plan=[{"d": "U1", "x": 139.8, "y": -366.1, "r": 0}, {"d": "C11", "x": 234.3, "y": -330.7, "r": 90}, {"d": "R10", "x": 234.3, "y": -401.6, "r": 90}, {"d": "Q2", "x": 350.4, "y": -358.3, "r": 0}, {"d": "D1", "x": 350.4, "y": -450.8, "r": 0}, {"d": "C9", "x": 452.8, "y": -389.8, "r": 90}, {"d": "R8", "x": 326.8, "y": -500.0, "r": 0}, {"d": "R9", "x": 397.6, "y": -500.0, "r": 0}];
const pads=[{"id": "dcc24e7551c27af2", "x": 98.4, "y": -35.4}, {"id": "d8bcfc994173e8bb", "x": 149.6, "y": -35.4}, {"id": "fb4f7b0fb51db11a", "x": 200.8, "y": -35.4}, {"id": "7654a4441a4b0dd0", "x": 47.2, "y": -559.1}, {"id": "b617f2a9df11388c", "x": 94.5, "y": -559.1}, {"id": "6f4b39959a2abfe9", "x": 141.7, "y": -559.1}, {"id": "3cfbfa614b84458a", "x": 259.8, "y": -559.1}, {"id": "b6b9e321f22d6b18", "x": 307.1, "y": -559.1}, {"id": "798e9ff7c21af9a3", "x": 354.3, "y": -559.1}, {"id": "67b324266e7660af", "x": 401.6, "y": -559.1}];

const comps=await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const byD={}; for(const c of comps) byD[c.designator]=c;
const bad=[]; for(const p of plan){ const c=byD[p.d]; if(!c){bad.push(p.d);continue;} const r=await eda.pcb_PrimitiveComponent.modify(c.primitiveId,{x:p.x,y:p.y,rotation:p.r}); if(!r) bad.push(p.d); }
const pbad=[]; for(const p of pads){ const r=await eda.pcb_PrimitivePad.modify(p.id,{x:p.x,y:p.y}); if(!r) pbad.push(p.id); }
return {moved:plan.length,bad,pbad};
