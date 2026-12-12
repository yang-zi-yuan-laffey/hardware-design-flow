import json, pathlib
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
target = "9b60ea2224d23938"
for ln in lines:
    if ln.startswith('{"type":"ATTR"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        o=json.loads(b)
        if o.get("parentId")==target and o.get("key")=="NET":
            print("NET 记录:", json.dumps(o, ensure_ascii=False))
# 看这两个 wire 附近的标签值分布
import collections
c = collections.Counter()
for ln in lines:
    if ln.startswith('{"type":"ATTR"'):
        b=ln.split("||",1)[1].rstrip("|")
        if not b.strip(): continue
        o=json.loads(b)
        if o.get("key")=="NET" and o.get("value"):
            c[(o.get("x"),o.get("y"),o.get("value"))] += 1
for k,v in sorted(c.items()):
    if k[0] is not None and 60 <= float(k[0]) <= 220 and abs(float(k[1])-330) < 1:
        print(k, v)
