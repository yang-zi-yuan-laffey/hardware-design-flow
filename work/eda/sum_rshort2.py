import json
from collections import defaultdict
j=json.loads(open(r"D:\大肥鱼工作区\circuit\work\eda\rshort_dry.txt","rb").read().decode("utf-16"))
rts=j["routes"]
nets=defaultdict(int)
for r in rts: nets[r["net"]]+=1
print("segments",len(rts),"vias",j.get("vias"),"viasDrawn",j.get("viasDrawn"),"drawn",j.get("drawn"))
print("nets routed:",len(nets)); print(dict(nets))
print("skipped:", json.dumps(j.get("skipped"), ensure_ascii=False)[:1000])
print("failures:", str(j.get("failures"))[:300])
