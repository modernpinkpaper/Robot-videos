# Listens to every short clip (counting, "Hold.", "Last one!"...) with speech recognition.
# Wrong word -> clip deleted so synth.py makes it again. Extra noise after the word -> trimmed off.
import os, sys, re, glob, subprocess, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import plan
from faster_whisper import WhisperModel
L = plan.all_lines((1, 2, 3, 4)); m = WhisperModel('base', compute_type='int8')
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def say(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
    return str(n)
# whisper often writes numbers as digits ("27"): turn them back into words before comparing
SAME = {'too': 'two', 'to': 'two', 'for': 'four', 'backflat': 'back flat', 'ate': 'eight'}  # sound the same
norm0 = lambda t: re.sub(r"[^a-z ]", '', re.sub(r'\d+', lambda g: ' ' + say(g.group()) + ' ', t.lower().replace('-', ' '))).split()
norm = lambda t: ' '.join(SAME.get(w, w) for w in norm0(t)).split()
bad = 0
for k, text in L.items():
    p = f'{HERE}/work/voice/{k}.wav'
    if not os.path.exists(p) or len(text.split()) > 3: continue
    segs = list(m.transcribe(p, language='en', beam_size=5, word_timestamps=True)[0])
    words = [w for s in segs for w in (s.words or [])]
    heard = ' '.join(w.word for w in words)
    if difflib.SequenceMatcher(None, norm(text), norm(heard)[:len(norm(text))]).ratio() < 0.99 or not words:
        print('REMAKE', k, repr(text), 'heard', repr(heard)); os.remove(p); bad += 1; continue
    n = len(norm(text)); end = words[min(n, len(words)) - 1].end + 0.15
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
    if dur > end + 0.2:
        tmp = p + '.tmp.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-t', f'{end:.3f}', '-af', 'afade=t=out:st=%.3f:d=0.08' % (end - 0.08), '-ar', '44100', '-ac', '1', tmp], check=True)
        os.replace(tmp, p); print('trimmed', k, f'{dur:.2f}s -> {end:.2f}s')
print('bad', bad)
