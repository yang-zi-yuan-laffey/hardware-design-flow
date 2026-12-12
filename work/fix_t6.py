import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\sim\test_sim.py")
s = p.read_text(encoding="utf-8")
old = '''test("T6 弱信号(幅值0.01) -> 不动作", STATE_IDLE,
     [(tone(2000, 300, amp=0.01), "weak"), (silence(300), "quiet")])'''
new = '''test("T6 弱信号(40mVpp, 低于门限) -> 不动作", STATE_IDLE,
     [(tone(2000, 300, amp=0.004), "weak"), (silence(300), "quiet")])'''
assert old in s, "T6 未找到"
s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
print("T6 已改为真正的弱信号")
