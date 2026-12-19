import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A3_drc.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
r=j.get("result",{})
v=[x for x in r["violations"] if 'Clearance' in str(x.get('title'))][0]
def walk(n):
    if isinstance(n,dict):
        if 'explanation' in n: 
            e=n['explanation']; print("  ", e['errData'].get('obj1Suffix'),'<>',e['errData'].get('obj2Suffix'), e['param'].get('minDistance'), e['param'].get('shouldBe'))
        for x in n.get('list',[]): walk(x)
walk(v)
