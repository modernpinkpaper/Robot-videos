# Voice-over + timeline for the chibi tutorial.   python3 build_audio.py   (needs CHATTERBOX_PY)
import json, os, sys, wave, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
sys.path.insert(0, ROOT + '/voices'); from speak import synth_lines
VOICE = os.environ.get('COACH_VOICE', 'LILY')
rows = json.load(open(HERE + '/script.json'))
todo = []
for i, r in enumerate(rows):
    r['out'] = f'{HERE}/work/l{i:02d}.wav'
    if not os.path.exists(r['out']): todo.append(dict(who=VOICE, text=r['text'], emo=r['emo'], out=r['out']))
if todo: synth_lines(todo, 'explainer')
dur = lambda p: (lambda w: w.getnframes() / w.getframerate())(wave.open(p))
MIN = {'title': 2.4, 'ink': 6.5, 'hair': 4.2, 'hair_detail': 4.0, 'skin': 3.8, 'done': 3.5}
steps, t = [], 0.0
for r in rows:
    d = dur(r['out']); length = max(d + 1.0, MIN.get(r['step'], 3.2))
    steps.append({'id': r['step'], 'text': r['text'], 'start': round(t, 3), 'dur': round(length, 3), 'voice': round(d, 3), 'wav': r['out']})
    t += length
total = round(t + 0.5, 3)
json.dump({'steps': steps, 'total': total}, open(HERE + '/work/timeline.json', 'w'), indent=1)
inp = sum([['-i', s['wav']] for s in steps], [])
fl = ''.join(f"[{i}]adelay={int((s['start']+0.15)*1000)}|{int((s['start']+0.15)*1000)}[a{i}];" for i, s in enumerate(steps))
fl += ''.join(f'[a{i}]' for i in range(len(steps))) + f'amix=inputs={len(steps)}:normalize=0,apad,atrim=0:{total},loudnorm=I=-16:TP=-1.5[o]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[o]', '-ar', '44100', '-ac', '2', HERE + '/work/voice.wav'], check=True)
print('total', total)
