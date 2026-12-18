import pathlib
s=pathlib.Path(r"D:\大肥鱼工作区\circuit\work\dumpsys_audio.txt").read_text(encoding="utf-8",errors="ignore")
i=s.find("STREAM_VOICE_CALL")
print("idx", i, "len", len(s))
print(s[max(0,i-300):i+600])
