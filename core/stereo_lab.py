"""Experimental channel strategies; separator callback must be supplied."""
import math

def estimate(left,right,separate,mode):
    if not left or len(left)!=len(right):
        raise ValueError("invalid stereo input")
    mid=[(l+r)/2 for l,r in zip(left,right)]
    side=[(l-r)/2 for l,r in zip(left,right)]
    def run(x):
        y=list(separate(x))
        if len(y)!=len(x) or not all(math.isfinite(v) for v in y):
            raise ValueError("invalid separator output")
        return y
    if mode=="dual_mono":
        a,b=run(left),run(right)
    elif mode=="mid_only":
        a=run(mid)
        b=a[:]
    elif mode=="mid_side":
        m,s=run(mid),run(side)
        a=[x+y for x,y in zip(m,s)]
        b=[x-y for x,y in zip(m,s)]
    else:
        raise ValueError("unknown mode")
    return (a,b),([x-y for x,y in zip(left,a)],[x-y for x,y in zip(right,b)])
