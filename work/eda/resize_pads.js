// 参考：看一颗 0402 的焊盘尺寸
const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
const c1 = comps.find(c => c.designator === 'C1');
const pins = await eda.pcb_PrimitiveComponent.getAllPinsByPrimitiveId(c1.primitiveId);
const ref = pins.map(p => ({no:p.padNumber, pad:p.pad}));

const padIds = ['a63dd7e01c2ee74f','dcc24e7551c27af2','d8bcfc994173e8bb','fb4f7b0fb51db11a','7654a4441a4b0dd0','b617f2a9df11388c','6f4b39959a2abfe9','67b324266e7660af','798e9ff7c21af9a3','b6b9e321f22d6b18','3cfbfa614b84458a'];
const pads = await eda.pcb_PrimitivePad.getAll();
const mine = pads.filter(p => padIds.includes(p.primitiveId));
const before = mine.map(p => ({id:p.primitiveId, no:p.padNumber, net:p.net, pad:p.pad, x:p.x, y:p.y}));
const res = [];
for (const p of mine) {
  try { const r = await eda.pcb_PrimitivePad.modify(p.primitiveId, { pad: ['ELLIPSE', 39.4, 39.4] }); res.push({id:p.primitiveId, ok: !!r}); }
  catch(e) { res.push({id:p.primitiveId, err: String(e).slice(0,120)}); }
}
const pads2 = await eda.pcb_PrimitivePad.getAll();
const mine2 = pads2.filter(p => padIds.includes(p.primitiveId));
return {ref402: ref, n: mine.length, before: before.slice(0,2), after: mine2.map(p => ({no:p.padNumber, net:p.net, pad:p.pad})), res};
