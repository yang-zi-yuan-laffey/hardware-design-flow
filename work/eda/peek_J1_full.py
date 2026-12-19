import json
j=json.loads(open(r"D:\大肥鱼工作区\circuit\work\eda\schread_A.txt","rb").read().decode("utf-16"))
cs=j["result"]["components"]
c=[x for x in cs if x.get("designator")=="J1"][0]
print(list(c.keys()))
print(json.dumps({k:v for k,v in c.items() if not isinstance(v,(list,dict))}, ensure_ascii=False)[:800])
for k in ("symbol","device","libraryUuid","symbolUuid","uuid"):
    if k in c: print(k, str(c[k])[:300])
