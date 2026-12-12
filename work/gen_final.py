import json, pathlib
base = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda")
pins = json.loads((base/"pins8.json").read_text(encoding="utf-8-sig"))
lst = pins if isinstance(pins, list) else pins["value"]
u1 = next(x for x in lst if x["d"]=="U1")
dx, dy = 395-u1["x"], 250-u1["y"]
print("U1 需移动:", u1["x"], u1["y"], "->", 395, 250, "位移", dx, dy)

NET = {
 ("F1","1"):"VBAT",("F1","2"):"VIN_RAW",("Q1","3"):"VIN_RAW",("Q1","2"):"VIN",("Q1","1"):"Q1_G",
 ("R1","1"):"Q1_G",("R1","2"):"GND",("C1","1"):"VIN",("C1","2"):"GND",("L1","1"):"VIN",("L1","2"):"SW",
 ("U2","1"):"SW",("U2","2"):"GND",("U2","3"):"FB",("U2","4"):"VIN",("U2","5"):"VIN",
 ("D2","2"):"SW",("D2","1"):"V5",("C2","1"):"V5",("C2","2"):"GND",("R2","1"):"V5",("R2","2"):"FB",
 ("R3","1"):"FB",("R3","2"):"GND",("C3","1"):"V5",("C3","2"):"GND",
 ("C4","1"):"SPK_A",("C4","2"):"AUD_A",("C5","1"):"SPK_B",("C5","2"):"AUD_B",
 ("R4","1"):"AUD_A",("R4","2"):"BIAS",("R5","1"):"AUD_B",("R5","2"):"BIAS",
 ("R6","1"):"V5",("R6","2"):"BIAS",("R7","1"):"BIAS",("R7","2"):"GND",
 ("C6","1"):"BIAS",("C6","2"):"GND",("C7","1"):"AUD_A",("C7","2"):"GND",("C8","1"):"AUD_B",("C8","2"):"GND",
 ("R8","1"):"FAN_PWM",("R8","2"):"Q2_G",("R9","1"):"Q2_G",("R9","2"):"GND",
 ("Q2","1"):"Q2_G",("Q2","2"):"GND",("Q2","3"):"FAN_M",
 ("D1","1"):"V5",("D1","2"):"FAN_M",("C9","1"):"V5",("C9","2"):"FAN_M",
 ("C10","1"):"V5",("C10","2"):"GND",("C11","1"):"V5",("C11","2"):"GND",
 ("R10","1"):"SWIO_R",("R10","2"):"SWIO_DBG",
 ("U1","4"):"GND",("U1","6"):"V5",("U1","10"):"FAN_PWM",("U1","11"):"AUD_A",
 ("U1","15"):"SWIO_R",("U1","17"):"AUD_B",("U1","19"):"UART_TX",("U1","20"):"UART_RX",("U1","21"):"GND",
 ("J1","1"):"SPK_A",("J1","2"):"SPK_B",("J2","1"):"VBAT",("J2","2"):"GND",
 ("J3","1"):"V5",("J3","2"):"FAN_M",
 ("J4","2"):"GND",("J4","3"):"SWIO_DBG",("J4","4"):"UART_TX",("J4","5"):"UART_RX",
}

items = []
for info in lst:
    des = info["d"]
    ox, oy = (dx, dy) if des == "U1" else (0,0)
    cx, cy = info["x"]+ox, info["y"]+oy
    ps = [{"n":p["n"],"x":p["x"]+ox,"y":p["y"]+oy} for p in info["pins"]]
    left = sorted([p for p in ps if p["x"]<cx], key=lambda p:-p["y"])
    right = sorted([p for p in ps if p["x"]>cx], key=lambda p:-p["y"])
    order = {}
    for i,p in enumerate(left):  order[p["n"]]=(i,-1)
    for i,p in enumerate(right): order[p["n"]]=(i,+1)
    for pin in ps:
        net = NET.get((des,pin["n"]))
        if not net: continue
        px,py = pin["x"],pin["y"]
        ddx = 1 if px>cx else (-1 if px<cx else 0)
        ddy = 1 if py>cy else (-1 if py<cy else 0)
        if ddx!=0 and ddy!=0: ddy=0
        if des=="U1" and pin["n"] in order:
            idx,side = order[pin["n"]]
            ddx = side if side!=0 else ddx
            L = 40+30*idx
            items.append({"des":des,"pin":pin["n"],"net":net,"x1":px,"y1":py,"x2":px+ddx*L,"y2":py})
        else:
            if ddx==0 and ddy==0: ddy=1
            if ddx!=0: items.append({"des":des,"pin":pin["n"],"net":net,"x1":px,"y1":py,"x2":px+ddx*40,"y2":py})
            else:      items.append({"des":des,"pin":pin["n"],"net":net,"x1":px,"y1":py,"x2":px,"y2":py+ddy*40})

# 重叠检查：同 y 的水平线，x 区间若相交（含端点）即冲突
conflicts = []
for i in range(len(items)):
    for j in range(i+1, len(items)):
        a, b = items[i], items[j]
        if a["y1"] != b["y1"]: continue
        if a["x1"]==a["x2"] or b["x1"]==b["x2"]: continue
        a1,a2 = sorted([a["x1"],a["x2"]]); b1,b2 = sorted([b["x1"],b["x2"]])
        if a1 <= b2 and b1 <= a2:
            conflicts.append((a["des"],a["pin"],a["net"],b["des"],b["pin"],b["net"]))
print("连接点:", len(items))
print("水平线重叠冲突:", len(conflicts))
for c in conflicts[:8]: print("  ", c)
(base/"wires9.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
(base/"u1_move.json").write_text(json.dumps({"x":395,"y":250}, ensure_ascii=False), encoding="utf-8")
