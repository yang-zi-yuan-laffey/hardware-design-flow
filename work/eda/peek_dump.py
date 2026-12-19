import json
j=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\A_dump.json",encoding="utf-8-sig"))
print(list(j.keys())[:20])
cs=j.get("components") or []
for c in cs:
    if c.get("designator","").startswith("J"):
        print(c["designator"], {k:c.get(k) for k in ("x","y","width","height","bbox","rotation") if k in c})
print("outline:", str(j.get("outline"))[:200])
