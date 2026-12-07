"""Explicit human-annotated lyric scenes; no automatic Arabic prosody claims."""
from dataclasses import dataclass, replace
from core.ensemble import arrange

@dataclass(frozen=True)
class Scene:
    lyric: str
    emotion: str
    leader: str
    intensity: float

YA_HALABIK=(
    Scene("يا هلا بك ما بين أحبابك","welcome","oud",1.0),
    Scene("يا شاغلنا افتح لي بابك","longing","ney",.78),
    Scene("يا حلو طبعك يا زين اعتابك","admiration","qanun",.95),
    Scene("حتى زعلك يحلى بأسبابك","tender reproach","rababa",.76),
)

def compose_scenes(scenes=YA_HALABIK,bpm=52,seed=7):
    if not scenes or any(not s.lyric.strip() or not 0<s.intensity<=1 for s in scenes):
        raise ValueError("invalid scene")
    notes=arrange(bpm=bpm,bars=4*len(scenes),seed=seed,
                  leaders=tuple(s.leader for s in scenes))
    block=240*4/bpm
    # Four bars of 4/4: 16 beats per scene.
    block=16*60/bpm
    return [n if n.drum else replace(n,velocity=max(1,round(n.velocity*scenes[min(len(scenes)-1,int((n.start+1e-8)/block))].intensity))) for n in notes]
