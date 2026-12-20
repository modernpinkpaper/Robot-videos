# Original beat track for the follow-along (no voice). One count = 0.6 s (100 BPM).
# Soft piano-like chords + bass + a woodblock tick on every count, louder on count 1. Written fresh here, not a copy of any song.
import numpy as np, wave, json, subprocess
SR = 44100; BEAT = 0.6; INTRO, READY, OUTRO = 10, 4, 12
moves = [16] * 13
segs = []; b = INTRO
for i, n in enumerate(moves): segs.append(('ready', i, b, b + READY)); b += READY; segs.append(('move', i, b, b + n)); b += n
total_beats = b + OUTRO; T = total_beats * BEAT + 1.0
out = np.zeros(int(T * SR))
def note(f, t0, dur, amp, kind='pluck'):
    n = int(dur * SR); tt = np.arange(n) / SR
    if kind == 'pluck': w = np.sin(2*np.pi*f*tt) + 0.35*np.sin(4*np.pi*f*tt) + 0.12*np.sin(6*np.pi*f*tt); env = np.exp(-tt * 5.5) * np.minimum(1, tt / 0.005)
    elif kind == 'pad': w = np.sin(2*np.pi*f*tt) + 0.2*np.sin(2*np.pi*f*1.003*tt); env = np.minimum(1, tt / 0.4) * np.minimum(1, (dur - tt) / 0.5)
    elif kind == 'bass': w = np.sin(2*np.pi*f*tt) + 0.25*np.sin(4*np.pi*f*tt); env = np.exp(-tt * 4) * np.minimum(1, tt / 0.004)
    elif kind == 'tick': w = np.sin(2*np.pi*f*tt) * np.exp(-tt * 60) + 0.3*np.random.RandomState(1).randn(n) * np.exp(-tt * 120); env = 1
    i0 = int(t0 * SR); seg = out[i0:i0 + n]; seg += (w * env * amp)[:len(seg)]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
# chord loop over 8 counts: C  Am  F  G (2 counts each)
CH = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [59, 62, 67])]
MEL = [72, 76, 79, 76, 74, 72, 74, 71]  # a simple bright line, one note per count
def bar(b0, nbeats, level=1.0, calm=False):
    for k in range(nbeats):
        t = (b0 + k) * BEAT; root, ch = CH[(k % 8) // 2]
        note(hz(1500 if False else 84 if k % 8 == 0 else 79), t, 0.12, (0.32 if k % 8 == 0 else 0.2) * level, 'tick') if not calm else note(hz(79), t, 0.12, 0.1, 'tick')
        if k % 2 == 0: note(hz(root), t, BEAT * 2, 0.32 * level, 'bass'); [note(hz(m), t, BEAT * 2, 0.09 * level, 'pad') for m in ch]
        if not calm:
            [note(hz(m), t + BEAT / 2, 0.4, 0.07 * level) for m in ch]  # offbeat chord stab
            note(hz(MEL[k % 8] + (0 if (k // 8) % 2 == 0 else -5 if k % 8 in (2, 3) else 0)), t, 0.5, 0.11 * level)
for kind, i, b0, b1 in segs:
    if kind == 'ready': bar(b0, b1 - b0, 0.55)
    else: bar(b0, b1 - b0, 1.0, calm=(i == 12))
# intro and outro: gentle pads, a soft tick in the last 4 intro beats
for k in range(0, INTRO, 2): root, ch = CH[(k % 8) // 2]; [note(hz(m), k * BEAT, BEAT * 2.2, 0.08, 'pad') for m in ch]; note(hz(root), k * BEAT, BEAT * 2, 0.18, 'bass')
ob = total_beats - OUTRO
for m in [48, 60, 64, 67, 72]: note(hz(m), ob * BEAT, 4.5, 0.12, 'pad')
for m in [72, 76, 79, 84]: note(hz(m), ob * BEAT + 0.2 * [72, 76, 79, 84].index(m), 1.2, 0.1)
out = out[:int((total_beats * BEAT) * SR)]
out = out / np.max(np.abs(out)) * 0.85
pcm = (out * 32767).astype(np.int16)
with wave.open('audio.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('audio', total_beats * BEAT, 's')
