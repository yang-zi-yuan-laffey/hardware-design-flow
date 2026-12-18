import pathlib
p = pathlib.Path(r"D:\大肥鱼工作区\circuit\phone-app\src\com\fanboard\tone\MainActivity.java")
s = p.read_text(encoding="utf-8")
s = s.replace('private static final String[] NAMES = {"STOP", "LOW", "HIGH", "TIMER30", "RESET", "HEARTBEAT"};',
              'private static final String[] NAMES = {"停止", "低速", "高速", "定时30", "复位", "心跳"};')
s = s.replace('sub.setText("听筒输出 · 1k STOP / 2k LOW / 3k HIGH / 4k TIMER30 / 5k RESET / 6k HEARTBEAT");',
              'sub.setText("听筒输出 · 1k 停止 / 2k 低速 / 3k 高速 / 4k 定时30 / 5k 复位 / 6k 心跳");')
p.write_text(s, encoding="utf-8")

p2 = pathlib.Path(r"D:\大肥鱼工作区\circuit\phone-app\make_preview.py")
s2 = p2.read_text(encoding="utf-8")
s2 = s2.replace('names = ["1 kHz · STOP", "2 kHz · LOW", "3 kHz · HIGH", "4 kHz · TIMER30", "5 kHz · RESET", "6 kHz · HEARTBEAT"]',
                'names = ["1 kHz · 停止", "2 kHz · 低速", "3 kHz · 高速", "4 kHz · 定时30", "5 kHz · 复位", "6 kHz · 心跳"]')
s2 = s2.replace('t(270, 146, "听筒输出 · 1k STOP / 2k LOW / 3k HIGH", 12, "#667085")',
                't(270, 146, "听筒输出 · 1k 停止 / 2k 低速 / 3k 高速", 12, "#667085")')
s2 = s2.replace('t(270, 164, "4k TIMER30 / 5k RESET / 6k HEARTBEAT", 12, "#667085")',
                't(270, 164, "4k 定时30 / 5k 复位 / 6k 心跳", 12, "#667085")')
p2.write_text(s2, encoding="utf-8")

p3 = pathlib.Path(r"D:\大肥鱼工作区\circuit\phone-app\README.md")
s3 = p3.read_text(encoding="utf-8")
s3 = s3.replace("| 1 kHz | STOP | 停 |", "| 1 kHz | 停止 | 停 |")
s3 = s3.replace("| 2 kHz | LOW | 低速 |", "| 2 kHz | 低速 | 低速 |")
s3 = s3.replace("| 3 kHz | HIGH | 高速 |", "| 3 kHz | 高速 | 高速 |")
s3 = s3.replace("| 4 kHz | TIMER30 | 定时 30 min |", "| 4 kHz | 定时30 | 定时 30 min |")
s3 = s3.replace("| 5 kHz | RESET | 复位 |", "| 5 kHz | 复位 | 复位 |")
s3 = s3.replace("| 6 kHz | HEARTBEAT | 心跳 |", "| 6 kHz | 心跳 | 心跳 |")
p3.write_text(s3, encoding="utf-8")
print("renamed")
