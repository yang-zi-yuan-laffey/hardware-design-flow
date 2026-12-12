import json, pathlib
p = pathlib.Path(r"C:\Users\28065\Documents\LCEDA-Pro\projects\fan_board\sch\Schematic3\P1.esch2")
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
bad = []
for i, ln in enumerate(lines):
    if ln.startswith('{"type":"COMPONENT"'):
        try:
            json.loads(ln.split("||",1)[1].rstrip("|"))
        except Exception as e:
            bad.append((i, str(e)[:60], len(ln), ln[:160]))
print("解析失败的 COMPONENT 行数:", len(bad))
for b in bad[:3]:
    print("行", b[0], "错误:", b[1], "长度:", b[2])
    print("   ", b[3])
