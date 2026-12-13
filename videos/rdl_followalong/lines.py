"""Every spoken line (from the approved exercise-follow-along-video rules). Keys name the wav files."""
REPS = 10
INTRO = {
    "i0": "Single leg R D L. Ten reps each leg.",
    "i1": "Hands on your hips. Step one foot back, heel up, toes down for balance.",
    "i2": "Front leg straight, foot flat, weight in your front heel.",
}
DEMO = {
    "d0": "Push your hips back, chest forward, and keep your back flat.",
    "d1": "Stop when you feel the stretch behind your front thigh, and hold for two.",
    "d2": "Squeeze your glutes and stand tall. That's one.",
}
GO = {"g0": "Nine more, with me."}
HOLD = {"hold": "Hold."}
SIDE1 = {2: ("Hips back.", "And up."), 3: ("Back flat.", "And up."), 4: ("Feel the stretch.", "And up."), 5: ("Halfway there.", "And up."),
         6: ("Front leg straight.", "And up."), 7: ("Neck long.", "And up."), 8: ("No bouncing.", "And up."), 9: ("Two more.", "And up."), 10: ("Last one.", "And up. Nice.")}
SWITCH = {"s0": "Switch legs. Other foot back, toes down."}
SIDE2 = {1: ("Hips back.", "And up."), 2: ("Back flat.", "And up."), 3: ("Squeeze to stand.", "And up."), 4: ("Weight in your front heel.", "And up."),
         5: ("Halfway.", "And up."), 6: ("Feel that stretch.", "And up."), 7: ("Hips square.", "And up."), 8: ("Three more.", "And up."), 9: ("Two more.", "And up."),
         10: ("Last one.", "And up. Great job.")}
END = {"e0": "That's one set. Rest for thirty seconds.", "e1": "Time's up. Replay this for set two."}

def unique_texts():
    out = {}
    for d in (INTRO, DEMO, GO, HOLD, SWITCH, END):
        for k, t in d.items(): out.setdefault(t, k)
    for side, cues in (("a", SIDE1), ("b", SIDE2)):
        for r, (dn, up) in cues.items():
            out.setdefault(dn, f"{side}{r}_dn"); out.setdefault(up, f"{side}{r}_up")
    return out   # text -> wav key
