import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A3_drc.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
r=j.get("result",{})
v=[x for x in r["violations"] if 'Clearance' in str(x.get('title'))][0]
print(list(v.keys()))
print(json.dumps(v, ensure_ascii=False)[:1800])
