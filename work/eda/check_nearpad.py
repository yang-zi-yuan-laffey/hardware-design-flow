import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A_list3.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
cs=j["result"]["components"]
pads=[(79,-39,'SPK_A'),(142,-39,'SPK_B'),(591,-39,'VBAT'),(654,-39,'GND2'),(79,-748,'V5'),(142,-748,'FAN_M'),(205,-748,'TACH'),(394,-748,'GND4'),(457,-748,'SWIO'),(520,-748,'TX'),(583,-748,'RX')]
for c in cs:
    for px,py,n in pads:
        if abs(c['x']-px)<90 and abs(c['y']-py)<60:
            print(c['designator'], round(c['x']), round(c['y']), 'near pad', n)
