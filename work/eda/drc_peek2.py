import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A3_drc.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
r=j.get("result",{})
vs=r.get("violations",[])
print("nviol",len(vs))
for v in vs: print(v.get("count"), v.get("title"), v.get("ruleName"))
print([k for k in r.keys()])
