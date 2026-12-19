import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\schread_A.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
print(list(j.keys())[:12])
cs=j.get("components") or j.get("result",{}).get("components") or []
print(len(cs))
for c in cs:
    if isinstance(c,dict) and str(c.get("designator","")).startswith("J"):
        print(json.dumps({k:v for k,v in c.items() if k in ("designator","uniqueId","libraryUuid","name","uuid","footprint")}, ensure_ascii=False)[:400])
        for p in c.get("pins",[])[:6]: print("   ", p if not isinstance(p,dict) else {k:p.get(k) for k in ("number","name","net","pinNumber")})
