const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const comps = await eda.pcb_PrimitiveComponent.get(ids);
const js = ['J1','J2','J3','J4'].map(d => comps.find(c => c.designator === d));
return js.map(c => ({d:c.designator, x:c.x, y:c.y, rot:c.rotation, pads:(c.pads||[]).map(p=>({...p}))}));
