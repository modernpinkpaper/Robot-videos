# Backup for very short lines the voice keeps saying wrong ("Six." -> "not five").
# Chatterbox is bad at one-word clips, so we record the word inside a short count
# ("Five. Six.") and cut out only the target word. Same words, same LILY voice.
# Runs with CHATTERBOX_PY. Only touches clips that are missing (deleted by check_voice.py).
import os, sys, re, json, subprocess, tempfile, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import plan
import numpy as np
from faster_whisper.audio import decode_audio
from check_voice_norm import norm
from faster_whisper import WhisperModel
WM = WhisperModel('small', compute_type='int8')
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
redo = 'REDO' in os.environ  # cut again from carriers already made
print(len(todo), 'to cut', list(todo), flush=True)
if not todo: sys.exit()
os.makedirs(f'{HERE}/work/cc', exist_ok=True)
if not redo:
    rows = [dict(who='LILY', text=carrier(k, t), emo='happy', out=f'{HERE}/work/cc/{k}.wav') for k, t in todo.items()]
    jf = tempfile.mktemp(suffix='.json'); json.dump(rows, open(jf, 'w'))
    subprocess.run([sys.executable, ROOT + '/voices/human_tts.py', jf], check=True)
for k, t in todo.items():
    src = f'{HERE}/work/cc/{k}.wav'
    if not os.path.exists(src): continue
    heard = ''.join(x.text for x in WM.transcribe(src, language='en', beam_size=5)[0])
    if norm(heard) != norm(carrier(k, t)):   # the whole count must be heard right, in order
        print('carrier wrong', k, repr(heard)); os.remove(src); continue
    # whisper word times are too rough here, so cut at the longest silence: the target is the speech after it
    a16 = decode_audio(src); f = 800  # 50 ms frames at 16 kHz
    loud = np.array([np.sqrt((a16[i:i + f] ** 2).mean()) for i in range(0, len(a16) - f, f)]) > 0.03
    on = np.flatnonzero(loud)
    if len(on) < 2: print('silent', k); os.remove(src); continue
    gaps = np.diff(on); g = int(np.argmax(gaps))
    if gaps[g] < 4: print('no pause', k); os.remove(src); continue   # need 0.2 s of quiet between the words
    a = max(0.0, on[g + 1] * 0.05 - 0.08); b = min(len(a16) / 16000, (on[-1] + 1) * 0.05 + 0.15)
    out = f'{HERE}/work/voice/{k}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-t', f'{b - a:.3f}', '-af',   # -ss before -i: times restart at 0 so the fades line up
                    f'afade=t=in:d=0.03,afade=t=out:st={max(0, b - a - 0.08):.3f}:d=0.08', '-ar', '44100', '-ac', '1', out], check=True)
    vol = subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'volumedetect', '-f', 'null', '/dev/null'], capture_output=True, text=True).stderr
    if float(re.search(r'max_volume: (-?[\d.]+)', vol).group(1)) < -20: print('too quiet', k); os.remove(out); continue
    open(out[:-4] + '.ok', 'w').write(heard)   # check_voice.py trusts this clip (lone numbers fool the listener)
    print('cut', k, f'{a:.2f}-{b:.2f}s', 'carrier heard', repr(heard))
