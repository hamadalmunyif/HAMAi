"""Local symbolic studio bridge; no external engine is implied."""
from core.song_arranger import arrange
from core.music_ir import validate

def build(lines,bpm=66,sample_rate=48000):
    if type(sample_rate) is not int or sample_rate<=0:
        raise ValueError("Invalid sample rate")
    plan=arrange(lines,bpm)
    tracks={}
    def sample(beat): return round(beat*60/bpm*sample_rate)
    for event in plan["events"]:
        track=tracks.setdefault(event["track"],{"id":event["track"],"notes":[],"cues":[]})
        start=sample(event["beat"])
        end=sample(event["beat"]+event["beats"])
        if "midi" in event:
            track["notes"].append({"start":start,"end":end,"pitch_cents":100*event["midi"],"velocity":80})
        else:
            track["cues"].append(dict(event,start=start,end=end))
    doc={"schema":1,"sample_rate":sample_rate,"duration_samples":round(plan["duration_seconds"]*sample_rate),"tracks":list(tracks.values()),"pitch_reference":"MIDI note zero = zero cents","bpm":bpm,"vocal_status":"guide_only"}
    return validate(doc)
