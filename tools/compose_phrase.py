import argparse,json
from core.composer import Brief,compose
from core.melodic_wheel import Note
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--notes",nargs="+",type=int,required=True)
    p.add_argument("--bpm",type=int,default=66)
    p.add_argument("--low",type=int,default=48)
    p.add_argument("--high",type=int,default=60)
    a=p.parse_args()
    print(json.dumps(compose([Note(n,1) for n in a.notes],Brief(low=a.low,high=a.high,bpm=a.bpm)),indent=2))
