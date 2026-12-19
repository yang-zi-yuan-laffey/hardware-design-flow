import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\rshort_dry.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except Exception as e: print("decode fail", enc, e)
print(type(j), list(j.keys())[:20] if isinstance(j,dict) else len(j))
print(json.dumps(j, ensure_ascii=False)[:1500])
