const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
let comps = await eda.pcb_PrimitiveComponent.get(ids);
const keep = {J1:['1','2'], J2:['1','2'], J3:['1','2','3'], J4:['2','3','4','5']};
const todo = [];
for (const des of Object.keys(keep)) {
  const c = comps.find(x => x.designator === des);
  const pins = await eda.pcb_PrimitiveComponent.getAllPinsByPrimitiveId(c.primitiveId);
  for (const p of pins) if (keep[des].includes(p.padNumber)) todo.push({des, no:p.padNumber, x:p.x, y:p.y, rot:p.rotation||0, pad:p.pad, net:p.net||''});
}
// 删除 4 个连接器器件
const delIds = ['J1','J2','J3','J4'].map(d => comps.find(x => x.designator === d).primitiveId);
const del = await eda.pcb_PrimitiveComponent.delete(delIds);
// 创建独立焊盘（顶层 SMD，形状/位置沿用原焊盘）
const created = [];
for (const t of todo) {
  try {
    const r = await eda.pcb_PrimitivePad.create(1, t.no, t.x, t.y, t.rot, t.pad, t.net, null, 0, 0, 0, false, 0);
    created.push({des:t.des, no:t.no, net:t.net, ok: !!r, id: r && r.primitiveId});
  } catch(e) { created.push({des:t.des, no:t.no, err: String(e).slice(0,150)}); }
}
const comps2 = await eda.pcb_PrimitiveComponent.getAll();
const pads = await eda.pcb_PrimitivePad.getAll();
return {del, compN: comps2.length, pads: pads.length, created};
