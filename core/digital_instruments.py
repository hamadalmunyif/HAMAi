"""Experimental mono additive synthesizer, not acoustic emulation."""
import math

PATCHES = {
    "najdi_pluck": ((1,1.),(2,.35),(3,.18),(5,.08)),
    "glass_strings": ((1,1.),(2,.2),(4,.22),(7,.12)),
    "desert_reed": ((1,1.),(3,.32),(5,.15)),
    "pulse_keys": ((1,1.),(2,.5),(4,.12)),
    "sub_bass": ((1,1.),(2,.12)),
}

def render(patch, cents, seconds, rate=48000, velocity=.7):
    """Pitch in cents relative to A4; returns normalized float samples."""
    if patch not in PATCHES or rate not in (16000,44100,48000):
        raise ValueError("unsupported patch or rate")
    if not all(math.isfinite(x) for x in (cents,seconds,velocity)):
        raise ValueError("nonfinite parameter")
    if not -4800<=cents<=4800 or not 0<seconds<=30 or not 0<=velocity<=1:
        raise ValueError("parameter outside bounds")
    f=440*2**(cents/1200)
    harmonics=[(h,a) for h,a in PATCHES[patch] if h*f<rate/2]
    if not harmonics:
        raise ValueError("pitch exceeds Nyquist")
    norm=sum(a for h,a in harmonics)
    n=round(seconds*rate)
    result=[]
    for i in range(n):
        t=i/rate
        env=min(1,t/.008,(n-1-i)/rate/.025)
        if patch in ("najdi_pluck","pulse_keys"):
            env*=math.exp(-3*t)
        result.append(velocity*env*sum(a*math.sin(2*math.pi*h*f*t) for h,a in harmonics)/norm)
    return result
