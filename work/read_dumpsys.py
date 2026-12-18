import pathlib,re
s=pathlib.Path(r"D:\大肥鱼工作区\circuit\work\dumpsys_audio.txt").read_text(encoding="utf-8",errors="ignore")
for kw in ["STREAM_VOICE_CALL","Voice call","stream volumes","Stream volumes","VOICE_CALL"]:
    i=s.find(kw)
    print(kw, i)
i=s.find("STREAM_VOICE_CALL")
if i<0: i=s.find("stream volumes")
print(s[i-200:i+900] if i>0 else s[:600])
