# 风扇音频命令（手机端上位机雏形）

一个最小 Android APK：通过**听筒**播放 1k–6k 正弦波，供风扇板识别。

| 频率 | 名称 | 说明 |
|---|---|---|
| 1 kHz | STOP | 停 |
| 2 kHz | LOW | 低速 |
| 3 kHz | HIGH | 高速 |
| 4 kHz | TIMER30 | 定时 30 min |
| 5 kHz | RESET | 复位 |
| 6 kHz | HEARTBEAT | 心跳 |

## 实现

- UI：`src/com/fanboard/tone/MainActivity.java`（纯代码布局，无 AndroidX）
- 音频：`AudioManager.MODE_IN_COMMUNICATION` → `setCommunicationDevice(TYPE_BUILTIN_EARPIECE)`（API 31+）/ `setSpeakerphoneOn(false)` → `AudioTrack`，48 kHz/单声道/16bit 正弦
- 权限：`MODIFY_AUDIO_SETTINGS`
- 采样率 48 kHz，10 ms 渐入避免爆音；音量滑块直接调正弦幅度

## 构建（不依赖 Gradle）

```powershell
powershell -ExecutionPolicy Bypass -File phone-app\build.ps1
```

用 Android SDK build-tools 直接走 `javac → d8 → aapt2 → zipalign → apksigner`，输出 `out/fan-tone.apk`。

## 安装

```powershell
adb install -r phone-app\out\fan-tone.apk
```

## 界面预览

`preview.svg` / `preview.png`（由 `make_preview.py` 生成，按实际布局画）。
