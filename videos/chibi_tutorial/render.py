# Marker drawing tutorial: the chibi girl drawn step by step on paper, top-down, like an art-marker reel.
#   python3 seg.py            (once: splits target.png into layers -> groups.npy)
#   python3 build_audio.py    (voice-over -> work/timeline.json, work/voice.wav)
#   python3 render.py [out.mp4] [--times 1,5,9 --sheet sheet.png]
# Deterministic: no randomness except a fixed seed.
import json, sys, subprocess, math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OW, OH, FPS = 720, 1280, 24
rng = np.random.default_rng(7)

# ---------- art layers ----------
TGT = np.asarray(Image.open(HERE + '/target.png').convert('RGB')).astype(np.float32)
AH, AW, _ = TGT.shape
G = np.load(HERE + '/groups.npy')
NAMES = ['bg', 'outline', 'skin', 'hair', 'shirt', 'jeans', 'shoes', 'eyes', 'cheeks']
M = {n: G == i for i, n in enumerate(NAMES)}
PAPER = np.array([251, 250, 246], np.float32)

def flat(name, lighten=0):
    px = TGT[M[name]]; c = np.median(px, axis=0) + lighten
    return np.clip(c, 0, 255)

# ---------- paths ----------
def serpentine(mask, r):
    n, lbl, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8))
    comps = sorted([i for i in range(1, n) if st[i, 4] > 150], key=lambda i: (st[i, 1] // 120, st[i, 0]))
    paths = []
    for i in comps:
        x, y, w, h, _ = st[i]; m = lbl == i; pts = []; flip = False
        for yy in np.arange(y + r * 0.5, y + h, r * 1.25):
            row = np.where(m[int(yy)])[0]
            if len(row) == 0: continue
            cuts = np.where(np.diff(row) > 1)[0]
            runs = [(row[a], row[b]) for a, b in zip(np.r_[0, cuts + 1], np.r_[cuts, len(row) - 1])]
            if flip: runs = [(b, a) for a, b in runs[::-1]]
            for a, b in runs: pts += [(a, yy), (b, yy)]
            flip = not flip
        if pts: paths.append(np.array(pts, np.float32))
    return paths

def trace(mask):
    cs, _ = cv2.findContours(mask.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    cs = [c[::3, 0, :].astype(np.float32) for c in cs if len(c) > 40]
    cs.sort(key=lambda c: (c[:, 1].min() // 90, c[:, 0].min()))
    return cs

def ellipse_pts(cx, cy, rx, ry, a0=0, a1=360, wob=0.0):
    t = np.radians(np.linspace(a0, a1, 90)); j = 1 + wob * np.sin(t * 3 + 1)
    return np.stack([cx + rx * np.cos(t) * j, cy + ry * np.sin(t) * j], 1).astype(np.float32)
line = lambda *p: np.array(p, np.float32)

# pencil construction (art pixel coords), a teacher's chibi block-in
SK_HEAD = [ellipse_pts(480, 470, 300, 300, -90, 270, 0.01),
           line((480, 190), (486, 760)), line((205, 590), (760, 590)),           # centre and eye line
           ellipse_pts(480, 470, 330, 140, 200, 340)]                            # hairline arc
SK_BODY = [line((350, 800), (330, 1050), (630, 1050), (610, 800), (350, 800)),   # torso box
           line((395, 1050), (390, 1450)), line((565, 1050), (570, 1450)),       # legs
           line((340, 820), (270, 1160)), line((620, 820), (690, 1160)),         # arms
           ellipse_pts(415, 1490, 60, 30), ellipse_pts(545, 1490, 60, 30),       # shoes
           line((180, 1100), (300, 620)), line((780, 1100), (660, 620))]         # hair fall

# ---------- steps ----------
# kind: sketch | paint | erase | none.   tool: pencil | marker | eraser
def mk_steps():
    S = {}
    S['title'] = dict(kind='none')
    S['sketch_head'] = dict(kind='sketch', paths=SK_HEAD, tool='pencil')
    S['sketch_body'] = dict(kind='sketch', paths=SK_BODY, tool='pencil')
    S['ink'] = dict(kind='paint', layers=[('outline', None)], paths=trace(M['outline']), r=9, tool='marker', tip=(60, 25, 20))
    S['erase'] = dict(kind='erase', paths=serpentine(np.ones((AH, AW), bool)[:, :] & (np.arange(AW)[None, :] > 150) & (np.arange(AW)[None, :] < 820) & (np.arange(AH)[:, None] > 150) & (np.arange(AH)[:, None] < 1560), 70)[:1], r=60, tool='eraser')
    S['skin'] = dict(kind='paint', layers=[('skin', flat('skin')), ('cheeks', flat('skin'))], r=26, tool='marker')
    S['hair'] = dict(kind='paint', layers=[('hair', flat('hair', 18))], r=26, tool='marker')
    S['clothes'] = dict(kind='paint', layers=[('shirt', flat('shirt')), ('jeans', flat('jeans'))], r=24, tool='marker')
    S['shoes'] = dict(kind='paint', layers=[('shoes', None)], r=10, tool='marker')
    S['eyes'] = dict(kind='paint', layers=[('eyes', None)], r=9, tool='marker')
    S['hair_detail'] = dict(kind='paint', layers=[('hair', None)], r=20, tool='marker', strokes='long')
    S['shade'] = dict(kind='paint', layers=[('skin', None), ('shirt', None), ('jeans', None)], r=22, tool='marker')
    S['cheeks'] = dict(kind='paint', layers=[('cheeks', None)], r=9, tool='marker')
    S['done'] = dict(kind='none')
    for k, s in S.items():
        if s['kind'] == 'paint' and 'paths' not in s:
            mask = np.zeros((AH, AW), bool)
            for n, _ in s['layers']: mask |= M[n]
            if s.get('strokes') == 'long':     # hair strands: long top-to-bottom strokes
                s['paths'] = serpentine(cv2.rotate(mask.astype(np.uint8), cv2.ROTATE_90_CLOCKWISE).astype(bool), s['r'])
                s['paths'] = [np.stack([p[:, 1], AH - 1 - p[:, 0]], 1) for p in s['paths']]
            else:
                s['paths'] = serpentine(mask, s['r'])
        if s['kind'] in ('paint',):
            tipc = s.get('tip')
            if tipc is None:
                n, c = s['layers'][0]; tipc = c if c is not None else flat(n)
            s['tip'] = tuple(int(v) for v in tipc)
    return S

# ---------- timing along a path set ----------
def schedule(paths, t0, t1):
    """Returns list of (time, x, y, penDown) samples; pen moves at constant speed, jumps are quick."""
    segs = []
    for p in paths:
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        segs.append((p, d))
    jump = [0.0] + [float(np.hypot(*(segs[i][0][0] - segs[i - 1][0][-1]))) * 0.25 for i in range(1, len(segs))]
    total = sum(s[1][-1] for s in segs) + sum(jump)
    return segs, jump, max(total, 1.0), t0, t1

def pos_at(sched, t):
    """Pen position and how far along each path it has drawn, at time t."""
    segs, jump, total, t0, t1 = sched
    k = (t - t0) / (t1 - t0); dist = np.clip(k, 0, 1) * total; out = []; pen = None
    for i, (p, d) in enumerate(segs):
        dist -= jump[i]
        if dist <= 0: out.append(0.0); pen = pen if pen is not None else p[0]; continue
        L = d[-1]; got = min(dist, L); out.append(got); dist -= L
        j = np.searchsorted(d, got); j = min(max(j, 1), len(p) - 1)
        a = (got - d[j - 1]) / max(d[j] - d[j - 1], 1e-6); pen = p[j - 1] + (p[j] - p[j - 1]) * a
        if dist <= 0: out += [0.0] * (len(segs) - i - 1); break
    return out, pen

def sub_path(p, d, upto):
    if upto <= 0: return None
    j = np.searchsorted(d, upto)
    if j >= len(p): return p
    a = (upto - d[j - 1]) / max(d[j] - d[j - 1], 1e-6)
    return np.vstack([p[:j], p[j - 1] + (p[j] - p[j - 1]) * a])

# ---------- desk, paper, sprites ----------
FONT = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 38)
FONT_S = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 22)
PX0, PY0, PX1, PY1 = 62, 196, 658, 1078                 # paper on the desk
ART_H = 840; SC = ART_H / AH; ART_W = int(round(AW * SC)); AX0 = (PX0 + PX1 - ART_W) // 2; AY0 = PY0 + 22

def desk():
    d = np.full((OH, OW, 3), (146, 147, 151), np.float32)
    d += rng.normal(0, 3.2, (OH, OW, 1)).astype(np.float32)
    yy, xx = np.mgrid[0:OH, 0:OW]; v = 1 - 0.18 * (((xx - OW / 2) / OW) ** 2 + ((yy - OH / 2) / OH) ** 2) * 2
    d *= v[..., None]
    im = Image.fromarray(np.clip(d, 0, 255).astype(np.uint8)).convert('RGBA')
    sh = Image.new('RGBA', (OW, OH), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((PX0 + 6, PY0 + 12, PX1 + 6, PY1 + 14), 18, fill=(0, 0, 0, 90))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).rounded_rectangle((PX0, PY0, PX1, PY1), 16, fill=tuple(int(v) for v in PAPER) + (255,))
    # markers lying above the paper, like the reference reel
    for i, (cap, y) in enumerate([((120, 70, 45), 92), ((70, 110, 200), 140)]):
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle((40, y + 4, 520, y + 36), 15, fill=(0, 0, 0, 60))
        dr.rounded_rectangle((36, y, 516, y + 30), 15, fill=(214, 216, 222, 255))
        dr.rounded_rectangle((36, y, 190, y + 30), 15, fill=cap + (255,))
        dr.rectangle((200, y + 11, 330, y + 19), fill=(60, 60, 66, 255))
        dr.rounded_rectangle((500, y + 3, 540, y + 27), 10, fill=cap + (255,))
    # the goal, as a little card in the corner
    ref = Image.open(HERE + '/target.png').convert('RGB'); ref.thumbnail((96, 166))
    cx, cy = OW - ref.width - 34, 40
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((cx - 8, cy - 8, cx + ref.width + 8, cy + ref.height + 30), 10, fill=(255, 255, 255, 255))
    im.paste(ref, (cx, cy)); dr.text((cx + ref.width / 2, cy + ref.height + 12), 'GOAL', font=FONT_S, fill=(90, 80, 100), anchor='mm')
    return np.asarray(im.convert('RGB')).astype(np.float32)

def sprite(tool, tipc):
    """Tool drawn pointing left-down at its tip; returns RGBA image and tip offset."""
    Lb, Wd = 380, 40
    im = Image.new('RGBA', (Lb + 80, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 45
    if tool == 'marker':
        d.polygon([(4, y), (30, y - 9), (30, y + 9)], fill=tipc + (255,))
        d.rectangle((30, y - 12, 52, y + 12), fill=(70, 70, 76, 255))
        d.rounded_rectangle((50, y - Wd / 2, 50 + Lb, y + Wd / 2), 18, fill=(205, 208, 214, 255))
        d.rounded_rectangle((50, y - Wd / 2, 50 + Lb, y - 6), 14, fill=(232, 234, 238, 255))
        d.rounded_rectangle((50 + Lb - 70, y - Wd / 2, 50 + Lb, y + Wd / 2), 18, fill=tipc + (255,))
        d.text((140, y), 'acrylic', font=FONT_S, fill=(60, 60, 70, 255), anchor='lm')
    elif tool == 'pencil':
        d.polygon([(4, y), (40, y - 13), (40, y + 13)], fill=(232, 196, 150, 255)); d.polygon([(4, y), (14, y - 4), (14, y + 4)], fill=(60, 60, 60, 255))
        d.rectangle((40, y - 15, 40 + Lb - 40, y + 15), fill=(246, 196, 60, 255)); d.rectangle((40, y - 15, 40 + Lb - 40, y - 6), fill=(252, 214, 100, 255))
        d.rectangle((Lb, y - 15, Lb + 22, y + 15), fill=(190, 190, 196, 255)); d.rounded_rectangle((Lb + 20, y - 15, Lb + 46, y + 15), 8, fill=(240, 150, 160, 255))
    else:  # eraser block
        im = Image.new('RGBA', (170, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((4, 20, 160, 80), 12, fill=(246, 166, 176, 255)); d.rounded_rectangle((60, 20, 160, 80), 12, fill=(80, 120, 200, 255))
        d.text((110, 50), 'ERASE', font=FONT_S, fill=(255, 255, 255, 255), anchor='mm')
        return im, (34, 50)
    return im, (4, y)

_spr = {}
def tool_layer(tool, tipc, pos, ang):
    key = (tool, tipc, round(ang))
    if key not in _spr:
        im, (tx, ty) = sprite(tool, tipc)
        big = Image.new('RGBA', (im.width * 2, im.width * 2), (0, 0, 0, 0)); c = im.width
        big.paste(im, (c - tx, c - ty), im); rot = big.rotate(ang, resample=Image.BICUBIC)
        sh = Image.new('RGBA', rot.size, (0, 0, 0, 0)); sh.putalpha(rot.split()[3].point(lambda a: a * 0.35)); sh = sh.filter(ImageFilter.GaussianBlur(6))
        _spr[key] = (rot, sh, c)
    rot, sh, c = _spr[key]
    return rot, sh, (int(pos[0] - c), int(pos[1] - c))

# ---------- caption ----------
def caption(img, text, a, idx, n):
    if a <= 0: return img
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=FONT) > OW - 80 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    y0 = 1150 - (len(lines) - 1) * 24
    for i, ln in enumerate(lines):
        d.text((OW / 2, y0 + i * 48), ln, font=FONT, fill=(255, 255, 255, int(255 * a)), anchor='mm', stroke_width=5, stroke_fill=(30, 22, 36, int(255 * a)))
    if idx:
        d.rounded_rectangle((24, 1218, 118, 1256), 19, fill=(255, 255, 255, int(220 * a)))
        d.text((71, 1237), f'{idx}/{n}', font=FONT_S, fill=(60, 50, 70, int(255 * a)), anchor='mm')
    return Image.alpha_composite(img, lay)

# ---------- the film ----------
def build():
    TL = json.load(open(HERE + '/work/timeline.json'))
    S = mk_steps()
    for st in TL['steps']:
        s = S[st['id']]; t0 = st['start'] + 0.35; t1 = st['start'] + st['dur'] - 0.4
        if s['kind'] != 'none': s['sched'] = schedule(s['paths'], t0, t1)
        s.update(start=st['start'], dur=st['dur'], text=st['text'], t0=t0, t1=t1)
    order = [st['id'] for st in TL['steps']]
    return TL, S, order

def make_renderer():
    TL, S, order = build()
    base = desk()
    work_steps = [k for k in order if S[k]['kind'] != 'none']
    n_teach = len([k for k in order if k not in ('title', 'done')])

    def frame(t):
        # canvas state, rebuilt from scratch for time t (pure in t)
        paint = np.tile(PAPER, (AH, AW, 1)); painted = np.zeros((AH, AW), bool)
        sketch = np.zeros((AH, AW), np.float32)
        erase_mask = None; tool = None
        for k in order:
            s = S[k]
            if s['kind'] == 'none' or t < s['t0'] - 0.01: continue
            segs = s['sched'][0]; got, pen = pos_at(s['sched'], t)
            done = t >= s['t1']
            if s['kind'] == 'sketch':
                for (p, d), g in zip(segs, got):
                    q = p if done else sub_path(p, d, g)
                    if q is not None and len(q) > 1: cv2.polylines(sketch, [np.round(q * 4).astype(np.int32)], False, 0.55, 7, cv2.LINE_AA, shift=2)
            else:
                m = np.zeros((AH, AW), np.uint8)
                for (p, d), g in zip(segs, got):
                    q = p if done else sub_path(p, d, g)
                    if q is not None and len(q) > 0: cv2.polylines(m, [np.round(q).astype(np.int32)], False, 1, int(s['r'] * 2), cv2.LINE_8)
                m = m.astype(bool)
                if s['kind'] == 'erase':
                    sketch[m] = 0; erase_mask = m
                else:
                    for n, col in s['layers']:
                        sel = m & M[n]
                        paint[sel] = TGT[sel] if col is None else col; painted |= sel
            if not done and t >= s['t0']:
                tool = (s['tool'], s.get('tip', (0, 0, 0)), pen)
        # erased sketch stays erased; sketch drawn after erase step is none (order)
        art = paint * (1 - sketch[..., None] * (~painted)[..., None]) + np.array([95, 95, 105], np.float32) * (sketch[..., None] * (~painted)[..., None])
        art_small = cv2.resize(art, (ART_W, ART_H), interpolation=cv2.INTER_AREA)
        img = base.copy()
        img[AY0:AY0 + ART_H, AX0:AX0 + ART_W] = art_small
        out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
        # tool: comes in from the lower right at the start of a step and leaves at the end
        cur = None
        for k in order:
            s = S[k]
            if s['kind'] == 'none': continue
            if s['t0'] - 0.3 <= t <= s['t1'] + 0.3: cur = s
        if cur is not None:
            got, pen = pos_at(cur['sched'], t)
            if pen is None: pen = cur['paths'][0][0]
            p = np.array([AX0 + pen[0] * SC, AY0 + pen[1] * SC])
            off = np.array([OW + 160, OH + 120], np.float32)
            if t < cur['t0']: p = off + (p - off) * (1 - (cur['t0'] - t) / 0.3) ** 0.5
            if t > cur['t1']: p = p + (off - p) * ((t - cur['t1']) / 0.3) ** 2
            wob = math.sin(t * 9) * 1.5
            ang = {'marker': 38, 'pencil': 42, 'eraser': 20}[cur['tool']] + wob
            rot, sh, xy = tool_layer(cur['tool'], cur.get('tip', (0, 0, 0)), p, -ang - 180 + 180)
            lay = Image.new('RGBA', out.size, (0, 0, 0, 0)); lay.paste(sh, (xy[0] + 16, xy[1] + 22), sh); lay.paste(rot, xy, rot)
            out = Image.alpha_composite(out, lay)
        # caption for the current step
        for i, k in enumerate(order):
            s = S[k]
            if s['start'] <= t < s['start'] + s['dur'] or (k == order[-1] and t >= s['start']):
                a = min(1, (t - s['start']) / 0.2); idx = order.index(k) if k not in ('title', 'done') else 0
                out = caption(out, s['text'], a, idx, n_teach)
        # finale: gentle push in and sparkles
        fin = S[order[-1]]
        if t > fin['start']:
            k = min(1, (t - fin['start']) / 2.5); z = 1 + 0.06 * (k * k * (3 - 2 * k))
            arr = np.asarray(out.convert('RGB'))
            M2 = cv2.getRotationMatrix2D((OW / 2, 640), 0, z); arr = cv2.warpAffine(arr, M2, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            out = Image.fromarray(arr).convert('RGBA'); d = ImageDraw.Draw(out)
            for j in range(7):
                ph = t * 3 + j * 1.7; s = 10 + 8 * abs(math.sin(ph)); x = 150 + (j * 97) % 430; y = 260 + (j * 173) % 640
                d.polygon([(x, y - s), (x + s / 4, y - s / 4), (x + s, y), (x + s / 4, y + s / 4), (x, y + s), (x - s / 4, y + s / 4), (x - s, y), (x - s / 4, y - s / 4)], fill=(255, 236, 120, 230))
        if t > TL['total'] - 0.4: out = Image.blend(out.convert('RGB'), Image.new('RGB', out.size, (255, 255, 255)), (t - TL['total'] + 0.4) / 0.4).convert('RGBA')
        return np.asarray(out.convert('RGB'))
    return TL, frame

if __name__ == '__main__':
    TL, frame = make_renderer()
    if '--times' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--times') + 1].split(',')]
        ims = [Image.fromarray(frame(t)).resize((OW // 2, OH // 2)) for t in ts]
        sheet = Image.new('RGB', (OW // 2 * min(6, len(ims)), OH // 2 * ((len(ims) + 5) // 6)))
        for i, im in enumerate(ims): sheet.paste(im, ((i % 6) * OW // 2, (i // 6) * OH // 2))
        sheet.save(sys.argv[sys.argv.index('--sheet') + 1]); sys.exit()
    out = sys.argv[1] if len(sys.argv) > 1 else HERE + '/chibi_tutorial.mp4'
    nf = int(TL['total'] * FPS)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
                           '-i', HERE + '/work/voice.wav', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(nf):
        ff.stdin.write(frame(i / FPS).tobytes())
        if i % 120 == 0: print('frame', i, '/', nf, flush=True)
    ff.stdin.close(); ff.wait(); print('wrote', out)
