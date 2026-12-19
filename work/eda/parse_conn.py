import json
from collections import Counter
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\rs_drc.txt","rb").read()
j=json.loads(raw.decode("utf-16"))
r=j["result"]
v=[x for x in r["violations"] if 'Connection' in str(x.get("title"))][0]
c=Counter()
def walk(n):
    if isinstance(n,dict):
        if n.get("errorType")=="Connection Error" or ("explanation" in n and "obj1Suffix" in (n.get("explanation",{}).get("errData",{}))):
            suf=n["explanation"]["errData"].get("obj1Suffix","?")
            nm=suf.split(":")[0].strip("()")
            c[nm]+=1
        for x in n.get("list",[]): walk(x)
walk(v)
print(c)
print(json.dumps(v)[:600])
