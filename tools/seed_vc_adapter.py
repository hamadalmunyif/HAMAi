"""Run an independently installed Seed-VC backend on authorized local audio."""
import argparse
import subprocess
from pathlib import Path
import tempfile
import shutil
import sys

def convert(repo, python, source, reference, output, consent=False):
    if not consent:
        raise ValueError("Authorized voice reference required")
    repo, source, reference, output = [Path(p).resolve() for p in (repo,source,reference,output)]
    if not (repo/"inference.py").is_file() or not source.is_file() or not reference.is_file():
        raise FileNotFoundError("Missing backend or input audio")
    if output.exists():
        raise FileExistsError(output)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([str(python),str(repo/"inference.py"),"--source",str(source),
            "--target",str(reference),"--output",tmp,"--f0-condition","True",
            "--auto-f0-adjust","False","--semi-tone-shift","0","--length-adjust","1.0",
            "--diffusion-steps","30","--fp16","False"],cwd=repo,check=True,timeout=3600)
        files=list(Path(tmp).glob("vc_*.wav"))
        if len(files)!=1 or files[0].stat().st_size<=44:
            raise RuntimeError("Expected one nonempty converted WAV")
        output.parent.mkdir(parents=True,exist_ok=True)
        with output.open("xb") as dst, files[0].open("rb") as src:
            shutil.copyfileobj(src,dst)
    return output

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("repo","source","reference","output"):
        p.add_argument("--"+name,required=True)
    p.add_argument("--python",default=sys.executable)
    p.add_argument("--consent",action="store_true")
    a=p.parse_args()
    print(convert(a.repo,a.python,a.source,a.reference,a.output,a.consent))
