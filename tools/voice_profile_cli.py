import argparse,json
from core.voice_profile import analyze
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("audio")
    p.add_argument("output")
    a=p.parse_args()
    with open(a.output,"w",encoding="utf-8") as f:
        json.dump(analyze(a.audio),f,ensure_ascii=False)
