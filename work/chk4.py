import json, pathlib, collections
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
nets = collections.Counter(); comp=0; wire=0
for ln in lines:
    if ln.startswith('{"type":"ATTR"'):
        try: o = json.loads(ln.split("||",1)[1].rstrip("|"))
        except Exception: continue
        if o.get("key")=="NET" and o.get("value"): nets[o["value"]]+=1
    if ln.startswith('{"type":"COMPONENT"'): comp+=1
    if ln.startswith('{"type":"WIRE"'): wire+=1
print("组件:", comp, "导线:", wire, "网络:", len(nets))
print(dict(sorted(nets.items())))
