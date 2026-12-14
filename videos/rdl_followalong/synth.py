# Makes one wav per unique spoken line (Chatterbox, Lily voice, lively coach).  Needs CHATTERBOX_PY.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../../voices')
import lines; from speak import synth_lines
rows = [dict(who=os.environ.get('COACH_VOICE', 'LILY'), text=t, emo='happy', out=f'{HERE}/work/{k}.wav')
        for t, k in lines.unique_texts().items() if not os.path.exists(f'{HERE}/work/{k}.wav')]
if rows: synth_lines(rows, 'explainer')
print('voice clips done')
