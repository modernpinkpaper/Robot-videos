# Word normaliser shared by check_voice.py and count_cut.py.
import re
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def say(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
    return str(n)
# whisper often writes numbers as digits ("27"): turn them back into words before comparing
SAME = {'too': 'two', 'to': 'two', 'for': 'four', 'backflat': 'back flat', 'ate': 'eight'}  # sound the same
norm0 = lambda t: re.sub(r"[^a-z ]", '', re.sub(r'\d+', lambda g: ' ' + say(g.group()) + ' ', t.lower().replace('-', ' '))).split()
norm = lambda t: ' '.join(SAME.get(w, w) for w in norm0(t)).split()
