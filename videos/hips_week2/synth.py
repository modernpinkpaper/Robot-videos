# One wav per unique spoken line (Chatterbox, LILY voice, via voices/speak.py). Needs CHATTERBOX_PY.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../../voices')
import plan; from speak import synth_lines
rows = [dict(who='LILY', text=t, emo='happy', out=f'{HERE}/work/voice/{k}.wav')
        for k, t in plan.all_lines(tuple(int(x) for x in os.environ.get('WEEKS', '2').split(','))).items() if not os.path.exists(f'{HERE}/work/voice/{k}.wav')]
print(len(rows), 'to make', flush=True)
if rows: synth_lines(rows, 'explainer')
print('voice clips done')
