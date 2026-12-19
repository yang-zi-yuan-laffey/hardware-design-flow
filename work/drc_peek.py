import json
j=json.loads(open(r"D:\大肥鱼工作区\circuit\work\eda\drc2_out.json",encoding="utf-8-sig").read())
v=j["value"]
print(type(v), (list(v.keys())[:10] if isinstance(v,dict) else v[:200]))
