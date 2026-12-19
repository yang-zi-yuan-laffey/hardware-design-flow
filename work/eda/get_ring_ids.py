import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A_list5.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
cs=j["result"]["components"]
ring={"R10","C4","C7","R4","C5","C8","R5","C11","R8","R6","R7","C6"}
ids=[c["primitiveId"] for c in cs if c["designator"] in ring]
print(len(ids), ",".join(ids))
open(r"D:\大肥鱼工作区\circuit\work\eda\ring_ids.txt","w").write(",".join(ids))
