import json, pathlib, collections
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
c = collections.Counter()
nets = collections.Counter()
for ln in lines:
    m = ln[:20]
    if ln.startswith('{"type":"COMPONENT"'): c["COMPONENT"]+=1
    if ln.startswith('{"type":"WIRE"'): c["WIRE"]+=1
    if ln.startswith('{"type":"ATTR"'):
        try: o=json.loads(ln.split("||",1)[1].rstrip("|"))
        except Exception: continue
        if o.get("key")=="NET" and o.get("value"): nets[o["value"]]+=1
print("COMPONENT:", c["COMPONENT"], "WIRE:", c["WIRE"], "NET:", len(nets))
print(dict(sorted(nets.items())))
