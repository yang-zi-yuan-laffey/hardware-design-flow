const f = await eda.sch_ManufactureData.getPngFile({ resolution: { width: 1600 } });
if (!f) return { error: 'no file returned', type: typeof f };
const b64 = await new Promise((res, rej) => {
  const r = new FileReader();
  r.onload = () => res(String(r.result).split(',')[1] || '');
  r.onerror = () => rej(new Error('read fail'));
  r.readAsDataURL(f);
});
return { len: b64.length, b64 };