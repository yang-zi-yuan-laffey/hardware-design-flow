import json
from collections import Counter
j=json.loads(open(r"D:\大肥鱼工作区\circuit\work\eda\jhold_drc.txt","rb").read().decode("utf-16"))
r=j["result"]
for v in r["violations"]:
    print(v.get("count"), v.get("title") or v.get("name"))
    if 'Netlist' in str(v.get("title")): print(json.dumps(v)[:1200])
    if 'Connection' in str(v.get("title")):
        c=Counter(); ex={}
        def walk(n):
            if isinstance(n,dict):
                e=n.get("explanation",{}).get("errData")
                if e and "obj1Suffix" in e:
                    s=e["obj1Suffix"]; c[e.get("net","?")]+=1; ex.setdefault(e.get("net","?"),[]).append(s)
                for x in n.get("list",[]): walk(x)
        walk(v); print(dict(c)); 
        for k in ex: print("   ",k, ex[k][:4])
