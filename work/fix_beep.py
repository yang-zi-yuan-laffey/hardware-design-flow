import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\fan-board\work\sim\test_sim.py")
s = p.read_text(encoding="utf-8")
old = '''def double_beep(freq: float, on_ms: int = 100, gap_ms: int = 50) -> list[float]:
    return tone(freq, on_ms) + silence(gap_ms) + tone(freq, on_ms)'''
new = '''def double_beep(freq: float, on_ms: int = 100, gap_ms: int = 50, amp: float = 0.5) -> list[float]:
    return tone(freq, on_ms, amp) + silence(gap_ms) + tone(freq, on_ms, amp)'''
assert old in s
s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
print("double_beep 已支持 amp")
