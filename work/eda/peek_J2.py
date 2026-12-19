import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A_list4.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
cs=j["result"]["components"]
for c in cs:
    if c["designator"].startswith("J"):
        print(c["designator"], c.get("name"), "xy", c.get("x"), c.get("y"), "rot", c.get("rotation"), "layer", c.get("layer"))
        for p in c.get("pads",[]):
            print("    pad", p.get("padNumber"), p.get("net"), "x",round(p.get("x",0),1),"y",round(p.get("y",0),1), "shape", p.get("pad") if not isinstance(p.get("pad"),list) else "", (p.get("padShape") or "")[:0])
        print("   keys:", [k for k in c.keys() if 'pad' in k.lower()][:8])
        if c.get("pads"): print("   padkeys:", [k for k in c["pads"][0].keys()][:25])
