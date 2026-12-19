import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\work\pack_layout.py")
s = p.read_text(encoding="utf-8")
add = '''
left = [n for n in groups["A"]+groups["B"] if n not in res]
print("LEFT:", left)
res2 = pack(left, (0.3, 1.6, 11.8, 13.8))
res.update(res2)
print("after global: packed", len(res), "left", [n for n in groups["A"]+groups["B"] if n not in res])
for k,v in res.items(): print(k, v)
json.dump(res, open(r"D:\\大肥鱼工作区\\circuit\\work\\eda\\pack_result.json","w"))
'''
idx = s.index("json.dump(res,")
s = s[:idx] + add
p.write_text(s, encoding="utf-8")
