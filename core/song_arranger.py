"""Symbolic song arrangement; vocal events are guides, not synthesized singing."""
from fractions import Fraction

def arrange(lines, bpm=66, bars_per_line=2):
    if not 20 <= bpm <= 240 or not isinstance(bars_per_line,int) or bars_per_line<1 or not lines:
        raise ValueError("Invalid arrangement")
    events=[]
    instruments=("piano","pizzicato","electric_guitar","marimba","dulcimer")
    motif=(59,57,55,54,52)
    def add(track,start,duration,**kw):
        events.append(dict(track=track,beat=float(start),beats=float(duration),**kw))
    for i,n in enumerate(motif):
        add(instruments[i],Fraction(i,5),Fraction(1,5),midi=n)
    cursor=4
    for line in lines:
        role=line["role"]
        if role not in ("lead","choir") or not line["text"].strip():
            raise ValueError("Invalid lyric line")
        span=4*bars_per_line
        add(role,cursor,span-4,text=line["text"],guide_midi=52 if role=="lead" else 67) if span>4 else add(role,cursor,2,text=line["text"],guide_midi=52 if role=="lead" else 67)
        start=cursor+span-2
        for j in range(10):
            add(instruments[j%5],start+Fraction(j,5),Fraction(9,50),midi=motif[j%5])
        cursor+=span
    for i in range(cursor*2):
        add("zir",Fraction(i,2),Fraction(1,4),stroke="dum" if i%4==0 else "tak")
    return dict(bpm=bpm,duration_seconds=cursor*60/bpm,events=sorted(events,key=lambda e:e["beat"]),vocal_status="guide_only")
