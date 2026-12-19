import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A3_drc.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
r=j.get("result",{})
for v in r.get("violations",[]):
    if 'Clearance' in str(v.get('title')):
        def walk(n):
            if isinstance(n,dict):
                if 'obj1Suffix' in n or 'minDistance' in n:
                    print("   ", n.get('obj1Suffix'),'<>',n.get('obj2Suffix'), n.get('minDistance'), n.get('shouldBe'), str(n.get('errorType'))[:30])
                for x in n.get('list',[]): walk(x)
        walk(v)
