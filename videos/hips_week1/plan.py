# Week 1 of the Hip Flexibility program (Movement by David PDF).
# Every spoken line is the coach's own words from his video (shortened), or counting / motivation.
# Source notes: week_notes/*.md. Pace = measured from his videos.
#
# kind 'reps': phases go -> pause -> back (seconds per phase = pace)
# kind 'hold': into -> hold (secs) -> out
# kind 'alt' : alternating reps (elephant walks), kind 'circle': hip circles

NUM = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve',
       'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty',
       'Twenty one', 'Twenty two', 'Twenty three', 'Twenty four', 'Twenty five', 'Twenty six',
       'Twenty seven', 'Twenty eight', 'Twenty nine', 'Thirty']

GENERIC = {
    'set2': 'Set two.', 'go': 'Ready... go!', 'watch': 'Watch one first.', 'other': 'Other side.',
    'other_leg': 'Other leg.', 'rest': 'Rest. Thirty seconds.', 'ready': 'Get ready.',
    'halfway': 'Halfway.', 'two_more': 'Two more.', 'last': 'Last one!', 'ten_sec': 'Ten seconds.',
    'hold': 'Hold.', 'nice': 'Nice work.', 'next': 'Next one.',
    'day1': 'Week one. Day one.', 'day2': 'Week one. Day two.', 'day3': 'Week one. Day three.',
    'day_done': 'That\'s the workout done. Great work!',
}
for i in range(1, 31): GENERIC[f'n{i}'] = NUM[i] + '.'

WARMUP = [
    dict(id='squat', name='SQUATS', sub='Warm-up  ·  15 reps', kind='reps', reps=15, sets=1, sides=1,
         pace=dict(go=0.9, pause=0.15, back=0.95),
         intro=[('wu_title', 'Hip warm up.'), ('sq_1', 'Fifteen squats. Squat as deep as you can.')],
         demo=[], cues={11: ('sq_wide', 'For the last five, you can go wider.')}),
    dict(id='elephant', name='ELEPHANT WALKS', sub='Warm-up  ·  30 reps', kind='alt', reps=30, sets=1, sides=1,
         pace=dict(go=0.85, back=0.85),
         intro=[('el_1', 'Thirty elephant walks. Reach down as far as you can.'),
                ('el_2', 'Bend one knee, and let that hip sink down. Straighten the other leg, and switch.')],
         demo=[], cues={8: ('el_tingle', 'Tingles are normal.')}),
    dict(id='circles', name='HIP CIRCLES', sub='Warm-up  ·  5 each way, each leg', kind='circle', reps=5, sets=1, sides=2,
         pace=dict(go=1.9),
         intro=[('wu_shake', 'Shake out those hips.'), ('hc_1', 'Hip circles. Five each way, on each leg. Go in and out.')],
         dir2=('hc_in', 'Same leg. Now go inward.'), balance=('hc_bal', 'If you need to balance, grab something.'),
         side2=('hc_other', 'Other leg. In and out.'), dir2b=('hc_rev', 'Reverse direction.'),
         outro=('wu_work', "Let's get to work.")),
]

EX = {
 'rdl': dict(id='rdl', name='SINGLE LEG RDL', sub='10 reps each leg  ·  2 sets', kind='reps', reps=10, sets=2, sides=2,
    pace=dict(go=1.0, pause=1.2, back=1.5),
    intro=[('rdl_t', 'Single leg R D L. Ten reps each leg, two sets.'),
           ('rdl_s1', 'From standing, get a nice comfortable distance, and prop your back toes on the ground, for balance.'),
           ('rdl_s2', 'The other leg stays perfectly straight.')],
    demo=[('rdl_d1', 'Keep the back flat, and hinge from the hips until you feel a deep stretch.'),
          ('rdl_d2', 'Lift yourself back up.'), ('rdl_d3', 'Higher is easier. Deeper is harder.')],
    cues={3: ('c_backflat', 'Back flat.'), 6: ('c_hinge', 'Hinge from the hips.'), 8: ('c_frontstraight', 'Front leg straight.')}),
 'lunge_pulse': dict(id='lunge_pulse', name='LUNGE PULSE', sub='10 reps each side  ·  2 sets', kind='reps', reps=10, sets=2, sides=2,
    pace=dict(go=0.7, pause=0.0, back=0.8),
    intro=[('lp_t', 'Lunge pulse. Ten reps each side, two sets.'),
           ('lp_s1', 'Go to a lunging position. Push your hips down till you feel that stretch.')],
    demo=[('lp_d1', 'Lift the back knee off the ground, by flexing your quad.'), ('lp_d2', 'Lower it back down.'),
          ('lp_d3', 'Easier, hands closer to the floor. Harder, lift yourself up, and really flex that quad.')],
    cues={}),
 'pigeon': dict(id='pigeon', name='PIGEON STRETCH', sub='30 seconds each side  ·  2 sets', kind='hold', secs=30, sets=2, sides=2,
    pace=dict(into=2.5, out=1.5),
    intro=[('pg_t', 'Pigeon stretch. Thirty seconds each side, two sets.'),
           ('pg_s1', 'Front leg at a ninety degree angle. Back leg straight out behind you.'),
           ('pg_s2', 'Too difficult? Bend that back leg out to the side.')],
    demo=[('pg_s3', 'Bring your chest all the way down, and hold.')],
    cues={4: ('c_chestdown', 'Chest down.'), 13: ('c_holdstretch', 'Hold the stretch.')}),
 'butterfly': dict(id='butterfly', name='BUTTERFLY STRETCH', sub='30 seconds  ·  2 sets', kind='hold', secs=30, sets=2, sides=1,
    pace=dict(into=2.5, out=1.5),
    intro=[('bf_t', 'Butterfly stretch. Thirty seconds, two sets.'),
           ('bf_s1', 'Sit down. Bring your feet together, as close to your pelvis as you can.'),
           ('bf_s2', 'Push your knees down, using your elbows.')],
    demo=[('bf_s3', "The further forward you lean, the harder it gets. If you're new, knees higher is totally okay.")],
    cues={4: ('c_bf_feel', 'Feel it in the glutes, inner thighs, or low back.'), 13: ('c_bf_chest', 'Chest toward your feet.')}),
 'hip_flexor': dict(id='hip_flexor', name='HIP FLEXOR LUNGE', sub='30 seconds each leg  ·  2 sets', kind='hold', secs=30, sets=2, sides=2,
    pace=dict(into=2.5, out=1.5),
    intro=[('hf_t', 'Hip flexor lunge. Thirty seconds each leg, two sets.'),
           ('hf_s1', 'Knee on the ground. Step one foot forward.')],
    demo=[('hf_s2', 'Push your hips as close to the ground as you can. Feel a deep stretch through the front of your hip, and into your quad.'),
          ('hf_s3', 'Harder if you stay upright. Easier with your hands toward the ground.')],
    cues={4: ('c_hipsdown', 'Hips down.'), 13: ('c_hold', 'Hold.')}),
 'pancake': dict(id='pancake', name='STANDING PANCAKE GOOD MORNING', sub='10 reps  ·  2 sets', kind='reps', reps=10, sets=2, sides=1,
    pace=dict(go=3.0, pause=0.3, back=2.0),
    intro=[('pk_t', 'Standing pancake good morning. Ten reps, two sets.'), ('pk_s1', 'From standing, spread your legs out.')],
    demo=[('pk_d1', 'Sink your body forward, and stop where you feel a stretch.'), ('pk_d2', 'Lift yourself all the way back up.'),
          ('pk_d3', 'Easier with your legs closer together. Harder the closer you get to the ground.')],
    cues={2: ('c_sink', 'Sink forward.'), 4: ('c_stop', 'Stop at the stretch.'), 7: ('c_allup', 'All the way up.')}),
 'ninety': dict(id='ninety', name='90/90 EXTENSION', sub='10 each side  ·  2 sets', kind='reps', reps=10, sets=2, sides=2,
    pace=dict(go=1.5, pause=0.2, back=1.5),
    intro=[('nn_t', 'Ninety ninety extension. Ten each side, two sets.'),
           ('nn_s1', 'Front leg at ninety degrees. Back leg at ninety degrees.'),
           ('nn_s2', 'Close the gap between your heel and your knee.')],
    demo=[('nn_d1', 'Lift yourself up, by pushing up.'), ('nn_d2', 'Lower yourself back down.')],
    cues={3: ('c_pushup', 'Push up.'), 7: ('c_lower', 'Lower down.')}),
 'ham_lunge': dict(id='ham_lunge', name='HAMSTRING LUNGE', sub='30 seconds each side  ·  2 sets', kind='hold', secs=30, sets=2, sides=2,
    pace=dict(into=2.5, out=1.5),
    intro=[('hl_t', 'Hamstring lunge. Thirty seconds each side, two sets.'),
           ('hl_s1', 'Go to a lunging position. Sink your hips back, and drive your heel into the ground.')],
    demo=[('hl_s2', 'Sink your body as close to your leg as possible.'),
          ('hl_s3', 'Chest closer to your leg is harder. Higher up is easier. Pick your level, and hold it there.')],
    cues={4: ('c_heel', 'Heel into the ground.'), 13: ('c_holdthere', 'Hold it there.')}),
}

DAYS = [('day1', ['rdl', 'lunge_pulse', 'pigeon', 'butterfly']),
        ('day2', ['hip_flexor', 'pancake', 'ninety', 'ham_lunge']),
        ('day3', ['rdl', 'lunge_pulse', 'pigeon', 'butterfly'])]
REST = 30.0


def all_lines():
    out = dict(GENERIC)
    def take(d):
        for k in ('intro', 'demo'):
            for key, txt in d.get(k, []): out[key] = txt
        for key, txt in d.get('cues', {}).values(): out[key] = txt
        for k in ('dir2', 'balance', 'side2', 'dir2b', 'outro'):
            if k in d: out[d[k][0]] = d[k][1]
    for d in WARMUP: take(d)
    for d in EX.values(): take(d)
    return out

if __name__ == '__main__':
    L = all_lines(); print(len(L), 'lines,', sum(len(v.split()) for v in L.values()), 'words')
