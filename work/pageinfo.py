import json, pathlib, re
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
for ln in lines:
    m = re.match(r'^\{"type":"([A-Z_]+)"', ln)
    if not m: continue
    t = m.group(1)
    body = ln.split("||",1)[1] if "||" in ln else ""
    if t in ("DOCHEAD","META","CANVAS") or "paper" in body.lower() or "size" in body.lower():
        print(t, body[:300])
