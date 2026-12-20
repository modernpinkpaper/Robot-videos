// Radio Taiso No.1 follow-along: the timeline, the poses and the on-screen text.
// Time is counted in beats. One beat = one count = BEAT seconds.
// Mirror view: "left" in the text means the viewer's left = screen-left.
export const BEAT = 0.6;
export const INTRO_BEATS = 10, READY_BEATS = 4, OUTRO_BEATS = 12;
const PI = Math.PI;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = t => { t = clamp(t); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;

// ---- pose: every joint value, all default to a relaxed standing pose
// y jump height, tip tiptoe 0..1, knee squat angle, wide leg spread (rad per leg)
// bx torso bend forward(+)/back(-), bz torso bend to screen-left(+), by twist (+ = turn to screen-right), hx head nod (+ down)
// per arm (0 = screen-left arm, 1 = screen-right arm): U forward raise, O side raise (+ = outward), E elbow bend, I forearm inward
const KEYS = ['y', 'tip', 'knee', 'wide', 'bx', 'bz', 'by', 'hx', 'U0', 'O0', 'E0', 'I0', 'U1', 'O1', 'E1', 'I1'];
const BASE = { y: 0, tip: 0, knee: 0, wide: 0, bx: 0, bz: 0, by: 0, hx: 0, U0: 0.05, O0: 0.1, E0: 0.15, I0: 0, U1: 0.05, O1: 0.1, E1: 0.15, I1: 0 };
export function P(o = {}) {
  const p = Object.assign({}, BASE);
  for (const k in o) {
    if (k === 'U' || k === 'O' || k === 'E' || k === 'I') { p[k + '0'] = o[k]; p[k + '1'] = o[k]; }
    else p[k] = o[k];
  }
  // per-side values written after the shared ones win
  for (const k in o) if (/[UOEI][01]/.test(k)) p[k] = o[k];
  return p;
}
const W = 0.2; // the wide stance (step out)
const mix = (a, b, t) => { const r = {}; for (const k of KEYS) r[k] = lerp(a[k], b[k], t); r.emo = t < 0.5 ? a.emo : b.emo; return r; };
// keys: [[beat, poseObject], ...] over one repeat of length R. Loops back to the first key.
function keyed(R, keys) {
  const ks = keys.map(([c, o]) => [c, P(o)]);
  return c => {
    c = ((c % R) + R) % R;
    let i = ks.length - 1; while (i > 0 && ks[i][0] > c) i--;
    const [c0, p0] = ks[i]; const [c1, p1] = i + 1 < ks.length ? ks[i + 1] : [R, ks[0][1]];
    return mix(p0, p1, smooth((c - c0) / Math.max(1e-6, c1 - c0)));
  };
}

// ---- the 13 moves
const armSwing = keyed(2, [
  [0, {}],
  [0.5, { knee: 0.45, U: 0.55, O: -0.45, E: 0.3 }],
  [0.85, { knee: 0.2, U: 0.5, O: -0.35, E: 0.3 }],
  [1.5, { tip: 0.7, O: 1.65, U: 0.1 }],
  [1.8, { tip: 0.4, O: 1.3 }],
]);
const armSwingCues = [[0, 'Swing arms in front · bend knees'], [1, 'Swing arms out · rise up']];

const HIPS = { O: 0.7, U: -0.25, E: 0.1, I: 1.9 };
const UP = 0.24; // arms overhead, a little open so they clear the head

export const MOVES = [
  { en: 'Big Stretch', jp: '伸びの運動', counts: 16, az: 0, side: 50,
    tip: 'Reach up tall, then open your arms wide',
    pose: keyed(4, [
      [0, {}], [1.0, { U: 1.6, E: 0.05 }], [1.7, { U: PI, O: UP, tip: 1, E: 0 }], [2.0, { U: PI, O: UP + 0.04, tip: 1, E: 0 }],
      [2.001, { O: PI - UP - 0.04, tip: 1, E: 0 }], [2.9, { O: 1.57, tip: 0.3, E: 0 }], [3.6, { O: 0.1 }],
    ]),
    cues: { R: 4, list: [[0, 'Arms forward and up ↑'], [2, 'Open to the sides and down']] } },

  { en: 'Arm Swings + Knee Bends', jp: '腕を振って脚をまげのばす運動', counts: 16, az: 0, side: 45,
    tip: 'Bend your knees softly, swing your arms',
    pose: armSwing, cues: { R: 2, list: armSwingCues } },

  { en: 'Arm Circles', jp: '腕をまわす運動', counts: 16, az: 0, side: 50,
    tip: 'Big circles: 8 outward, then 8 inward',
    pose: c => {
      // The hand draws a big circle: crosses low in FRONT of the body, up over the head, out to the side, down.
      // Built from the hand direction so the arms always pass in front of the body, never through it.
      const th = c < 8 ? 2 * PI * (c / 2) : -2 * PI * ((c - 8) / 2);   // outward first, then inward
      const sn = Math.sin(th), cs = Math.cos(th), inside = Math.max(0, c < 8 ? sn : -sn);
      let X = c < 8 ? (sn > 0 ? -0.55 * sn : -sn) : (sn < 0 ? 0.55 * sn : sn);   // + = out to the side
      let Y = -cs, Z = 0.18 + 0.75 * inside;                                     // Z = in front of the body
      const n = Math.hypot(X, Y, Z); X /= n; Y /= n; Z /= n;
      const O = Math.asin(X), U = -Math.atan2(-Z, -Y);
      return P({ O, U, E: 0.05, knee: 0.12 * Math.abs(Math.sin(PI * c)) });
    },
    cues: { R: 16, list: [[0, 'Big circles: cross, up and out'], [8, 'Now the other way: out, up and in']] } },

  { en: 'Chest Opener', jp: '胸をそらす運動', counts: 16, az: 0, side: 60, wide: true,
    tip: 'Step out. Swing, then lift and open your chest',
    pose: keyed(4, [
      [0, { wide: W }], [0.6, { wide: W, O: 1.45, E: 0.05 }], [1.3, { wide: W, O: -0.4, U: 0.45, E: 0.2 }],
      [2.5, { wide: W, O: 2.35, U: -0.35, E: 0, bx: -0.32, hx: -0.35 }], [3.2, { wide: W, O: 2.4, U: -0.4, E: 0, bx: -0.36, hx: -0.35 }],
    ]),
    cues: { R: 4, list: [[0, 'Swing arms out, then cross'], [2, 'Arms up · open your chest']] } },

  { en: 'Side Bends', jp: '体を横にまげる運動', counts: 16, az: 0, side: 45, wide: true,
    tip: 'Arm over your head, bend to the side',
    pose: keyed(8, [
      [0, { wide: W }],
      [0.6, { wide: W, bz: 0.42, O1: 2.75, E1: 0.1, O0: 0.25 }], [1.0, { wide: W, bz: 0.32, O1: 2.65, E1: 0.1, O0: 0.25 }],
      [1.6, { wide: W, bz: 0.52, O1: 2.85, E1: 0.1, O0: 0.25 }], [2.0, { wide: W, bz: 0.5, O1: 2.85, E1: 0.1, O0: 0.25 }],
      [3.0, { wide: W }], [4.0, { wide: W }],
      [4.6, { wide: W, bz: -0.42, O0: 2.75, E0: 0.1, O1: 0.25 }], [5.0, { wide: W, bz: -0.32, O0: 2.65, E0: 0.1, O1: 0.25 }],
      [5.6, { wide: W, bz: -0.52, O0: 2.85, E0: 0.1, O1: 0.25 }], [6.0, { wide: W, bz: -0.5, O0: 2.85, E0: 0.1, O1: 0.25 }],
      [7.0, { wide: W }],
    ]),
    cues: { R: 8, list: [[0, '← Bend to the left (2 bounces)'], [2, 'Back to the middle'], [4, 'Bend to the right (2 bounces) →'], [6, 'Back to the middle']] } },

  { en: 'Forward & Back Bends', jp: '体を前後にまげる運動', counts: 16, az: 0, side: 70, wide: true,
    tip: 'Bounce down 3 times, then hands on hips and lean back',
    pose: keyed(8, [
      [0, { wide: W }],
      [0.6, { wide: W, bx: 0.95, U: 1.15, hx: 0.2 }], [1.0, { wide: W, bx: 0.8, U: 1.0, hx: 0.2 }],
      [1.6, { wide: W, bx: 1.15, U: 1.35, hx: 0.2 }], [2.0, { wide: W, bx: 1.0, U: 1.2, hx: 0.2 }],
      [2.6, { wide: W, bx: 1.35, U: 1.6, hx: 0.2 }], [3.0, { wide: W, bx: 1.3, U: 1.55, hx: 0.2 }],
      [3.8, Object.assign({ wide: W }, HIPS)],
      [4.6, Object.assign({ wide: W, bx: -0.38, hx: -0.35 }, HIPS)], [5.0, Object.assign({ wide: W, bx: -0.28, hx: -0.3 }, HIPS)],
      [5.6, Object.assign({ wide: W, bx: -0.45, hx: -0.4 }, HIPS)], [6.0, Object.assign({ wide: W, bx: -0.42, hx: -0.4 }, HIPS)],
      [7.0, Object.assign({ wide: W }, HIPS)], [7.7, { wide: W }],
    ]),
    cues: { R: 8, list: [[0, 'Bend forward · bounce 1, 2, 3'], [3, 'Stand up · hands on hips'], [4, 'Lean back · bounce 2 times'], [6, 'Back up straight']] } },

  { en: 'Body Twists', jp: '体をねじる運動', counts: 16, az: 0, side: 45, wide: true,
    tip: 'Let your arms hang loose and follow your body',
    pose: (() => {
      // the body twists; loose arms follow a moment later and wrap around (one in front, one behind)
      const tw = (() => { const k = [[0, 0.78], [0.6, -0.62], [1.0, -0.48], [1.6, -0.8], [2.0, -0.76], [2.6, 0.62], [3.0, 0.48], [3.6, 0.8], [4, 0.78]];
        return c => { c = ((c % 4) + 4) % 4; let i = 0; while (k[i + 1][0] < c) i++; return 1.2 * lerp(k[i][1], k[i + 1][1], smooth((c - k[i][0]) / (k[i + 1][0] - k[i][0]))); }; })();
      const at = c => {
        const by = tw(c), a = clamp(tw(c - 0.2) / 0.95, -1, 1), L = Math.max(0, -a), R = Math.max(0, a);
        // twist left (a<0): screen-left arm swings behind, screen-right arm wraps across the front
        return P({ wide: W, by, knee: 0.08 * Math.abs(Math.sin(PI * c)),
          U0: 0.05 - 0.75 * L + 0.95 * R, O0: 0.12 + 0.45 * L - 0.65 * R, E0: 0.2 + 0.35 * R,
          U1: 0.05 - 0.75 * R + 0.95 * L, O1: 0.12 + 0.45 * R - 0.65 * L, E1: 0.2 + 0.35 * L });
      };
      return c => c < 0.6 ? mix(P({ wide: W }), at(0.6), smooth(c / 0.6)) : at(c);
    })(),
    cues: { R: 4, list: [[0, '← Swing and twist left · arms loose'], [2, 'Swing and twist right · arms loose →']] } },

  { en: 'Arms Up & Down', jp: '腕を上下にのばす運動', counts: 16, az: 0, side: 50,
    tip: 'Hands to shoulders, push to the sky',
    pose: keyed(4, [
      [0, {}], [0.55, { U: 0.1, O: 0.35, E: 2.55 }], [1.0, { U: 0.1, O: 0.35, E: 2.55 }],
      [1.55, { U: PI, O: UP, E: 0, tip: 0.8 }], [2.0, { U: PI, O: UP, E: 0, tip: 0.8 }],
      [2.55, { U: 0.1, O: 0.35, E: 2.55 }], [3.0, { U: 0.1, O: 0.35, E: 2.55 }], [3.55, {}],
    ]),
    cues: { R: 4, list: [[0, 'Hands to shoulders'], [1, 'Push up high ↑'], [2, 'Hands to shoulders'], [3, 'Arms down']] } },

  { en: 'Diagonal Bend + Chest Opener', jp: '体を斜め下にまげ、胸をそらす運動', counts: 16, az: 0, side: 50, wide: true,
    tip: 'Reach down toward one foot, then lift and lean back',
    pose: (() => {
      const dl = { wide: W, bx: 1.0, bz: 0.3, by: 0.35, U: 1.3, O: -0.1, hx: 0.2 };
      const dr = { wide: W, bx: 1.0, bz: -0.3, by: -0.35, U: 1.3, O: -0.1, hx: 0.2 };
      const back = { wide: W, bx: -0.34, U: 2.55, O: 0.45, E: 0, hx: -0.35, tip: 0.2 };
      const d = (p, k) => Object.assign({}, p, { bx: p.bx * k, U: p.U * k });
      return keyed(8, [[0, { wide: W }], [0.6, dl], [1.0, d(dl, 0.85)], [1.6, d(dl, 1.12)], [2.0, d(dl, 1.1)], [2.9, back], [3.6, back],
        [4.6, dr], [5.0, d(dr, 0.85)], [5.6, d(dr, 1.12)], [6.0, d(dr, 1.1)], [6.9, back], [7.6, back]]);
    })(),
    cues: { R: 8, list: [[0, '↙ Reach down to the left (2 bounces)'], [2, 'Arms up · open your chest'], [4, 'Reach down to the right (2 bounces) ↘'], [6, 'Arms up · open your chest']] } },

  { en: 'Body Circles', jp: '体をまわす運動', counts: 16, az: 0, side: 45, wide: true,
    tip: 'Arms up, draw a big slow circle with your body',
    pose: c => {
      const A = 0.48 * smooth(c / 1.2) * smooth((16 - c) / 1.2);
      const th = c < 8 ? 2 * PI * c / 4 : 4 * PI - 2 * PI * (c - 8) / 4;
      return P({ wide: W, U: PI, O: 0.3, E: 0, bz: A * Math.sin(th), bx: A * 0.8 * -Math.cos(th) + A * 0.8 * (c < 1.2 || c > 14.8 ? 0 : 0), knee: 0.06 });
    },
    cues: { R: 16, list: [[0, 'Circle one way: side, back, side, down'], [8, 'Now circle the other way']] } },

  { en: 'Jumps', jp: '両脚でとぶ運動', counts: 16, az: 0, side: 45,
    tip: 'Light, springy jumps on your toes',
    pose: c => {
      const k = Math.floor(c % 8), f = c % 1, air = Math.sin(PI * f);
      const open = k === 4 || k === 6, close = k === 5 || k === 7;
      const o = open ? smooth(f * 1.7) : close ? 1 - smooth(f * 1.7) : 0;
      return P({ y: (open || close ? 0.75 : 0.5) * air, knee: 0.35 * Math.pow(1 - air, 3), tip: 0.6 * air,
        wide: 0.3 * o, O: lerp(0.15 + 0.1 * air, 2.0, o), U: lerp(0.15, 0, o), E: 0.2 });
    },
    cues: { R: 8, list: [[0, 'Small jumps · 1, 2, 3, 4'], [4, 'Open, close, open, close']] } },

  { en: 'Arm Swings + Knee Bends', jp: '腕を振って脚をまげのばす運動', counts: 16, az: 0, side: 45,
    tip: 'Same as move 2. Nearly done!',
    pose: armSwing, cues: { R: 2, list: armSwingCues } },

  { en: 'Deep Breathing', jp: '深呼吸', counts: 16, az: 0, side: 45, calm: true,
    tip: 'Slow and easy. Breathe in, breathe out',
    pose: keyed(8, [[0, {}], [3.6, { O: PI - UP, E: 0, tip: 0.5, hx: -0.2, emo: 'sweet' }], [4.2, { O: PI - UP, E: 0, tip: 0.5, hx: -0.2, emo: 'sweet' }], [7.6, {}]]),
    cues: { R: 8, list: [[0, 'Arms up slowly · breathe in'], [4, 'Arms down slowly · breathe out']] } },
];

// ---- timeline
export const TIMELINE = (() => {
  const segs = []; let b = INTRO_BEATS;
  MOVES.forEach((m, i) => { segs.push({ type: 'ready', i, b0: b, b1: b + READY_BEATS }); b += READY_BEATS; segs.push({ type: 'move', i, b0: b, b1: b + m.counts }); b += m.counts; });
  segs.push({ type: 'outro', b0: b, b1: b + OUTRO_BEATS });
  return { segs, totalBeats: b + OUTRO_BEATS, total: (b + OUTRO_BEATS) * BEAT };
})();

// Camera angle during a move: starts at the front, pans to the side view (counts 1.5 to 5.5), then holds.
// Set 1 from the front, then the camera pans (counts 7 to 9.5) and set 2 is from the side.
export function azAt(m, c) { return m.side ? m.side * smooth((c - 7) / 2.5) : 0; }
const START = P(); // standing, feet together
// The full state at time t (seconds)
export function stateAt(t) {
  const beat = t / BEAT;
  if (beat < INTRO_BEATS) return { phase: 'intro', beat, pose: Object.assign(P(), { emo: 'happy' }), az: 0, wave: beat > 1.5 && beat < 7.5 };
  const s = TIMELINE.segs.find(s => beat >= s.b0 && beat < s.b1) || TIMELINE.segs[TIMELINE.segs.length - 1];
  const c = beat - s.b0;
  if (s.type === 'outro') {
    const last = MOVES[MOVES.length - 1];
    return { phase: 'outro', beat, c, pose: Object.assign(P(), { emo: 'happy' }), az: 0, wave: c > 2.5 && c < 9 };
  }
  const m = MOVES[s.i];
  if (s.type === 'ready') {
    const prev = s.i > 0 ? MOVES[s.i - 1] : null;
    const from = prev ? prev.pose(prev.counts) : START;
    const to = m.pose(0);
    const k = smooth(c / 2.2);
    const p = mix(from, to, k); p.emo = 'happy';
    // little step when the stance changes
    if (Math.abs(from.wide - to.wide) > 0.05) p.y += 0.12 * Math.sin(PI * clamp((c - 0.4) / 1.4));
    const az = lerp(prev ? azAt(prev, prev.counts) : 0, 0, smooth((c - 0.2) / 2.6));
    return { phase: 'ready', beat, c, i: s.i, move: m, pose: p, az };
  }
  const p = m.pose(c); p.emo = p.emo || (m.calm ? 'sweet' : 'happy');
  // ease in from the start pose over the first few frames is not needed: ready already matches pose(0)
  return { phase: 'move', beat, c, i: s.i, move: m, pose: p, az: azAt(m, c) };
}
export function cueAt(m, c) {
  const R = m.cues.R, cc = ((c % R) + R) % R; let txt = m.cues.list[0][1];
  for (const [s, t] of m.cues.list) if (cc >= s) txt = t;
  return txt;
}
