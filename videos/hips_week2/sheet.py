# python sheet.py out.png ex1,ex2,...   (timeline must be built) -> contact sheet of key moments
import json, sys, subprocess, os
from PIL import Image
TL = json.loads(open('work/timeline.js').read()[len('window.TL = '):-2])
exs = sys.argv[2].split(','); ts = []
for ex in exs:
    segs = [s for s in TL['segs'] if s.get('ex') == ex and s.get('set') == 1]
    for ph in ('setup', 'ready', 'go', 'pause', 'back', 'into', 'hold', 'switch'):
        for s in segs:
            if s['phase'] == ph and s.get('rep', 0) in (0, 3):
                ts.append(round(s['t1'] - 0.05 if ph in ('go', 'ready', 'setup', 'into') else (s['t0'] + s['t1']) / 2, 2)); break
    hs = [s for s in segs if s['phase'] == 'hold' and s.get('side') == 2]
    if hs: ts.append(round((hs[0]['t0'] + hs[0]['t1']) / 2, 2))
ts = sorted(set(ts)); d = 'work/sheet'; subprocess.run('rm -rf ' + d, shell=True)
subprocess.run(['node', 'render.js', d, '24', ','.join(map(str, ts))], check=True, stdout=subprocess.DEVNULL)
fs = sorted(os.listdir(d), key=lambda f: float(f[1:-4]))
ims = [Image.open(f'{d}/{f}').crop((0, 250, 1080, 1650)).resize((270, 350)) for f in fs]; cols = 7
S = Image.new('RGB', (270 * cols, 350 * ((len(ims) + cols - 1) // cols)), 'white')
for i, im in enumerate(ims): S.paste(im, ((i % cols) * 270, (i // cols) * 350))
S.save(sys.argv[1]); print(len(ims), 'frames')
