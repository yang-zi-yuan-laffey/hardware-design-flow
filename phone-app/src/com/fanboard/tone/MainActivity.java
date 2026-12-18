package com.fanboard.tone;

import android.app.Activity;
import android.content.Context;
import android.graphics.Color;
import android.media.AudioAttributes;
import android.media.AudioDeviceInfo;
import android.media.AudioFormat;
import android.media.AudioManager;
import android.media.AudioTrack;
import android.os.Build;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.view.WindowManager;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.SeekBar;
import android.widget.TextView;

/**
 * 风扇音频命令 · 最小上位机
 *
 * 通过听筒（通信模式）输出 1k–6k 正弦波：
 *   1 kHz STOP / 2 kHz LOW / 3 kHz HIGH / 4 kHz TIMER30 / 5 kHz RESET / 6 kHz HEARTBEAT
 */
public class MainActivity extends Activity {

    private static final int SR = 48000;
    private static final int[] FREQS = {1000, 2000, 3000, 4000, 5000, 6000};
    private static final String[] NAMES = {"STOP", "LOW", "HIGH", "TIMER30", "RESET", "HEARTBEAT"};
    private static final double PEAK = 30000.0;

    private AudioManager am;
    private AudioTrack track;
    private Thread worker;
    private volatile boolean playing = false;
    private volatile double toneFreq = 1000.0;
    private volatile float amplitude = 1.0f;
    private TextView status;
    private TextView volLabel;

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        am = (AudioManager) getSystemService(Context.AUDIO_SERVICE);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(22), dp(28), dp(22), dp(20));
        root.setBackgroundColor(Color.parseColor("#F4F6FA"));

        TextView title = new TextView(this);
        title.setText("风扇音频命令");
        title.setTextSize(26);
        title.setTextColor(Color.parseColor("#1A1A1A"));
        title.setGravity(Gravity.CENTER_HORIZONTAL);
        root.addView(title);

        TextView sub = new TextView(this);
        sub.setText("听筒输出 · 1k STOP / 2k LOW / 3k HIGH / 4k TIMER30 / 5k RESET / 6k HEARTBEAT");
        sub.setTextSize(12);
        sub.setTextColor(Color.parseColor("#667085"));
        sub.setGravity(Gravity.CENTER_HORIZONTAL);
        sub.setPadding(0, dp(6), 0, dp(10));
        root.addView(sub);

        status = new TextView(this);
        status.setText("未播放");
        status.setTextSize(16);
        status.setTextColor(Color.parseColor("#667085"));
        status.setGravity(Gravity.CENTER_HORIZONTAL);
        status.setPadding(0, dp(6), 0, dp(14));
        root.addView(status);

        // 6 个命令音：3 行 × 2 列
        for (int row = 0; row < 3; row++) {
            LinearLayout r = new LinearLayout(this);
            r.setOrientation(LinearLayout.HORIZONTAL);
            for (int c = 0; c < 2; c++) {
                final int idx = row * 2 + c;
                Button b = new Button(this);
                b.setText(String.format("%d kHz · %s", FREQS[idx] / 1000, NAMES[idx]));
                b.setTextSize(15);
                b.setAllCaps(false);
                LinearLayout.LayoutParams lp =
                        new LinearLayout.LayoutParams(0, dp(66), 1f);
                lp.setMargins(dp(4), dp(4), dp(4), dp(4));
                b.setLayoutParams(lp);
                b.setOnClickListener(new View.OnClickListener() {
                    @Override
                    public void onClick(View v) {
                        play(idx);
                    }
                });
                r.addView(b);
            }
            root.addView(r);
        }

        // 停止
        Button stop = new Button(this);
        stop.setText("停止");
        stop.setTextSize(17);
        stop.setAllCaps(false);
        stop.setBackgroundColor(Color.parseColor("#C0392B"));
        stop.setTextColor(Color.WHITE);
        LinearLayout.LayoutParams stlp =
                new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(58));
        stlp.topMargin = dp(16);
        stop.setLayoutParams(stlp);
        stop.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                stopTone(true);
            }
        });
        root.addView(stop);

        // 音量
        volLabel = new TextView(this);
        volLabel.setText("音量 100%");
        volLabel.setTextSize(14);
        volLabel.setTextColor(Color.parseColor("#344054"));
        volLabel.setPadding(0, dp(18), 0, dp(4));
        root.addView(volLabel);

        SeekBar sb = new SeekBar(this);
        sb.setMax(100);
        sb.setProgress(100);
        sb.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener() {
            @Override
            public void onProgressChanged(SeekBar seekBar, int progress, boolean fromUser) {
                amplitude = progress / 100f;
                volLabel.setText("音量 " + progress + "%");
            }

            @Override
            public void onStartTrackingTouch(SeekBar seekBar) {
            }

            @Override
            public void onStopTrackingTouch(SeekBar seekBar) {
            }
        });
        root.addView(sb);

        TextView note = new TextView(this);
        note.setText("提示：声音走通信模式（听筒）。若听到的是扬声器，请把手机音量键调到最大，或检查系统是否接管了通话路由。");
        note.setTextSize(12);
        note.setTextColor(Color.parseColor("#98A2B3"));
        note.setPadding(0, dp(16), 0, 0);
        root.addView(note);

        setContentView(root);
    }

    /** 通信模式 + 听筒设备 */
    private void routeToEarpiece() {
        am.setMode(AudioManager.MODE_IN_COMMUNICATION);
        am.setSpeakerphoneOn(false);
        if (Build.VERSION.SDK_INT >= 31) {
            try {
                for (AudioDeviceInfo d : am.getAvailableCommunicationDevices()) {
                    if (d.getType() == AudioDeviceInfo.TYPE_BUILTIN_EARPIECE) {
                        am.setCommunicationDevice(d);
                        break;
                    }
                }
            } catch (Exception ignored) {
            }
        }
        try {
            int max = am.getStreamMaxVolume(AudioManager.STREAM_VOICE_CALL);
            am.setStreamVolume(AudioManager.STREAM_VOICE_CALL, max, 0);
        } catch (Exception ignored) {
        }
    }

    private void play(int idx) {
        if (idx < 0 || idx >= FREQS.length) return;
        stopTone(false);
        routeToEarpiece();
        toneFreq = FREQS[idx];

        int minBuf = AudioTrack.getMinBufferSize(
                SR, AudioFormat.CHANNEL_OUT_MONO, AudioFormat.ENCODING_PCM_16BIT);

        AudioAttributes attrs = new AudioAttributes.Builder()
                .setUsage(AudioAttributes.USAGE_VOICE_COMMUNICATION)
                .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
                .build();
        AudioFormat fmt = new AudioFormat.Builder()
                .setEncoding(AudioFormat.ENCODING_PCM_16BIT)
                .setSampleRate(SR)
                .setChannelMask(AudioFormat.CHANNEL_OUT_MONO)
                .build();

        track = new AudioTrack.Builder()
                .setAudioAttributes(attrs)
                .setAudioFormat(fmt)
                .setBufferSizeInBytes(Math.max(minBuf * 2, 8192))
                .setTransferMode(AudioTrack.MODE_STREAM)
                .build();
        track.play();
        playing = true;

        worker = new Thread(new Runnable() {
            @Override
            public void run() {
                short[] buf = new short[1024];
                double phase = 0.0;
                double dph = 2.0 * Math.PI * toneFreq / SR;
                float gain = 0f;                       // 10 ms 渐入，避免爆音
                float gstep = 1f / (0.01f * SR);
                while (playing && track != null) {
                    float a = amplitude * (float) PEAK;
                    for (int i = 0; i < buf.length; i++) {
                        if (gain < 1f) gain = Math.min(1f, gain + gstep);
                        buf[i] = (short) (a * gain * Math.sin(phase));
                        phase += dph;
                        if (phase > 2.0 * Math.PI) phase -= 2.0 * Math.PI;
                    }
                    int w = track.write(buf, 0, buf.length);
                    if (w < 0) break;
                }
            }
        }, "tone");
        worker.start();

        status.setText("正在播放 " + (FREQS[idx] / 1000) + " kHz · " + NAMES[idx]);
    }

    private void stopTone(boolean updateStatus) {
        playing = false;
        if (worker != null) {
            try {
                worker.join(300);
            } catch (InterruptedException ignored) {
            }
            worker = null;
        }
        if (track != null) {
            try {
                track.stop();
            } catch (Exception ignored) {
            }
            try {
                track.release();
            } catch (Exception ignored) {
            }
            track = null;
        }
        if (updateStatus && status != null) status.setText("未播放");
    }

    @Override
    protected void onPause() {
        super.onPause();
        stopTone(true);
    }

    @Override
    protected void onDestroy() {
        stopTone(false);
        try {
            if (Build.VERSION.SDK_INT >= 31) am.clearCommunicationDevice();
            am.setSpeakerphoneOn(false);
            am.setMode(AudioManager.MODE_NORMAL);
        } catch (Exception ignored) {
        }
        super.onDestroy();
    }
}
