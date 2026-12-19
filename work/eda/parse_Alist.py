import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A_list.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
r=j.get("result",j)
print(list(r.keys())[:10] if isinstance(r,dict) else type(r))
comps = r.get("components") or r.get("items") or r
print(len(comps))
print(json.dumps(comps[0], ensure_ascii=False)[:400])
open(r"D:\大肥鱼工作区\circuit\work\eda\A_ids.txt","w").write(",".join(c.get("primitiveId","") for c in comps))
