"""Local monophonic voice analysis, not identity cloning."""
import numpy as np
import librosa
import soundfile as sf

def analyze(path):
    y,sr=librosa.load(path,sr=22050,mono=True,duration=600)
    if len(y)<2048 or not np.isfinite(y).all() or np.max(np.abs(y))<1e-5:
        raise ValueError("Need non-silent audio")
    f0,voiced,prob=librosa.pyin(y,fmin=55,fmax=700,sr=sr,frame_length=2048,hop_length=256)
    valid=np.isfinite(f0)&voiced&(prob>=.5)
    if not valid.any():
        raise ValueError("No reliable voiced frames")
    midi=librosa.hz_to_midi(f0[valid])
    return {"sample_rate":sr,"duration":len(y)/sr,"voiced_fraction":float(valid.mean()),
            "midi_percentiles":np.percentile(midi,[10,50,90]).tolist(),
            "frames":[{"sample":int(i*256),"hz":float(f0[i]),"confidence":float(prob[i])} for i in np.flatnonzero(valid)]}
