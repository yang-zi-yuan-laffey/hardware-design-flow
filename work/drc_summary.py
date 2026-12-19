import json
j = json.loads(open(r"D:\大肥鱼工作区\circuit\work\eda\drc2_out.json", encoding="utf-8-sig").read())
d = j["value"]
if isinstance(d, list):
    for cat in d:
        print(cat.get("name"), sum(len(x.get("list",[])) for x in cat.get("list",[])))
        for sub in cat.get("list",[])[:3]:
            for it in sub.get("list",[])[:5]:
                e=it.get("explanation",{})
                print("   ", sub.get("name"), (it.get("obj1") or {}).get("suffix"), (it.get("obj2") or {}).get("suffix"), e.get("param",{}).get("minDistance"), e.get("param",{}).get("shouldBe"))
else: print(d)
