# Handoff: the "cartoon girl" exercise animation style

This folder is a finished example: `single_leg_rdl_followalong.mp4` (Single Leg RDL, 10 reps each leg).
Another session can copy this folder and make a new exercise video in the SAME look.
Keep your own exercise rules (the `exercise-follow-along-video` skill). Only the LOOK comes from here.

Look at `style_ref.png` first. It shows 12 frames from the finished video.

## What the look is
- A 2D cartoon girl, seen from the side, facing right. Brown hair, pink top, blue jeans, white shoes, pink blush.
- Soft pastel background: pink to lilac sky, soft white circles, a pink floor with a mint mat.
- Faces: `happy` (smiling closed eyes), `calm` (open eyes), `strain` (squeezed eyes, small open mouth).
- Top: white title card ("SINGLE LEG RDL", "10 reps each leg · 2 sets") and a dark caption pill with the line being spoken.
- Bottom HUD card: REP n/10, a SIDE or WATCH tag, 10 progress dots, a DOWN / HOLD / UP bar, and "m:ss left" in orange.
- Colored label pills with a line and dot pointing at the body part. Green = do this, orange = position, purple = tip, pink/red = feel it here.
- A soft red glow on the muscle being stretched.
- Gentle camera drift, a small zoom in for the setup and the teaching rep.
- REST card with a big orange countdown and a progress bar.
- Side 2 is the same drawing, mirrored.
- Size: 1080x1920 (drawn at 576x1024 and scaled up), 30 fps.

## The files
| File | What it does |
|---|---|
| `engine_part.txt` | The girl and the set. Bones, poses, face, colors (`COL`), background. Do not change the look. |
| `film_part.txt` | This exercise: the poses (`P_STAND`, `P_KICK`, `P_HINGE`...), `poseAt(t)`, labels, HUD, rest card, `frame(t)`. **This is the part you rewrite for a new exercise.** |
| `index.html` | Made by joining the two: `cat engine_part.txt film_part.txt > index.html` |
| `lines.py` | Every spoken line. |
| `build_timeline.py` | Measures each voice clip and times every move to it (2 s down, 2 s hold, 2 s up, 0.2 s reset). Writes `work/timeline.js` and mixes `work/voice.wav`. `--estimate` works with no voice yet. |
| `synth.py` | Makes the voice clips (Chatterbox, Lily voice). Optional: use your own voice tool if you have one, just save one wav per line as `work/<key>.wav`. |
| `render.js` | Opens `index.html` in a hidden browser and saves every frame as a PNG. |

## How a pose works (in `film_part.txt`)
```js
{ hip: [x, y],            // hip position (floor is y = 800, center x = 288)
  torso: 0,               // lean in degrees (0 = upright, 72 = bent forward)
  headTilt: 0, face: 'happy',
  legs: { near: { ankle: [x, y], foot: 92 },          // place the ankle, the knee bends by itself
          far:  { ankle: [x, y], foot: 28 } },        // or use fk: [thighAngle, shinAngle]
  arms: { near: { at: 'hip', off: [20, -12], bend: 1 },   // hand on hip
          far:  { rel: [4, 108], bend: 1 } } }            // hand relative to shoulder
```
Moves are made by blending two poses: `lerpV(A, B, ease(k))`, or several with `track([[0,A],[0.5,B],[1,C]], k)`.

## Steps to make a new exercise
1. Copy this whole folder to a new folder (for example `videos/glute_bridge_followalong/`).
2. Rewrite `lines.py` with the new exercise's lines (same keys style).
3. In `film_part.txt`, make new poses for the exercise, change `poseAt(t)` and the labels. Keep `topBar`, `hud`, `restRing`, `label`, `pill`, `glow` as they are.
4. `cat engine_part.txt film_part.txt > index.html`
5. `python3 build_timeline.py --estimate`, then `node render.js check 30 5,12,20,60` and LOOK at the check frames.
6. Make the voice clips, then `python3 build_timeline.py` (real timing + `work/voice.wav`).
7. `node render.js frames 30`
8. `ffmpeg -framerate 30 -i frames/%05d.png -i work/voice.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 160k -shortest <exercise>_followalong.mp4`
9. Look at frames from every part before sharing. Check the video and audio are the same length.

## What the computer needs
- Node.js with Playwright and its Chromium (`npm i playwright` then `npx playwright install chromium`).
- Python 3 and ffmpeg.
- A voice tool (Chatterbox with the repo's `voices/speak.py`, or your own).

## Lessons learned
- Labels are drawn in screen space and kept inside the frame (see `label()` + `UIQ`), so they never get cut off at the edge.
- If a cue is longer than the 2 s down move, the down move stretches so the voice never overlaps "Hold."
- Very short one-word clips (like "Up.") can come out unclear. "And up." was clearer.
- During the teaching rep the HOLD box shows just "HOLD" (no countdown).
