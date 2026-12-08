"""Offline energy sensor; low energy is not proof of a vocal phrase boundary."""
import math
def candidate_gaps(rms_frames, hop_seconds, threshold, min_seconds=.25):
    if not math.isfinite(hop_seconds) or hop_seconds<=0 or threshold<0 or min_seconds<=0:
        raise ValueError("invalid sensor configuration")
    frames=list(rms_frames)
    if any(not math.isfinite(v) or v<0 for v in frames):
        raise ValueError("invalid RMS")
    result=[]; start=None
    for i,v in enumerate(frames+[float("inf")]):
        if v<threshold:
            if start is None: start=i
        elif start is not None:
            duration=(i-start)*hop_seconds
            if duration>=min_seconds:
                result.append({"start_seconds":start*hop_seconds,"end_seconds":i*hop_seconds,
                    "duration_seconds":duration,"evidence":"low_energy_only",
                    "requires_phrase_confirmation":True})
            start=None
    return result
def suggest(gap,bpm=100):
    if not math.isfinite(bpm) or bpm<=0: raise ValueError("invalid bpm")
    duration=gap["duration_seconds"]; beat=60/bpm
    return {"candidate": "short_pluck" if duration<beat else "instrumental_answer" if duration<2*beat else "sustained_cadence",
            "max_duration_seconds":duration,"preserve_pulse":True,"status":"proposal_not_rendered"}
