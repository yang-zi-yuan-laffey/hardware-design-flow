import json, pathlib, re
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic1\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
for ln in lines[:12]:
    t = re.match(r'^\{"type":"([A-Z_]+)"', ln)
    if t and t.group(1) in ("DOCHEAD","META","CANVAS"):
        body = ln.split("||",1)[1].rstrip("|")
        print(t.group(1), body[:500])
