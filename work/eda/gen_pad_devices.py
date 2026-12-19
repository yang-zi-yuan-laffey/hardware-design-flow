import json
mm=39.37007874
def mk(name, npad, nsym, symbolOnly, designator="J"):
    pins=[]
    for i in range(nsym):
        pins.append({"number":str(i+1),"name":str(i+1),"x":-40,"y":15-i*10,"rotation":0,"length":20,"pinType":"Undefined"})
    pads=[]
    offs=[(i-(npad-1)/2)*1.6*mm for i in range(npad)]
    for i in range(npad):
        pads.append({"number":str(i+1),"layer":1,"x":round(offs[i],4),"y":0,"rotation":0,"shape":["ELLIPSE",39.37,39.37]})
    spec={
      "name":name,
      "description":"fan_board interface solder pad (in-house, no datasheet)",
      "designator":designator,
      "evidence":{"manufacturer":"in-house","mpn":name,"packageVariant":name,
        "datasheet":{"title":"fan_board 布局规范（自制焊盘）","locator":"in-house: references/规范/布局规范.md","revision":"v1","sha256":""},
        "pinoutPages":[1],"packageDrawingPages":[1],
        "landPattern":{"basis":"calculated","note":"custom 1.0mm round SMD pad, pitch 1.6mm (fan_board A 版), per 布局规范"}},
      "pinMapping":{"footprintOnly":[],"symbolOnly":symbolOnly},
      "symbol":{"name":name+"_SYM","description":"simple symbol","geometry":{"outline":[-20,-20,20,-20,20,20,-20,20],"pins":pins}},
      "footprint":{"name":name+"_FP","description":"1.0mm SMD round pads, pitch 1.6mm","geometry":{"pads":pads,"lines":[]}},
      "properties":{"Manufacturer":"in-house","Manufacturer Part":name}
    }
    return spec
specs={
 "J1": mk("FAN_PAD2_A",2,4,["3","4"]),
 "J2": mk("FAN_PAD2_B",2,4,["3","4"]),
 "J3": mk("FAN_PAD3",3,5,["4","5"]),
 "J4": mk("FAN_PAD4",4,5,["1"]),
}
for k,v in specs.items():
    json.dump(v, open(r"D:\大肥鱼工作区\circuit\work\eda\spec_%s.json"%k,"w"), ensure_ascii=False, indent=1)
print("written")
