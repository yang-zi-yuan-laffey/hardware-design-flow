import json
from collections import defaultdict
j=json.loads(open(r"D:\大肥鱼工作区\circuit\work\eda\rshort_dry.txt","rb").read().decode("utf-16"))
w=defaultdict(lambda: defaultdict(int))
for r in j["routes"]: w[r["net"]][r["width"]]+=1
for n,d in w.items(): print(n, dict(d))
