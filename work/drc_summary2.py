import json
j=json.loads(open(r"D:\大肥鱼工作区\circuit\work\eda\drc2_out.json",encoding="utf-8-sig").read())
d=j["value"]
for cat in d:
    print("CAT", cat.get("name"), "count", cat.get("count"))
    if cat.get("name")=="Clearance Error":
        for sub in cat.get("list",[]):
            print("  sub", sub.get("name"), sub.get("count"))
            for it in sub.get("list",[])[:20]:
                p=it.get("explanation",{}).get("param",{})
                print("     ", (it.get("obj1") or {}).get("suffix"), "|", (it.get("obj2") or {}).get("suffix"), "|", p.get("minDistance"), p.get("shouldBe"))
    if cat.get("name")=="Netlist Error":
        print("  netlist mismatch (expected: J1-J4 -> pads not in schematic)")
