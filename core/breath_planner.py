"""Planning estimates, not physiological measurements."""
import math

def plan_phrase(syllables, bpm=66, max_voiced_seconds=3.2, breath_seconds=.45, max_syllables_per_second=3.5):
    if type(syllables) is not int or syllables<1 or syllables>10000:
        raise ValueError("invalid syllable count")
    if not all(math.isfinite(v) for v in (bpm,max_voiced_seconds,breath_seconds,max_syllables_per_second)):
        raise ValueError("nonfinite settings")
    if not 30<=bpm<=240 or not .5<=max_voiced_seconds<=15 or not .1<=breath_seconds<=3 or not .5<=max_syllables_per_second<=10:
        raise ValueError("invalid settings")
    beat=60/bpm
    capacity=math.floor(max_voiced_seconds*max_syllables_per_second)
    if capacity<1:
        raise ValueError("no syllable fits")
    events=[]; cursor=0; remaining=syllables
    while remaining:
        count=min(capacity,remaining)
        voiced=count/max_syllables_per_second
        span=math.ceil((voiced+breath_seconds)/beat)*beat
        events.append({"role":"lead","start":cursor,"duration":voiced,"syllables":count})
        events.append({"role":"instrument_or_choir","start":cursor+voiced,"duration":span-voiced})
        cursor+=span; remaining-=count
    return {"events":events,"duration":cursor,"beat_seconds":beat,"pulse_continuous":True,"status":"estimated_not_measured"}
