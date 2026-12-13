# Makes the voice-over and the timeline the animation follows.
#   python3 build_audio.py      (needs CHATTERBOX_PY, see voices/README.md)
import json, os, sys, wave, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
sys.path.insert(0, ROOT + '/voices'); from speak import synth_lines
VOICE = os.environ.get('COACH_VOICE', 'LILY')
rows = json.load(open(HERE + '/script.json')); os.makedirs(HERE + '/work', exist_ok=True)
todo = []
for i, r in enumerate(rows):
    r['out'] = f'{HERE}/work/l{i:02d}.wav'
    if not os.path.exists(r['out']): todo.append(dict(who=VOICE, text=r['text'], emo=r['emo'], out=r['out']))
if todo: synth_lines(todo, 'explainer')
dur = lambda p: (lambda w: w.getnframes() / w.getframerate())(wave.open(p))
GAP, SCENE_GAP = 0.35, 0.5
TAIL = {'intro': 0.4, 'test': 0.8, 'lift': 2.0, 'push': 1.5, 'rest': 0.6, 'reach': 1.5, 'retest': 1.2}
scenes, t = [], 0.0
for i, r in enumerate(rows):
    if not scenes or scenes[-1]['id'] != r['scene']:
        if scenes: s = scenes[-1]; s['dur'] = round(t - s['start'] + TAIL[s['id']], 3); t = s['start'] + s['dur'] + SCENE_GAP * 0
        scenes.append({'id': r['scene'], 'start': round(t, 3), 'lines': []}); t += 0.3
    d = dur(r['out']); s = scenes[-1]
    s['lines'].append({'text': r['text'], 'start': round(t - s['start'], 3), 'end': round(t - s['start'] + d, 3), 'wav': r['out'], 'abs': round(t, 3)})
    t += d + GAP
s = scenes[-1]; s['dur'] = round(t - s['start'] + TAIL[s['id']], 3)
total = round(s['start'] + s['dur'] + 0.5, 3)
tl = {'scenes': scenes, 'total': total}
json.dump(tl, open(HERE + '/work/timeline.json', 'w'), indent=1)
open(HERE + '/work/timeline.js', 'w').write('window.TL = ' + json.dumps(tl) + ';\n')
# mix: place each line at its absolute time
lines = [l for s in scenes for l in s['lines']]
inp = sum([['-i', l['wav']] for l in lines], [])
fl = ''.join(f"[{i}]adelay={int(l['abs']*1000)}|{int(l['abs']*1000)}[a{i}];" for i, l in enumerate(lines))
fl += ''.join(f'[a{i}]' for i in range(len(lines))) + f'amix=inputs={len(lines)}:normalize=0,apad,atrim=0:{total},loudnorm=I=-16:TP=-1.5[o]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[o]', '-ar', '44100', '-ac', '2', HERE + '/work/voice.wav'], check=True)
print('total', total, 'scenes', [(s['id'], s['dur']) for s in scenes])
