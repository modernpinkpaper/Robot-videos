# Backup for very short lines the voice keeps saying wrong ("Six." -> "not five").
# Chatterbox is bad at one-word clips, so we record the word inside a short count
# ("Five. Six.") and cut out only the target word. Same words, same LILY voice.
# Runs with CHATTERBOX_PY. Only touches clips that are missing (deleted by check_voice.py).
import os, sys, re, json, subprocess, tempfile, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import plan
from check_voice_norm import norm
from faster_whisper import WhisperModel
ROOT = HERE + '/../..'
L = plan.all_lines((1, 2, 3, 4))
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def word(n): return ONES[n] if n < 20 else TENS[n // 10] + ('' if n % 10 == 0 else '-' + ONES[n % 10])
def carrier(k, text):
    m = re.fullmatch(r'n(\d+)', k)
    if m:
        n = int(m.group(1)); return ('Ready.' if n == 1 else word(n - 1).capitalize() + '.') + ' ' + text
    m = re.fullmatch(r'set(\d+)', k)
    if m and int(m.group(1)) > 1: return f'Set {word(int(m.group(1)) - 1)}. ' + text
    return None
todo = {k: t for k, t in L.items() if not os.path.exists(f'{HERE}/work/voice/{k}.wav') and carrier(k, t)}
print(len(todo), 'to cut', list(todo), flush=True)
if not todo: sys.exit()
os.makedirs(f'{HERE}/work/cc', exist_ok=True)
rows = [dict(who='LILY', text=carrier(k, t), emo='happy', out=f'{HERE}/work/cc/{k}.wav') for k, t in todo.items()]
jf = tempfile.mktemp(suffix='.json'); json.dump(rows, open(jf, 'w'))
subprocess.run([sys.executable, ROOT + '/voices/human_tts.py', jf], check=True)
m = WhisperModel('small', compute_type='int8')
for k, t in todo.items():
    src = f'{HERE}/work/cc/{k}.wav'
    if not os.path.exists(src): continue
    words = [w for s in m.transcribe(src, language='en', beam_size=5, word_timestamps=True)[0] for w in (s.words or [])]
    want = norm(t); got = [norm(w.word) for w in words]
    # find the last run of whisper words that spells the target
    hit = None
    for i in range(len(words)):
        for j in range(i + 1, len(words) + 1):
            if sum(got[i:j], []) == want: hit = (i, j)
    if not hit: print('no match', k, [w.word for w in words]); os.remove(src); continue
    a = max(0.0, words[hit[0]].start - 0.06); b = words[hit[1] - 1].end + 0.15
    out = f'{HERE}/work/voice/{k}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-af',
                    f'afade=t=in:d=0.03,afade=t=out:st={max(0, b - a - 0.08):.3f}:d=0.08', '-ar', '44100', '-ac', '1', out], check=True)
    print('cut', k, f'{a:.2f}-{b:.2f}s')
