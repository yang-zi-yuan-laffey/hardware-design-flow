import json
d=json.load(open(r"D:\大肥鱼工作区\circuit\work\eda\spec_J1.json"))
json.dump(d["symbol"]["geometry"], open(r"D:\大肥鱼工作区\circuit\work\eda\sym_J1.json","w"))
print("sym written")
