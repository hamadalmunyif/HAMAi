"""Index private audio without copying recordings into the repository."""
import argparse, hashlib, json, subprocess
from pathlib import Path
import numpy as np
from scipy.signal import correlate

def analyze(path):
    raw=subprocess.check_output(["ffmpeg","-v","error","-i",str(path),"-ac","1","-ar","8000","-f","f32le","-"])
    x=np.frombuffer(raw,dtype="<f4")
    if len(x)<16000: raise ValueError("Audio too short")
    frames=x[:len(x)//80*80].reshape(-1,80)
    env=np.sqrt(np.mean(frames**2,axis=1))
    o=np.maximum(0,np.diff(np.log(env+.001)))
    c=correlate(o-o.mean(),o-o.mean(),method="fft")[len(o)-1:]
    best=[]
    for i in sorted(range(30,151),key=lambda i:c[i],reverse=True):
        if all(abs(i-j)>4 for j in best): best.append(i)
        if len(best)==3: break
    return dict(name=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),duration_seconds=len(x)/8000,pulse_candidates_bpm=[round(6000/i,1) for i in best],role="arrangement_reference",voice_identity_verified=False)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("directory",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    rows=[analyze(f) for f in sorted(a.directory.iterdir()) if f.suffix.lower() in {".mp3",".m4a",".wav",".flac"}]
    a.output.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding="utf-8")
