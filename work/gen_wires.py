import json, pathlib

pins = json.loads(pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda\pins.json").read_text(encoding="utf-8-sig"))["value"]
by_des = {x["d"]: x for x in pins}

# 网表：(位号, 引脚号) -> 网络名
NET = {
 ("F1","1"): "VBAT", ("F1","2"): "VIN_RAW",
 ("Q1","3"): "VIN_RAW", ("Q1","2"): "VIN", ("Q1","1"): "Q1_G",
 ("R1","1"): "Q1_G", ("R1","2"): "GND",
 ("C1","1"): "VIN", ("C1","2"): "GND",
 ("L1","1"): "VIN", ("L1","2"): "SW",
 ("U2","1"): "SW", ("U2","2"): "GND", ("U2","3"): "FB", ("U2","4"): "VIN", ("U2","5"): "VIN", ("U2","6"): "OC",
 ("D2","2"): "SW", ("D2","1"): "V5",
 ("C2","1"): "V5", ("C2","2"): "GND",
 ("R2","1"): "V5", ("R2","2"): "FB",
 ("R3","1"): "FB", ("R3","2"): "GND",
 ("C3","1"): "V5", ("C3","2"): "GND",
 ("C4","1"): "SPK_A", ("C4","2"): "AUD_A",
 ("C5","1"): "SPK_B", ("C5","2"): "AUD_B",
 ("R4","1"): "AUD_A", ("R4","2"): "BIAS",
 ("R5","1"): "AUD_B", ("R5","2"): "BIAS",
 ("R6","1"): "V5", ("R6","2"): "BIAS",
 ("R7","1"): "BIAS", ("R7","2"): "GND",
 ("C6","1"): "BIAS", ("C6","2"): "GND",
 ("C7","1"): "AUD_A", ("C7","2"): "GND",
 ("C8","1"): "AUD_B", ("C8","2"): "GND",
 ("R8","1"): "FAN_PWM", ("R8","2"): "Q2_G",
 ("R9","1"): "Q2_G", ("R9","2"): "GND",
 ("Q2","1"): "Q2_G", ("Q2","2"): "GND", ("Q2","3"): "FAN_M",
 ("D1","2"): "FAN_M", ("D1","1"): "V5",
 ("C9","1"): "V5", ("C9","2"): "FAN_M",
 ("C10","1"): "V5", ("C10","2"): "GND",
 ("R10","1"): "SWIO_R", ("R10","2"): "SWIO_DBG",
 # U1 CH32V003
 ("U1","4"): "GND", ("U1","6"): "V5", ("U1","10"): "FAN_PWM",
 ("U1","11"): "AUD_A", ("U1","15"): "SWIO_R", ("U1","17"): "AUD_B",
 ("U1","19"): "UART_TX", ("U1","20"): "UART_RX",
}

items = []
missing = []
for des, info in by_des.items():
    cx, cy = info["x"], info["y"]
    for i, pin in enumerate(info["pins"]):
        key = (des, pin["n"])
        net = NET.get(key)
        if net is None:
            continue  # 未用引脚，不接
        px, py = pin["x"], pin["y"]
        dx = 1 if px > cx else (-1 if px < cx else 0)
        dy = 1 if py > cy else (-1 if py < cy else 0)
        if dx == 0 and dy == 0:
            dy = 1
        length = 60 if des != "U1" else 60 + i * 25
        items.append({
            "des": des, "pin": pin["n"], "net": net,
            "x1": px, "y1": py, "x2": px + dx*length, "y2": py + dy*length
        })

# 检查每个网络名是否至少有一个连接
nets_used = {v for v in NET.values()}
print("连接点:", len(items), "网络:", len(nets_used))
unused = nets_used - {i["net"] for i in items}
print("无连接的网络:", sorted(unused) if unused else "无")
pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\eda\wires.json").write_text(
    json.dumps(items, ensure_ascii=False), encoding="utf-8")
