"""Hand-authored phrase exercises, not a trained model. Concert MIDI pitches."""
MOTIF = [(59,1),(57,.5),(55,.5),(54,1),(52,1)]
ANSWER = [(55,.5),(57,.5),(59,1),(62,1),(59,1)]
def exercise(instrument, mood="dance", bpm=66):
    if instrument not in ("sax","qanun","piano") or mood not in ("dance","sad","exuberant") or not 20<=bpm<=240:
        raise ValueError("invalid exercise")
    events=[]
    def emit(p,t,d,v,art,**kw):
        events.append(dict(midi=p,start_beat=t,duration_beats=d,velocity=v,articulation=art,**kw))
    for bar in range(4):
        phrase=(MOTIF,ANSWER,ANSWER,MOTIF)[bar]
        t=bar*4
        for j,(p,d) in enumerate(phrase):
            v={"sad":55,"dance":76,"exuberant":92}[mood]+(8 if j==2 else 0)
            if instrument=="sax":
                emit(p,t,d*(.72 if j==len(phrase)-1 else .97),v,"legato" if j else "tongued",breath_end=j==len(phrase)-1,expression=[.45,.85,.7,.25] if j==len(phrase)-1 else [.55,.85,.75])
            else:
                density={"sad":2,"dance":4,"exuberant":8}[mood]
                n=max(1,round(d*density))
                for k in range(n):
                    emit(p,t+k*d/n,d/n*.72,v-(12 if k%2 else 0),"pluck" if instrument=="qanun" else "detached",hand="R" if k%2==0 else "L")
                if j==0:
                    emit(p-12,t,d*.8,v-20,"bass")
            t+=d
    return dict(instrument=instrument,mood=mood,bpm=bpm,beats=16,events=sorted(events,key=lambda e:e["start_beat"]),status="hand_authored_not_trained")
