const comps = await eda.pcb_PrimitiveComponent.get(await eda.pcb_PrimitiveComponent.getAllPrimitiveId());
let boxes = [];
for (const c of comps) {
  const pins = await eda.pcb_PrimitiveComponent.getAllPinsByPrimitiveId(c.primitiveId);
  let xmin=Infinity,xmax=-Infinity,ymin=Infinity,ymax=-Infinity;
  for (const p of pins) {
    const pad=p.pad||[]; const w=pad[1]||0, h=pad[2]||0;
    const r=p.rotation||0; const sw = (r===90||r===270) ? h : w, sh = (r===90||r===270) ? w : h;
    xmin=Math.min(xmin,p.x-sw/2); xmax=Math.max(xmax,p.x+sw/2); ymin=Math.min(ymin,p.y-sh/2); ymax=Math.max(ymax,p.y+sh/2);
  }
  boxes.push({d:c.designator, x0:xmin, x1:xmax, y0:ymin, y1:ymax});
}
const padIds = ['a63dd7e01c2ee74f','dcc24e7551c27af2','d8bcfc994173e8bb','fb4f7b0fb51db11a','7654a4441a4b0dd0','b617f2a9df11388c','6f4b39959a2abfe9','67b324266e7660af','798e9ff7c21af9a3','b6b9e321f22d6b18','3cfbfa614b84458a'];
const pads = await eda.pcb_PrimitivePad.getAll();
for (const p of pads) {
  if (!padIds.includes(p.primitiveId)) continue;
  boxes.push({d:'PAD:'+(p.net||'TACH')+'#'+p.padNumber, x0:p.x-19.7, x1:p.x+19.7, y0:p.y-19.7, y1:p.y+19.7});
}
let over=[], out=[];
for (let i=0;i<boxes.length;i++) {
  const a=boxes[i];
  if (a.x0 < -0.5 || a.y0 > 0.5 || a.x1 > 12*39.37+0.5 || a.y1 < -15*39.37-0.5) out.push(a.d);
  for (let j=i+1;j<boxes.length;j++) {
    const b=boxes[j];
    if (a.x0 < b.x1-1 && b.x0 < a.x1-1 && a.y0 < b.y1-1 && b.y0 < a.y1-1) over.push(a.d+' ~ '+b.d);
  }
}
return {n: comps.length, boxes: boxes.length, overlap: over.slice(0,20), out};
