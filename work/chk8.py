import json, pathlib
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
real = []
wire_real = 0
for ln in lines:
    if ln.startswith('{"type":"COMPONENT"'):
        body = ln.split("||",1)[1].rstrip("|")
        if not body.strip(): continue
        try: o=json.loads(body)
        except Exception: continue
        real.append((o.get("x"), o.get("y")))
    if ln.startswith('{"type":"WIRE"'):
        body = ln.split("||",1)[1].rstrip("|")
        if body.strip(): wire_real += 1
print("真实器件:", len(real), "真实导线:", wire_real)
xs = [r[0] for r in real]; ys = [r[1] for r in real]
print("x 范围:", min(xs), max(xs), " y 范围:", min(ys), max(ys))
