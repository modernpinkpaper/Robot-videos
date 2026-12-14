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


def all_lines():
    """Only the lines this week uses."""
    out = dict(GENERIC)
    def take(d):
        for k in ('intro', 'demo'):
            for key, txt in d.get(k, []): out[key] = txt
        for key, txt in d.get('cues', {}).values(): out[key] = txt
        for k in ('dir2', 'balance', 'side2', 'dir2b', 'outro'):
            if k in d: out[d[k][0]] = d[k][1]
    for d in WARMUP: take(d)
    for _, exs in DAYS:
        for e in exs: take(EX[e])
    return out

if __name__ == '__main__':
    L = all_lines(); print(len(L), 'lines,', sum(len(v.split()) for v in L.values()), 'words')
