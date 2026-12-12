import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
d = json.loads((base/"pins7.json").read_text(encoding="utf-8-sig"))
lst = d if isinstance(d, list) else d["value"]
have = {}
for x in lst:
    have[x["d"]] = [p["n"] for p in x["pins"]]

want = {
 "F1":["1","2"],"Q1":["1","2","3"],"R1":["1","2"],"C1":["1","2"],"L1":["1","2"],
 "U2":["1","2","3","4","5"],"D2":["1","2"],"C2":["1","2"],"R2":["1","2"],"R3":["1","2"],
 "C3":["1","2"],"C4":["1","2"],"C5":["1","2"],"R4":["1","2"],"R5":["1","2"],"R6":["1","2"],
 "R7":["1","2"],"C6":["1","2"],"C7":["1","2"],"C8":["1","2"],"R8":["1","2"],"R9":["1","2"],
 "Q2":["1","2","3"],"D1":["1","2"],"C9":["1","2"],"C10":["1","2"],"R10":["1","2"],
 "U1":["4","6","10","11","15","17","19","20","21"],"J1":["1","2"],"J2":["1","2"],
 "J3":["1","2"],"J4":["2","3","4","5"],
}
missing = []
for des, pins in want.items():
    if des not in have:
        missing.append(f"{des}(不存在)"); continue
    for p in pins:
        if p not in have[des]:
            missing.append(f"{des}.{p}")
print("应连:", sum(len(v) for v in want.values()))
print("缺失:", missing)
