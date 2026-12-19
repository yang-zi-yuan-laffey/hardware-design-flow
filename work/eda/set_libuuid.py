import json
for k in ("J1","J2","J3","J4"):
    p=r"D:\大肥鱼工作区\circuit\work\eda\spec_%s.json"%k
    d=json.load(open(p)); d["libraryUUID"]="个人库"
    json.dump(d,open(p,"w"),ensure_ascii=False,indent=1)
print("updated")
