"""Compile preferences into a plan, never claim audio execution."""
from core.music_dna import MusicDNA
from core.music_kernel import select, plan_voice

def compile_music(dna, candidates, *, transpose_cents=0, preserve_source=True):
    if not isinstance(dna, MusicDNA):
        raise TypeError("MusicDNA required")
    if type(preserve_source) is not bool or not preserve_source:
        raise ValueError("source preservation required")
    voice=plan_voice(transpose_cents, -4 if dna.expression=="soft-plaintive" else 0)
    tasks=["group-separation","voice-analysis","voice-expression","arrangement","verification"]
    if transpose_cents:
        tasks.insert(3,"accompaniment-transposition")
    routes=[{"task":task,**select(task,candidates,private=True)} for task in tasks]
    return {"schema":1,"status":"blocked" if any(r["status"]=="blocked" for r in routes) else "planned",
            "dna":dna.export(),"voice":voice,"routes":routes,
            "preserve_source":True,"preserve_timeline":True,
            "tempo_policy":"preserve_source","execution_performed":False,
            "require_audition":True}
