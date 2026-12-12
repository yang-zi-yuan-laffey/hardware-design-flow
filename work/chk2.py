import json, pathlib, collections
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic2\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
nets = collections.Counter(); t = collections.Counter()
for ln in lines:
    if ln.startswith('{"type":"ATTR"'):
        try: o = json.loads(ln.split("||",1)[1].rstrip("|"))
        except Exception: continue
        if o.get("key") == "NET" and o.get("value"): nets[o["value"]] += 1
    if ln.startswith('{"type":"WIRE"'): t["WIRE"] += 1
    if ln.startswith('{"type":"COMPONENT"'): t["COMPONENT"] += 1
print("组件:", t["COMPONENT"], "导线:", t["WIRE"], "网络:", len(nets))
print(sorted(nets.items()))
