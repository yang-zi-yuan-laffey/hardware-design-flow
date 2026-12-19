import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\rs_drc.txt","rb").read()
j=json.loads(raw.decode("utf-16"))
r=j["result"]
v=[x for x in r["violations"] if 'Connection' in str(x.get("title"))][0]
def walk(n):
    if isinstance(n,dict):
        if "explanation" in n and "errData" in n.get("explanation",{}):
            e=n["explanation"]["errData"]; print("  ", e.get("net"), e.get("obj1Suffix"), e.get("position"))
        for x in n.get("list",[]): walk(x)
walk(v)
