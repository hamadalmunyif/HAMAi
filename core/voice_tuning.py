"""Engine-neutral per-voice pitch curves in cents relative to A4."""
import math
from bisect import bisect_right

def pitch_at(points, time):
    points=tuple(points)
    if not points or not math.isfinite(time):
        raise ValueError("invalid curve")
    if any(not math.isfinite(t) or not math.isfinite(c) or t<0 or abs(c)>12000 for t,c in points):
        raise ValueError("invalid point")
    if any(b[0]<=a[0] for a,b in zip(points,points[1:])):
        raise ValueError("unordered curve")
    i=bisect_right([p[0] for p in points],time)
    if i==0: return points[0][1]
    if i==len(points): return points[-1][1]
    t,c=points[i-1]
    u,d=points[i]
    return c+(d-c)*(time-t)/(u-t)

def voice_frequencies(curves,time,reference=440.0):
    if not math.isfinite(reference) or reference<=0:
        raise ValueError("invalid reference")
    return {key:reference*2**(pitch_at(points,time)/1200) for key,points in curves.items()}

def scala_edo(n):
    if type(n) is not int or not 1<=n<=12000:
        raise ValueError("invalid division")
    return f"! HAMAi-{n}edo.scl\n{n} equal divisions of octave\n{n}\n"+ "".join(f"{1200*i/n:.9f}\n" for i in range(1,n+1))
