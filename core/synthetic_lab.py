"""Synthetic reference only: not an acoustic oud or a separation model."""
import math
import random
import wave
import io
import struct

def fixture(seconds=24, rate=48000, seed=42):
    if type(seconds) is not int or not 1<=seconds<=30 or rate not in (16000,48000):
        raise ValueError("unsupported fixture dimensions")
    rng=random.Random(seed)
    stems={k:bytearray() for k in ("target","residual","mix","replacement","edited")}
    notes=(293.6648,329.6276,349.2282*2**(1/24),392.0)
    phase=0.0
    for i in range(seconds*rate):
        t=i/rate
        beat=int(t*2)
        age=t-beat/2
        f=notes[beat%len(notes)]*2**(12*math.sin(2*math.pi*5*t)/1200)
        phase+=2*math.pi*f/rate
        env=math.exp(-7*age)*min(1,age*500)
        oud=int(6500*env*(math.sin(phase)+.3*math.sin(2*phase)))
        guitar=int(6500*env*(math.sin(phase)+.15*math.sin(3*phase)))
        drum=int(2800*math.exp(-35*age)*rng.uniform(-1,1))
        bass=int(2200*math.sin(2*math.pi*73.416*t))
        for pan in (1,.8):
            other=int(bass*pan)+drum
            for key,val in (("target",oud),("residual",other),("mix",oud+other),("replacement",guitar),("edited",guitar+other)):
                stems[key].extend(struct.pack("<h",val))
    result={}
    for key,pcm in stems.items():
        stream=io.BytesIO()
        with wave.open(stream,"wb") as w:
            w.setparams((2,2,rate,0,"NONE","not compressed"))
            w.writeframes(pcm)
        result[key]=stream.getvalue()
    return result
