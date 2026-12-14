# Listens to every short clip (counting, "Hold.", "Last one!"...) with speech recognition.
# Wrong word -> clip deleted so synth.py makes it again. Extra noise after the word -> trimmed off.
import os, sys, re, glob, subprocess, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import plan
from faster_whisper import WhisperModel
L = plan.all_lines((1, 2, 3, 4)); m = WhisperModel('base', compute_type='int8')
m2 = WhisperModel('small', compute_type='int8')  # second listener: short clips (0.4 s) often fool one model
import numpy as np
from faster_whisper.audio import decode_audio
def second_opinion(p):
    a = decode_audio(p); pad = np.zeros(8000, dtype=a.dtype)  # half a second of silence each side
    return ''.join(s.text for s in m2.transcribe(np.concatenate([pad, a, pad]), language='en', beam_size=5)[0])
from check_voice_norm import norm
bad = 0
for k, text in L.items():
    p = f'{HERE}/work/voice/{k}.wav'
    if not os.path.exists(p) or len(text.split()) > 3: continue
    okf = p[:-4] + '.ok'
    if os.path.exists(okf) and os.path.getmtime(okf) >= os.path.getmtime(p): continue   # cut from a count that was heard right
    segs = list(m.transcribe(p, language='en', beam_size=5, word_timestamps=True)[0])
    words = [w for s in segs for w in (s.words or [])]
    heard = ' '.join(w.word for w in words)
    ok = lambda h: difflib.SequenceMatcher(None, norm(text), norm(h)[:len(norm(text))]).ratio() >= 0.99
    if not words or not ok(heard):
        h2 = second_opinion(p)
        if ok(h2): print('ok (2nd listener)', k, repr(h2)); continue
        print('REMAKE', k, repr(text), 'heard', repr(heard), '/', repr(h2)); os.remove(p); bad += 1; continue
    n = len(norm(text)); end = words[min(n, len(words)) - 1].end + 0.15
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
    if dur > end + 0.2:
        tmp = p + '.tmp.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-t', f'{end:.3f}', '-af', 'afade=t=out:st=%.3f:d=0.08' % (end - 0.08), '-ar', '44100', '-ac', '1', tmp], check=True)
        os.replace(tmp, p); print('trimmed', k, f'{dur:.2f}s -> {end:.2f}s')
print('bad', bad)
