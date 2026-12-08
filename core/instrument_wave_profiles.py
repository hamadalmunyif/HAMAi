"""Initial instrument-specific synthesis profiles; heuristic, not measured."""
PROFILES = {
 "oud": dict(partials=[1,.72,.46,.25,.18,.12],attack=.004,decay=.85,detune_cents=2.5,excitation="alternate_pick"),
 "electric_oud": dict(partials=[1,.78,.48,.32,.22,.14],attack=.003,decay=1.8,detune_cents=3,excitation="alternate_pick"),
 "qanun": dict(partials=[1,.8,.55,.4,.22,.16],attack=.002,decay=1.4,detune_cents=2,excitation="finger_pick"),
 "guitar": dict(partials=[1,.5,.3,.18,.1],attack=.006,decay=1.6,detune_cents=0,excitation="finger_pick"),
 "electric_guitar": dict(partials=[1,.65,.4,.3,.2],attack=.004,decay=2.5,detune_cents=0,excitation="pick"),
 "piano": dict(partials=[1,.65,.42,.25,.15],attack=.003,decay=2.8,detune_cents=1.5,excitation="hammer"),
 "violin": dict(partials=[1,.8,.6,.4,.25],attack=.09,decay=.3,vibrato_hz=5.2,vibrato_cents=18,excitation="bow"),
 "rababa": dict(partials=[1,.85,.55,.38,.25],attack=.12,decay=.25,vibrato_hz=4.2,vibrato_cents=15,excitation="bow"),
 "nay": dict(partials=[1,.2,.12,.05],attack=.13,decay=.18,vibrato_hz=4.1,vibrato_cents=12,excitation="air_jet"),
 "saxophone": dict(partials=[1,.48,.65,.32,.22],attack=.065,decay=.2,vibrato_hz=5,vibrato_cents=20,excitation="reed"),
 "zir": dict(partials=[1,.6,.3],attack=.001,decay=.18,excitation="membrane"),
 "tar": dict(partials=[1,.45,.25],attack=.001,decay=.12,excitation="membrane"),
}
def profile(instrument):
    import copy
    if instrument not in PROFILES: raise ValueError("No instrument-specific profile: "+instrument)
    return dict(copy.deepcopy(PROFILES[instrument]),evidence="heuristic_not_measured")
