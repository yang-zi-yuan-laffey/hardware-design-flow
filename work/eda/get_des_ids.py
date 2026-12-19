import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\silklist.json","rb").read()
j=json.loads(raw.decode("utf-16"))
t=j["result"]["texts"]
ids=[x["primitiveId"] for x in t if x.get("key")=="Designator"]
open(r"D:\大肥鱼工作区\circuit\work\eda\des_ids.txt","w").write(",".join(ids))
print(len(ids))
