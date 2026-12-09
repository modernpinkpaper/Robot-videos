# PLAYER PROFILE: DALIA. A fun "video game character sheet" built from Dalia's own assessments (Documents A, B, D, Dec 2026).
# Look: blocky toy-game characters (Dalia asked for a blocky game look instead of the usual robots). Format: explainer with game cards.
# Line = (WHO, text, emotion, pause before, card). Card = 'kind|a|b|c' shown at the top while the line plays (see index.html).
# Shots use the same syntax as no_lies/plan.py: 'L3' = when line 3 starts, 'L3+1.8' = 1.8 s later, 'E-1' = 1 s before the scene ends.
TOTAL = None   # set by build_audio.py from the real voice lengths (end = last line + 2.5 s)
N, D = 'NARRATOR', 'DALIA'
SCENES = [
 dict(id='intro', pre=1.8, post=0.9, prop='spawn', lines=[
   (N, "Loading player profile.", 'neutral', 0, 'title|PLAYER PROFILE|loading...'),
   (N, "Name: Dalia. Class: builder and fixer.", 'happy', 0.4, 'id|DALIA|Builder & Fixer'),
   (D, "Okay. Let's see what it says.", 'happy', 0.4, ''),
   (N, "It's built from nineteen tests and forty interview answers. Every answer is yours.", 'neutral', 0.4, 'big|19 tests|557 answers|all your own words'),
   (N, "Not a diagnosis. Just a very nosy second opinion.", 'smug', 0.3, '')]),
 dict(id='stats', pre=0.6, post=0.8, prop='bars', lines=[
   (N, "First, the big stats.", 'neutral', 0, 'title|BASE STATS|'),
   (N, "Drive to achieve. Twenty out of twenty. That's the max.", 'excited', 0.3, 'stat|Drive to achieve|20|20'),
   (N, "Taking charge. Nineteen out of twenty.", 'happy', 0.3, 'stat|Taking charge|19|20'),
   (N, "Love of big crowds... five out of twenty.", 'deadpan', 0.4, 'stat|Love of big crowds|5|20'),
   (D, "Yeah. That one's right.", 'deadpan', 0.4, ''),
   (N, "Getting lost in what you're doing? Nine point three out of ten.", 'happy', 0.4, 'stat|Getting absorbed|9.3|10'),
   (N, "Loneliness: zero. Your circle is small, and it's enough.", 'sweet', 0.4, 'stat|Loneliness|0|10')]),
 dict(id='iq', pre=0.6, post=0.9, prop='brain', lines=[
   (N, "Now the question everybody wants answered. IQ.", 'dramatic', 0, 'title|IQ and EQ|'),
   (N, "You never took an IQ test. So this is a guess, not a score.", 'neutral', 0.4, 'note|No IQ test was taken|this part is a fun guess'),
   (N, "But you love puzzles, you chase every question, and you taught yourself to build apps with AI.", 'happy', 0.3, 'list|Puzzles: 5 of 5|Curiosity: 3.8 of 4|Hard thinking: 75 of 90'),
   (N, "My guess? Above average. Somewhere around one fifteen to one twenty five.", 'smug', 0.5, 'big|IQ guess|115 to 125|just a guess'),
   (N, "EQ is more interesting, because it splits in two.", 'neutral', 0.5, ''),
   (N, "Reading and comforting other people? About nine out of ten.", 'sweet', 0.3, 'stat|EQ for other people|9|10'),
   (N, "Naming your own feelings, in the middle of a fight? Closer to five.", 'deadpan', 0.4, 'stat|EQ for yourself, mid-fight|5|10'),
   (D, "That's... fair.", 'deadpan', 0.5, '')]),
 dict(id='powers', pre=0.6, post=0.8, prop='stars', lines=[
   (N, "Special powers unlocked.", 'excited', 0, 'title|SPECIAL POWERS|'),
   (N, "Power one: the fixer. You're happiest when a real problem gets solved, and you can see the result.", 'happy', 0.3, 'power|1|The Fixer|solve it, see it'),
   (N, "Power two: the itch. A question with no answer won't let you rest.", 'happy', 0.4, 'power|2|The Itch|curiosity 3.8 of 4'),
   (N, "Power three: comfort mode. Making someone feel better is your strongest social skill.", 'sweet', 0.4, 'power|3|Comfort Mode|4.75 of 5'),
   (N, "Power four: you think highly of yourself, but never above anyone else.", 'happy', 0.4, 'power|4|Steady Confidence|no ego needed'),
   (N, "Power five: you make complicated things simple. And you actually enjoy it.", 'happy', 0.4, 'power|5|Make It Simple|5 of 5')]),
 dict(id='debuffs', pre=0.6, post=0.8, prop='cloud', lines=[
   (N, "Every player has debuffs. Here are yours.", 'neutral', 0, 'title|DEBUFFS|'),
   (N, "Debuff one: the worry loop. Eighteen out of twenty.", 'worried', 0.3, 'debuff|1|Worry Loop|18 of 20'),
   (N, "Most of your worries are about things only other people can decide.", 'worried', 0.4, ''),
   (N, "And fixing can't finish a problem that isn't yours to fix.", 'neutral', 0.4, ''),
   (N, "Debuff two: focus lock. When you're upset, nothing else gets in.", 'stern', 0.5, 'debuff|2|Focus Lock|23 of 25'),
   (N, "Debuff three: a tiny sticky note in your head. Great plans. The steps fall out.", 'deadpan', 0.5, 'debuff|3|Tiny Sticky Note|30 of 45'),
   (D, "Wait. Why did I walk in here?", 'shock', 0.5, ''),
   (N, "Debuff four: the volume knob. Calm when you help others argue. Loud in your own.", 'smug', 0.5, 'debuff|4|Volume Knob|anger 17 of 20'),
   (N, "Debuff five: slow to start, and almost impossible to stop.", 'deadpan', 0.5, 'debuff|5|Hard to Stop|start slow, stop never')]),
 dict(id='glitches', pre=0.6, post=0.8, prop='laundry', lines=[
   (N, "Now the strange stuff. The glitches.", 'dramatic', 0, 'title|GLITCHES|'),
   (N, "Glitch one: unfinished chores don't block your rest. Mess does.", 'neutral', 0.3, 'glitch|1|Mess blocks rest, chores don\'t'),
   (N, "A neat pile of laundry? Fine. A messy pile? Absolutely not.", 'smug', 0.4, ''),
   (D, "It just has to look calm.", 'deadpan', 0.4, ''),
   (N, "Glitch two: a wild imagination, but please don't change your routine.", 'happy', 0.5, 'glitch|2|Big imagination, same routine'),
   (N, "Glitch three: you learn by chatting with AI.", 'neutral', 0.5, 'glitch|3|Chats fade, repeats stay'),
   (N, "But what really sticks is what you repeat. Like a surah your aunt taught you years ago.", 'sweet', 0.3, ''),
   (N, "Glitch four: you'd rather be right than agreed with. So small choices can take a while.", 'smug', 0.5, 'glitch|4|Right beats agreed')]),
 dict(id='famous', pre=0.6, post=0.8, prop='frames', lines=[
   (N, "Famous people who share one of your traits.", 'neutral', 0, 'title|YOU HAVE THIS IN COMMON WITH...|'),
   (N, "Sherlock Holmes. Can't rest until the mystery's solved.", 'smug', 0.4, 'famous|Sherlock Holmes|the unsolved itch'),
   (N, "Marie Kondo. A calm-looking room means a calm mind.", 'sweet', 0.4, 'famous|Marie Kondo|calm space, calm mind'),
   (N, "Gordon Ramsay. Gentle when he's helping, loud in his own kitchen.", 'laugh', 0.4, 'famous|Gordon Ramsay|calm helper, loud fighter'),
   (D, "Okay, that one hurts.", 'laugh', 0.5, ''),
   (N, "Leonardo da Vinci. Loved starting new projects more than finishing old ones.", 'happy', 0.5, 'famous|Leonardo da Vinci|builder, not keeper'),
   (N, "And Mister Rogers. Best one on one. Not a big fan of crowds.", 'sweet', 0.4, 'famous|Mister Rogers|one-on-one helper')]),
 dict(id='bonus', pre=0.6, post=0.8, prop='quest', lines=[
   (N, "Bonus facts.", 'neutral', 0, 'title|BONUS FACTS|'),
   (N, "Best job match: helping people by figuring things out.", 'happy', 0.3, 'stat|Helping people|37|40'),
   (N, "Worst job match: sales. Selling got a one.", 'deadpan', 0.4, 'stat|Selling and marketing|1|5'),
   (N, "Your lowest values: thrills, and caring what people think.", 'smug', 0.4, 'list|Lowest values|Thrills|What people think'),
   (N, "Lowest stat right now: health. Six point seven. That's the next level to grind.", 'neutral', 0.4, 'stat|Health|6.7|10'),
   (N, "And your secret quest: stop working in the business, and start working on it.", 'dramatic', 0.5, 'quest|SECRET QUEST|Work ON the business, not IN it')]),
 dict(id='final', pre=0.6, post=2.5, prop='trophy', lines=[
   (N, "Final rating.", 'dramatic', 0, 'title|FINAL RATING|'),
   (N, "A leader who builds things, worries too much, and helps everyone except herself.", 'sweet', 0.4, 'id|DALIA|Level: Boss'),
   (N, "Your power-up for this week: before you fix anything, ask, is this mine to fix?", 'happy', 0.5, 'quest|POWER-UP|"Is this mine to fix?"'),
   (D, "Mine, or not mine. Got it.", 'happy', 0.5, ''),
   (N, "Profile saved.", 'happy', 0.5, 'title|PROFILE SAVED|')]),
]
# Shots: a new camera move on every line, and a second one in the middle of long lines (cut every 1.5 to 3 s).
ROT = ['closeUp', 'pushIn', 'lowAngle', 'orbit', 'zoomLens', 'dollySide', 'closeUp2', 'wide', 'pan', 'crane']
k = 0
for si, s in enumerate(SCENES):
    sh = [('aerial' if si == 0 else ('orbit' if ROT[k % len(ROT)] in ('wide', 'pan') else 'wide'), 0)]
    for li, l in enumerate(s['lines']):
        name = ROT[k % len(ROT)]; k += 1
        if s['id'] == 'iq' and li == 3: name = 'dollyZoom'            # the one dolly zoom: the IQ guess
        sh.append((name, 'L%d' % li))
        nw = len(l[1].split())
        for extra in ([1.9, 3.8] if nw > 14 else [1.9] if nw > 8 else []):
            sh.append((ROT[k % len(ROT)], 'L%d+%.1f' % (li, extra))); k += 1
    if si == len(SCENES) - 1: sh.append(('pullBack', 'E-2.2'))
    s['shots'] = sh
