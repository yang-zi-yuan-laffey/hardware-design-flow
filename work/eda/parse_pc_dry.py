import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A_pc_dry.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except Exception as e: pass
r=j.get("result",j)
print("keys",list(r.keys()))
print("applied",r.get("applied"),"moves",len(r.get("moves",[])))
diags=r.get("diags",[])
print("diags",len(diags))
for d in diags[:30]: print("  ",d.get("designator"),d.get("reason"))
