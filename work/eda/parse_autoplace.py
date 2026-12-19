import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\autoplace_dry.json","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
r=j.get("result",j)
print("applied",r.get("applied"), "moves", len(r.get("moves",[])), "diags", len(r.get("diags",[])))
for m in r.get("moves",[])[:15]: print("  ",m.get("designator"), m.get("from"), "->", m.get("to"))
print("diags:")
for d in r.get("diags",[]): print("  ",d.get("designator"), d.get("reason","")[:100])
