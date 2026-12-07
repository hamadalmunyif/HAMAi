"""Render explicit note events; does not transcribe recordings."""
from core.digital_instruments import render
import math

def render_score(events, duration_samples, rate=48000):
    if type(duration_samples) is not int or not 0<duration_samples<=rate*300:
        raise ValueError("invalid duration")
    if rate not in (16000,44100,48000):
        raise ValueError("invalid rate")
    out=[0.0]*duration_samples
    for event in events:
        start,end=event["start_sample"],event["end_sample"]
        if type(start) is not int or type(end) is not int or not 0<=start<end<=duration_samples:
            raise ValueError("invalid note timeline")
        samples=render(event["patch"],event["pitch_cents"],(end-start)/rate,rate,event.get("velocity",.7))
        if len(samples)!=end-start:
            raise ValueError("render length mismatch")
        for i,v in enumerate(samples,start):
            out[i]+=v
    peak=max(map(abs,out))
    if not math.isfinite(peak) or peak>1:
        raise ValueError("mix exceeds headroom")
    return out
