import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A_list2.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
cs=j["result"]["components"]
xs=[c["x"] for c in cs]; ys=[c["y"] for c in cs]
print("x",min(xs),max(xs),"y",min(ys),max(ys))
print("off:",[(c["designator"],round(c["x"]),round(c["y"])) for c in cs if c["x"]<0 or c["x"]>787 or c["y"]>0 or c["y"]<-787][:12])
