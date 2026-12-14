# Week 2 of the Hip Flexibility program (Movement by David PDF). Script approved by Dalia (hips_notes/WEEK2_SCRIPT.md).
# Reuses the Week 1 warm-up and Week 1 Day 2 exercises (Week 2 Day 1 = Week 1 Day 2).
# Every spoken line is the coach's own words from his video (shortened), or counting / motivation.
# kind 'reps': go -> pause -> back.  kind 'hold': into -> hold -> out.
# alt=True: each rep is one switch from side to side (90/90 switch, Cossack switch).
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'hips_week1'))
import importlib.util
_spec = importlib.util.spec_from_file_location('plan_w1', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'hips_week1', 'plan.py'))
w1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(w1)

WEEK = 2
GENERIC = dict(w1.GENERIC)
GENERIC.update({'day1': 'Week two. Day one.', 'day2': 'Week two. Day two.', 'day3': 'Week two. Day three.'})
WARMUP = w1.WARMUP
REST = w1.REST

EX = dict(w1.EX)
EX.update({
 'ham_kick': dict(id='ham_kick', name='HAMSTRING KICK', sub='10 each side  ·  2 sets', kind='reps', reps=10, sets=2, sides=2, base='stand',
    pace=dict(go=0.75, pause=0.0, back=0.75),
    intro=[('hk_t', 'Hamstring kick. Ten each side, two sets.'),
           ('hk_s1b', 'Start standing, and hold something to help you balance.')],
    demo=[('hk_d1', 'Kick one leg forward, as high as you can.'),
          ('hk_d3', "At first it'll be lower. As you keep going, it gets higher and higher.")],
    cues={}),
 'split_squat': dict(id='split_squat', name='DEEP SPLIT SQUAT', sub='10 each side  ·  2 sets', kind='reps', reps=10, sets=2, sides=2, base='stand',
    pace=dict(go=1.5, pause=0.0, back=1.5),
    intro=[('ss_t', 'Deep split squat. Ten each side, two sets.'),
           ('ss_s1', 'From standing, anchor one leg, and step the other leg pretty far forward.'),
           ('ss_s2', 'Drive your front knee past your toe, without your front heel lifting off the ground.')],
    demo=[('ss_d1', 'Sink down. Keep the back knee off the ground, if you can.'),
          ('ss_d3', 'If you need to, hold something for balance.')],
    cues={3: ('c_frontheel', 'Front heel down.'), 7: ('c_sinkdown', 'Sink down.')}),
 'pigeon_gm': dict(id='pigeon_gm', name='PIGEON GOOD MORNING', sub='10 each side  ·  2 sets', kind='reps', reps=10, sets=2, sides=2, base='sit',
    pace=dict(go=2.0, pause=0.0, back=2.0),
    intro=[('pgm_t', 'Pigeon good morning. Ten each side, two sets.'),
           ('pgm_s1', 'Go to your normal pigeon stretch. Too difficult? Bend the back leg.')],
    demo=[('pgm_d1', 'Lower your chest as close to your leg as you can.'), ('pgm_d2', 'Lift yourself back up.')],
    cues={3: ('c_chestleg', 'Chest to your leg.'), 7: ('c_liftup', 'Lift back up.')}),
 'pancake_sit': dict(id='pancake_sit', name='PANCAKE STRETCH', sub='30 seconds  ·  2 sets', kind='hold', secs=30, sets=2, sides=1, base='sit',
    pace=dict(into=2.5, out=1.5),
    intro=[('pc_t', 'Pancake stretch. Thirty seconds, two sets.'),
           ('pc_s1', 'Sit on the ground, and open your legs.')],
    demo=[('pc_s2', 'Fall forward as far as you can, till you feel that stretch.'),
          ('pc_s3', 'Easier: sit on something to raise your hips. Harder: spread your legs wider, and sink closer to the ground.')],
    cues={4: ('c_pc_fall', 'Fall forward, till you feel that stretch.'), 15: ('c_pc_hold', 'Hold it.')}),
 'switch90': dict(id='switch90', name='90/90 SWITCH', sub='10 reps  ·  2 sets', kind='reps', alt=True, reps=10, sets=2, sides=1, base='sit',
    pace=dict(go=2.5, pause=0.0, back=0.0),
    intro=[('sw_t', 'Ninety ninety switch. Ten reps, two sets.'),
           ('sw_s1', 'Go down to a ninety ninety position.')],
    demo=[('sw_d1', 'Lift your knees up, and switch over to the other side.'),
          ('sw_d3', 'Too difficult? Lean back on your hands, and switch side to side.'),
          ('sw_d4', 'If you feel it in your knees, lean further back.')],
    cues={}),
 'cossack': dict(id='cossack', name='COSSACK SWITCH', sub='10 reps  ·  2 sets', kind='reps', alt=True, reps=10, sets=2, sides=1, base='stand',
    pace=dict(go=3.0, pause=0.0, back=0.0),
    intro=[('cs_t', 'Cossack switch. Ten reps, two sets.'),
           ('cs_s1', 'From standing, get a nice wide stance, like a standing pancake.')],
    demo=[('cs_d1', 'Bend down toward one side.'), ('cs_d2', 'Instead of coming back up, switch across to the other side.'),
          ('cs_d3', 'Shift back and forth.')],
    cues={}),
 'quad_lunge': dict(id='quad_lunge', name='LUNGE QUAD STRETCH', sub='30 seconds each side  ·  2 sets', kind='hold', secs=30, sets=2, sides=2, base='kneel',
    pace=dict(into=3.0, out=1.5),
    intro=[('ql_t', 'Lunge quad stretch. Thirty seconds each side, two sets.'),
           ('ql_s1', 'Go down to a lunging position, and sink your hips toward the ground.')],
    demo=[('ql_s2', 'Now grab that back leg.'),
          ('ql_s3', "If that's hard, sink back, grab the leg, then sink toward the ground.")],
    cues={4: ('c_ql_sink', 'Sink your hips toward the ground.'), 14: ('c_ql_grab', 'Grab that back leg.')}),
 'flatback': dict(id='flatback', name='FLAT BACK HAMSTRING STRETCH', sub='30 seconds  ·  2 sets', kind='hold', secs=30, sets=2, sides=1, base='stand',
    pace=dict(into=2.5, out=1.5),
    intro=[('fb_t', 'Flat back hamstring stretch. Thirty seconds, two sets.'),
           ('fb_s1', "From standing, don't just reach down to your feet.")],
    demo=[('fb_s2', 'Keep your back perfectly flat, and hinge from your hips.'),
          ('fb_s3', 'Stop wherever you feel that stretch, and hold.')],
    cues={4: ('c_fb_flat', 'Back flat.'), 14: ('c_fb_hinge', 'Hinge from your hips.')}),
})

DAYS = [('day1', ['hip_flexor', 'pancake', 'ninety', 'ham_lunge']),
        ('day2', ['ham_kick', 'split_squat', 'pigeon_gm', 'pancake_sit']),
        ('day3', ['switch90', 'cossack', 'quad_lunge', 'flatback'])]

# ---------------- Week 3 Day 3 (= Week 4 Day 2) and Week 4 Day 1 (= Day 3). Script approved 14 Dec 2026 ----------------
EX.update({
 'legswing': dict(id='legswing', name='CROSSBODY LEG SWINGS', sub='10 each side  ·  2 sets', kind='reps', reps=10, sets=2, sides=2, base='stand',
    pace=dict(go=1.1, pause=0.0, back=1.15),
    intro=[('ls_t', 'Crossbody leg swings. Ten each side, two sets.'), ('ls_s1', "You'll need something to balance.")],
    demo=[('ls_d1', 'Pick one leg. Bring it across your body, and then out.'), ('ls_d3', 'Swing back and forth.')],
    cues={}),
 'donkey': dict(id='donkey', name='DONKEY KICKS', sub='10 each side  ·  2 sets', kind='reps', reps=10, sets=2, sides=2, base='stand',
    pace=dict(go=0.75, pause=0.0, back=0.75),
    intro=[('dk_t', 'Donkey kicks. Ten each side, two sets.'), ('dk_s1', "You'll need something to balance.")],
    demo=[('dk_d1', 'Pick one leg, and kick it out behind you. Keep a slight bend in the knee.')],
    cues={}),
 'figure4': dict(id='figure4', name='FIGURE FOUR STRETCH', sub='30 seconds each side  ·  2 sets', kind='hold', secs=30, sets=2, sides=2, base='lie',
    pace=dict(into=3.0, out=1.5),
    intro=[('f4_t', 'Figure four stretch. Thirty seconds each side, two sets.'),
           ('f4_s1', 'Lie down on your back. Put one ankle on top of the opposite knee.'),
           ('f4_s2', 'Already feel a stretch? Just hold here.')],
    demo=[('f4_s3', 'For a deeper stretch, bring one hand through the middle. Your outside hand grabs the other leg. Pull it closer to your body.')],
    cues={8: ('c_f4_pelvis', 'If the stretch weakens, pull your pelvis down to the ground, then pull in.')}),
 'choke': dict(id='choke', name='HAMSTRING CHOKE', sub='15 each side  ·  2 sets', kind='reps', reps=15, sets=2, sides=2, base='sit',
    pace=dict(go=2.0, pause=0.0, back=2.0),
    intro=[('hc2_t', 'Hamstring choke. Fifteen each side, two sets.'),
           ('hc2_s1', 'Sit on the ground. Grab one leg, and bring it as close to your body as you can.')],
    demo=[('hc2_d1', 'Extend the knee all the way, till you feel a stretch in your hamstring.'),
          ('hc2_d3', 'Easier: hold the leg further out, and straighten it.')],
    cues={}),
 'wall_squat': dict(id='wall_squat', name='WALL DEEP SQUAT', sub='60 seconds  ·  2 sets', kind='hold', secs=60, sets=2, sides=1, base='stand',
    pace=dict(into=3.0, out=2.0),
    intro=[('ws_t', 'Wall deep squat. Sixty seconds, two sets.'),
           ('ws_s1', 'Deep squat normally, if you can. If not, use a wall, so you can squat all the way down.')],
    demo=[('ws_s2', 'Get your feet as close under you as possible.'), ('ws_s3', 'Use the wall to push your knees forward, just a little.')],
    cues={}),
 'iso90': dict(id='iso90', name='90/90 ISO', sub='30 seconds each side  ·  2 sets', kind='hold', secs=30, sets=2, sides=2, base='sit',
    pace=dict(into=2.5, out=1.5),
    intro=[('iso_t', 'Ninety ninety iso. Thirty seconds each side, two sets.'), ('iso_s1', 'Go down to your ninety ninety position.')],
    demo=[('iso_s2', 'Lift your back leg off the ground, as high as you can, and hold it.'), ('iso_s3', "You'll feel it right here.")],
    cues={}),
 'stand_pancake': dict(id='stand_pancake', name='STANDING PANCAKE', sub='30 seconds  ·  2 sets', kind='hold', secs=30, sets=2, sides=1, base='stand',
    pace=dict(into=3.0, out=2.0),
    intro=[('sp_t', 'Standing pancake. Thirty seconds, two sets.'),
           ('sp_s1', 'From standing, spread your legs out, and stick your butt out behind you.')],
    demo=[('sp_s2', 'Only if your back is healthy, you can round it, and reach down toward the ground.'),
          ('sp_s3', 'Easier with your legs closer together. Harder the wider they get. Stay off the ground.')],
    cues={}),
 'couch': dict(id='couch', name='COUCH STRETCH', sub='30 seconds each side  ·  2 sets', kind='hold', secs=30, sets=2, sides=2, base='kneel',
    pace=dict(into=3.0, out=2.0),
    intro=[('co_t', 'Couch stretch. Thirty seconds each side, two sets.'), ('co_s1', 'Go down to a lunging position, with a wall behind you.')],
    demo=[('co_s2', 'Easier: only a little of your foot up the wall. Harder: get your knee closer to the wall.'),
          ('co_s3', 'Next level: push your shoulders all the way back, toward the wall.')],
    cues={}),
})
GENERIC['opposite'] = 'Opposite side.'

W1D1 = ['rdl', 'lunge_pulse', 'pigeon', 'butterfly']; W1D2 = ['hip_flexor', 'pancake', 'ninety', 'ham_lunge']
W2D2 = ['ham_kick', 'split_squat', 'pigeon_gm', 'pancake_sit']; W2D3 = ['switch90', 'cossack', 'quad_lunge', 'flatback']
W3D3 = ['legswing', 'donkey', 'figure4', 'choke']; W4D1 = ['wall_squat', 'iso90', 'stand_pancake', 'couch']
WEEKS = {1: [W1D1, W1D2, W1D1], 2: [W1D2, W2D2, W2D3], 3: [W2D2, W2D3, W3D3], 4: [W4D1, W3D3, W4D1]}
WORD = ['', 'one', 'two', 'three', 'four']
for w in WEEKS:
    for d in (1, 2, 3): GENERIC[f'w{w}d{d}'] = f'Week {WORD[w]}. Day {WORD[d]}.'
def days_of(week): return [(f'w{week}d{d + 1}', exs) for d, exs in enumerate(WEEKS[week])]


def all_lines(weeks=(2,)):
    """Only the lines this week uses."""
    out = dict(GENERIC)
    def take(d):
        for k in ('intro', 'demo'):
            for key, txt in d.get(k, []): out[key] = txt
        for key, txt in d.get('cues', {}).values(): out[key] = txt
        for k in ('dir2', 'balance', 'side2', 'dir2b', 'outro'):
            if k in d: out[d[k][0]] = d[k][1]
    for d in WARMUP: take(d)
    for w in weeks:
        for dkey, exs in days_of(w):
            out[dkey] = GENERIC[dkey]
            for e in exs: take(EX[e])
    for k in ('day1', 'day2', 'day3'): out.pop(k, None)
    return out

if __name__ == '__main__':
    L = all_lines((1, 2, 3, 4)); print(len(L), 'lines,', sum(len(v.split()) for v in L.values()), 'words')
