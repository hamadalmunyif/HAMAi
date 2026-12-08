import argparse,json
from pathlib import Path
from core.transcript_alignment import compare
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("reference")
    p.add_argument("transcript")
    a=p.parse_args()
    print(json.dumps(compare(Path(a.reference).read_text(encoding="utf-8"),Path(a.transcript).read_text(encoding="utf-8")),ensure_ascii=False,indent=2))
