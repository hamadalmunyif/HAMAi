"""Continuous cents relative to A4; scale profiles are illustrative, not authoritative."""
import math

SCALES = {
    "chromatic": tuple(range(0,1200,100)),
    "quartertone": tuple(range(0,1200,50)),
    "rast": (0,200,350,500,700,900,1050),
    "bayati": (0,150,300,500,700,800,1000),
    "hijaz": (0,100,400,500,700,800,1000),
    "nahawand": (0,200,300,500,700,800,1000),
    "dorian": (0,200,300,500,700,900,1000),
    "harmonic_minor": (0,200,300,500,700,800,1100),
    "whole_tone": (0,200,400,600,800,1000),
}

def frequency(cents, reference=440.0):
    if not math.isfinite(cents) or not -12000<=cents<=12000 or not math.isfinite(reference) or reference<=0:
        raise ValueError("invalid pitch")
    return reference*2**(cents/1200)

def degrees(tonic, offsets, low, high):
    if not all(math.isfinite(x) for x in (tonic,low,high)) or not -12000<=low<=high<=12000 or abs(tonic)>12000:
        raise ValueError("invalid range")
    offsets=tuple(offsets)
    if not offsets or any(not math.isfinite(x) or not 0<=x<1200 for x in offsets):
        raise ValueError("invalid scale")
    return sorted({tonic+1200*k+d for k in range(math.floor((low-tonic)/1200)-1,math.ceil((high-tonic)/1200)+1) for d in offsets if low<=tonic+1200*k+d<=high})

def nearest(cents, allowed):
    if not math.isfinite(cents) or not allowed or any(not math.isfinite(x) for x in allowed):
        raise ValueError("invalid pitch candidates")
    return min(allowed,key=lambda x:(abs(x-cents),x))

def transition(source, destination, tolerance=15):
    """Return pairs of nearby pitch classes; does not certify a maqam modulation."""
    if not math.isfinite(tolerance) or not 0<=tolerance<=100:
        raise ValueError("invalid tolerance")
    return [(a,b) for a in source for b in destination if abs((a-b+600)%1200-600)<=tolerance]
