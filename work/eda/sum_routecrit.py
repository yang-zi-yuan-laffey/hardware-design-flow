import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\routecrit_dry.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
print(list(j.keys()))
print("dryRun",j.get("dryRun"),"gndLayers",j.get("gndLayers"))
plans=j.get("plans",[])
print("plans",len(plans))
from collections import Counter
for p in plans: print("  ",p.get("net"),p.get("layer"),p.get("kind"),p.get("pads",""))
for k in j:
    if k not in ("plans",): 
        v=j[k]
        if not isinstance(v,(list,dict)): print(k,"=",v)
