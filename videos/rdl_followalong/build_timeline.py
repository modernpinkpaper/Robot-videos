# Times every line and every movement from the real voice clip lengths, writes work/timeline.js and work/voice.wav.
#   python3 build_timeline.py [--estimate]   (--estimate: guess clip lengths, for layout checks before the voice exists)
import os, sys, json, wave, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import lines as LN
EST = '--estimate' in sys.argv
KEY = LN.unique_texts()
def dur(text):
    p = f"{HERE}/work/{KEY[text]}.wav"
    if os.path.exists(p) and not EST:
        w = wave.open(p); return w.getnframes() / w.getframerate()
    return 0.35 + 0.33 * len(text.split())
DOWN, HOLDT, UP, RESET = 2.0, 2.0, 2.0, 0.2
L, S = [], []            # spoken lines, movement segments
def say(t, text): d = dur(text); L.append(dict(t=round(t, 3), d=round(d, 3), text=text, key=KEY[text])); return t + d
def seg(t0, t1, phase, **kw): S.append(dict(t0=round(t0, 3), t1=round(t1, 3), phase=phase, **kw))
t = 0.3
e = say(t, LN.INTRO['i0']); seg(0, e + 0.2, 'title', side=1); t = e + 0.25
e = say(t, LN.INTRO['i1']); seg(t, e + 0.1, 'setup1', side=1); t = e + 0.2
e = say(t, LN.INTRO['i2']); seg(t, e + 0.1, 'setup2', side=1); t = e + 0.3
# teaching rep (rep 1)
e = say(t, LN.DEMO['d0']); dn_end = max(t + DOWN, e); seg(t, dn_end, 'down', side=1, rep=1, demo=True); t = dn_end
e = say(t, LN.DEMO['d1']); h_end = e + 1.2; seg(t, h_end, 'hold', side=1, rep=1, demo=True); t = h_end
e = say(t, LN.DEMO['d2']); up_end = max(t + UP, e); seg(t, up_end, 'up', side=1, rep=1, demo=True); t = up_end + 0.3
e = say(t, LN.GO['g0']); seg(t, e + 0.3, 'stand', side=1, rep=1); t = e + 0.3
def reps(side, cues, t):
    first = min(cues)
    for r in sorted(cues):
        dn, up = cues[r]
        dl = max(DOWN, dur(dn) + 0.15)   # a long cue stretches the down move so it never runs into "Hold."
        say(t, dn); seg(t, t + dl, 'down', side=side, rep=r)
        say(t + dl, LN.HOLD['hold']); seg(t + dl, t + dl + HOLDT, 'hold', side=side, rep=r)
        e = say(t + dl + HOLDT, up); seg(t + dl + HOLDT, t + dl + HOLDT + UP, 'up', side=side, rep=r)
        t = max(t + dl + HOLDT + UP + RESET, e + 0.15)
        if r != max(cues): seg(S[-1]['t1'], t, 'stand', side=side, rep=r)
    return t
side1_start = t; t = reps(1, LN.SIDE1, t); side1_end = t
e = say(t + 0.2, LN.SWITCH['s0']); seg(t, e + 0.4, 'switch', side=2); t = e + 0.5
side2_start = t; t = reps(2, LN.SIDE2, t); side2_end = t
e = say(t + 0.3, LN.END['e0']); seg(t, e + 0.2, 'stand_end', side=2); t = e + 0.2
seg(t, t + 30, 'rest', side=2); t += 30
e = say(t + 0.1, LN.END['e1']); seg(t, e + 1.2, 'done', side=2); total = round(e + 1.4, 3)
TL = dict(lines=L, segs=S, total=total, side1=[side1_start, side1_end], side2=[side2_start, side2_end], reps=LN.REPS)
open(f'{HERE}/work/timeline.js', 'w').write('window.TL = ' + json.dumps(TL) + ';\n'); json.dump(TL, open(f'{HERE}/work/timeline.json', 'w'), indent=1)
over = [(a['text'], b['text']) for a, b in zip(L, L[1:]) if a['t'] + a['d'] > b['t'] + 0.02]
print('total', total, 'lines', len(L), 'overlaps', over)
if not EST:
    inp = sum([['-i', f"{HERE}/work/{l['key']}.wav"] for l in L], [])
    fl = ''.join(f"[{i}]adelay={int(l['t']*1000)}|{int(l['t']*1000)}[a{i}];" for i, l in enumerate(L))
    fl += ''.join(f'[a{i}]' for i in range(len(L))) + f'amix=inputs={len(L)}:normalize=0,apad,atrim=0:{total},loudnorm=I=-16:TP=-1.5[o]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fl, '-map', '[o]', '-ar', '44100', '-ac', '2', f'{HERE}/work/voice.wav'], check=True)
    print('wrote work/voice.wav')
