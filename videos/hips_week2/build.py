# Builds work/timeline.js (what happens when) and work/voice.wav (all voice clips placed on the timeline).
#   python build.py            -> uses real clip lengths (work/voice/*.wav); missing clips are estimated
#   python build.py --estimate -> print the length only
import os, sys, json, wave
import numpy as np
import plan

HERE = os.path.dirname(os.path.abspath(__file__)); VD = HERE + '/work/voice'
SR = 44100
LINES = plan.all_lines((1, 2, 3, 4))

def dur(key):
    p = f'{VD}/{key}.wav'
    if os.path.exists(p):
        with wave.open(p) as w: return w.getnframes() / w.getframerate()
    return 0.3 + 0.36 * len(LINES[key].split())

BASE = dict(squat='stand', elephant='stand', circles='stand', rdl='stand', lunge_pulse='kneel', pigeon='sit',
            butterfly='sit', hip_flexor='kneel', pancake='stand', ninety='sit', ham_lunge='kneel')
BASE.update({k: e['base'] for k, e in plan.EX.items() if 'base' in e})

class TL:
    def __init__(s): s.t = 0.0; s.segs = []; s.lines = []; s.chapters = []
    def seg(s, d, **kw):
        if d <= 0: return None
        g = dict(t0=round(s.t, 3), t1=round(s.t + d, 3), **kw); s.segs.append(g); s.t += d; return g
    def say(s, key, at=None):
        t = s.t if at is None else at; d = dur(key)
        s.lines.append(dict(t=round(t, 3), d=round(d, 3), key=key, text=LINES[key])); s.busy = max(getattr(s, 'busy', 0), t + d); return d
    def count(s, key):          # a count is skipped while another line is still being spoken (the number still shows)
        if s.t < getattr(s, 'busy', 0) - 0.05: return 0
        return s.say(key)

def build(days=plan.DAYS, first=1):
    T = TL(); prev = 'stand'
    for di, (dkey, exs) in enumerate(days):
        dn = di + first
        T.chapters.append(dict(t=T.t, name=f'Day {dn}'))
        names = ['Warm-up'] + [plan.EX[e]['name'].title() for e in exs]
        d = T.say(dkey, T.t + 0.4); T.seg(max(4.5, d + 1.6), phase='title', day=dn, ex='title', names=names, base=prev)
        # ---------------- warm-up ----------------
        for w in plan.WARMUP:
            ctx = dict(day=dn, ex=w['id'], name=w['name'], sub=w['sub'], kind=w['kind'], sets=1, set=1, base=BASE[w['id']], exi=0, exn=len(exs) + 1)
            # intro lines while moving into the start position
            t = T.t + 0.2
            for key, _ in w['intro']: t += T.say(key, t) + 0.35
            T.seg(max(2.5, t - T.t), phase='setup', frm=prev, **ctx); prev = BASE[w['id']]
            if w['kind'] in ('reps', 'alt'):
                T.say('go'); T.seg(dur('go') + 0.3, phase='ready', side=1, **ctx)
                p = w['pace']; per = p['go'] + p.get('pause', 0) + p['back']
                end = T.t + per * w['reps'] if w['kind'] == 'reps' else T.t + (p['go'] + p['back']) * w['reps']
                for r in range(1, w['reps'] + 1):
                    T.count('last' if r == w['reps'] else f'n{r}')
                    if r in w['cues']: T.say(w['cues'][r][0], T.t + 0.75)
                    if w['kind'] == 'reps':
                        T.seg(p['go'], phase='go', rep=r, reps=w['reps'], side=1, sideEnd=end, **ctx)
                        if p.get('pause'): T.seg(p['pause'], phase='pause', rep=r, reps=w['reps'], side=1, sideEnd=end, **ctx)
                        T.seg(p['back'], phase='back', rep=r, reps=w['reps'], side=1, sideEnd=end, **ctx)
                    else:
                        T.seg(p['go'], phase='alt', rep=r, reps=w['reps'], side=1, sideEnd=end, **ctx)
                        T.seg(p['back'], phase='alt_hold', rep=r, reps=w['reps'], side=1, sideEnd=end, **ctx)
                T.seg(1.0, phase='settle', **ctx)
            else:  # hip circles: side 1 out, side 1 in, side 2 out, side 2 in
                per = w['pace']['go']
                for side, (lk1, lk2) in ((1, (None, w['dir2'][0])), (2, (w['side2'][0], w['dir2b'][0]))):
                    if lk1:
                        d = T.say(lk1, T.t + 0.2); T.seg(max(2.4, d + 0.6), phase='switch', side=side, **ctx)
                    for di2, lk in ((1, None), (2, lk2)):
                        if lk:
                            d = T.say(lk, T.t + 0.1); T.seg(d + 0.4, phase='circle_pause', side=side, dir=di2, **ctx)
                        end = T.t + per * 5
                        for r in range(1, 6):
                            T.count('last' if r == 5 else f'n{r}')
                            if side == 1 and di2 == 2 and r == 3: T.say(w['balance'][0], T.t + 0.8)
                            T.seg(per, phase='circle', rep=r, reps=5, side=side, dir=di2, sideEnd=end, **ctx)
                d = T.say(w['outro'][0], T.t + 0.3); T.seg(d + 0.8, phase='settle', side=2, **ctx)
        rest(T, prev, nxt=plan.EX[exs[0]]['name'], day=dn)
        # ---------------- exercises ----------------
        for ei, ek in enumerate(exs):
            e = plan.EX[ek]
            for st in range(1, e['sets'] + 1):
                ctx = dict(day=dn, ex=e['id'], name=e['name'], sub=e['sub'], kind=e['kind'], sets=e['sets'], set=st,
                           sides=e['sides'], base=BASE[ek], exi=ei + 1, exn=len(exs) + 1, alt=bool(e.get('alt')))
                t = T.t + 0.2
                if st == 1:
                    for key, _ in e['intro']: t += T.say(key, t) + 0.35
                else:
                    t += T.say('set2', t) + 0.3
                T.seg(max(2.8, t - T.t), phase='setup', frm=prev, **ctx); prev = BASE[ek]
                for side in range(1, e['sides'] + 1):
                    if side == 2:
                        d = T.say('other_leg' if ek in ('hip_flexor', 'rdl') else 'opposite' if ek == 'iso90' else 'other', T.t + 0.2)
                        T.seg(max(3.0, d + 1.2), phase='switch', side=2, **ctx)
                    demo = (st == 1 and side == 1)
                    if e['kind'] == 'reps': reps_block(T, e, ctx, side, demo)
                    else: hold_block(T, e, ctx, side, demo)
                last = (ei == len(exs) - 1 and st == e['sets'])
                if last:
                    d = T.say('day_done', T.t + 0.3); T.seg(max(5, d + 2.0), phase='done', **ctx)
                else:
                    rest(T, prev, nxt=(f"{e['name']}  ·  set 2" if st < e['sets'] else plan.EX[exs[ei + 1]]['name']), day=dn,
                         ex=e['id'], kind=e['kind'], name=e['name'], sub=e['sub'])
    T.total = round(T.t, 3)
    return T

def rest(T, base, nxt, day, **kw):
    T.say('rest', T.t + 0.3); T.say('ready', T.t + plan.REST - 4.2)
    T.seg(plan.REST, phase='rest', base=base, next=nxt, day=day, **{**dict(ex='rest', kind='rest', name='REST', sub='', alt=False), **kw})

def reps_block(T, e, ctx, side, demo):
    p = e['pace']; R = e['reps']
    if demo:
        d = T.say('watch', T.t + 0.1); T.seg(d + 0.3, phase='ready', side=side, demo=True, **ctx)
        dl = e['demo']
        d1 = T.say(dl[0][0], T.t + 0.1); g = max(p['go'], d1 * 0.6); T.seg(g, phase='go', rep=0, reps=R, side=side, demo=True, **ctx)
        T.seg(max(p['pause'], d1 + 0.4 - g, 0.4), phase='pause', rep=0, reps=R, side=side, demo=True, **ctx)
        if len(dl) > 1:
            d2 = T.say(dl[1][0], T.t + 0.1); T.seg(max(p['back'], d2 + 0.3), phase='back', rep=0, reps=R, side=side, demo=True, **ctx)
        else: T.seg(p['back'], phase='back', rep=0, reps=R, side=side, demo=True, **ctx)
        t = T.t + 0.2
        for key, _ in dl[2:]: t += T.say(key, t) + 0.3
        if t > T.t + 0.3: T.seg(t - T.t, phase='settle', side=side, demo=True, **ctx)
    T.say('go', T.t + 0.1); T.seg(dur('go') + 0.4, phase='ready', side=side, **ctx)
    per = p['go'] + p['pause'] + p['back']; end = T.t + per * R
    for r in range(1, R + 1):
        T.count('last' if r == R else f'n{r}')
        after = T.t + dur(f'n{r}') + 0.1
        if per >= 3.0 and r == R // 2 + 1 - 1 and R >= 8: T.say('halfway', after); after += dur('halfway') + 0.1
        if r in e['cues'] and per >= 3.0 and after + dur(e['cues'][r][0]) < T.t + per: T.say(e['cues'][r][0], after)
        T.seg(p['go'], phase='go', rep=r, reps=R, side=side, sideEnd=end, **ctx)
        if p['pause']: T.seg(p['pause'], phase='pause', rep=r, reps=R, side=side, sideEnd=end, **ctx)
        T.seg(p['back'], phase='back', rep=r, reps=R, side=side, sideEnd=end, **ctx)
    T.seg(0.8, phase='settle', side=side, **ctx)

def hold_block(T, e, ctx, side, demo):
    p = e['pace']; S = e['secs']
    t = T.t + 0.1
    if demo:
        for key, _ in e['demo']: t += T.say(key, t) + 0.3
    T.seg(max(p['into'], t - T.t), phase='into', side=side, demo=demo, **ctx)
    h0 = T.t; T.say('hold', h0 + 0.1)
    for sec, (key, _) in e['cues'].items(): T.say(key, h0 + sec)
    if S >= 60: T.say('halfway', h0 + S / 2)
    T.say('ten_sec', h0 + S - 10); T.say('n3', h0 + S - 3); T.say('n2', h0 + S - 2); T.say('n1', h0 + S - 1)
    T.seg(S, phase='hold', side=side, secs=S, **ctx)
    T.seg(p['out'], phase='out', side=side, **ctx)

def mix(T):
    n = int((T.total + 1) * SR); buf = np.zeros(n, np.float32); missing = set()
    for l in T.lines:
        p = f"{VD}/{l['key']}.wav"
        if not os.path.exists(p): missing.add(l['key']); continue
        with wave.open(p) as w:
            assert w.getframerate() == SR and w.getsampwidth() == 2, p
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
        i = int(l['t'] * SR); buf[i:i + len(a)] += a[:max(0, n - i)]
    peak = np.abs(buf).max() or 1
    if peak > 0.98: buf *= 0.98 / peak
    with wave.open(HERE + '/work/voice.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype(np.int16).tobytes())
    return missing

def overlaps(T):
    L = sorted(T.lines, key=lambda l: l['t']); bad = []
    for a, b in zip(L, L[1:]):
        if a['t'] + a['d'] > b['t'] + 0.02: bad.append((round(a['t'], 1), a['key'], b['key'], round(a['t'] + a['d'] - b['t'], 2)))
    return bad

if __name__ == '__main__':
    # one video per day:  python build.py --day 2
    D = int(sys.argv[sys.argv.index('--day') + 1]) if '--day' in sys.argv else 1
    WK = int(sys.argv[sys.argv.index('--week') + 1]) if '--week' in sys.argv else 2
    T = build([plan.days_of(WK)[D - 1]], D); T.week = WK
    fm = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
    print('total', fm(T.total), ' chapters:', ', '.join(f"{c['name']} {fm(c['t'])}" for c in T.chapters))
    ov = overlaps(T); print(len(ov), 'overlapping voice lines'); [print('  ', o) for o in ov[:40]]
    if '--estimate' in sys.argv: sys.exit()
    os.makedirs(HERE + '/work', exist_ok=True)
    open(HERE + '/work/timeline.js', 'w').write('window.TL = ' + json.dumps(dict(segs=T.segs, lines=T.lines, total=T.total, chapters=T.chapters, week=T.week)) + ';\n')
    miss = mix(T); print('voice.wav written;', len(miss), 'clips missing', sorted(miss)[:10])
