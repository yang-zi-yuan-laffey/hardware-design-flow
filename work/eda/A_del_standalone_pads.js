const ids=['a63dd7e01c2ee74f','dcc24e7551c27af2','d8bcfc994173e8bb','fb4f7b0fb51db11a','7654a4441a4b0dd0','b617f2a9df11388c','6f4b39959a2abfe9','67b324266e7660af','798e9ff7c21af9a3','b6b9e321f22d6b18','3cfbfa614b84458a'];
try { const r = await eda.pcb_PrimitivePad.delete(ids); return {ok:!!r, r: JSON.stringify(r).slice(0,200)}; } catch(e) { return 'ERR '+String(e).slice(0,200); }
