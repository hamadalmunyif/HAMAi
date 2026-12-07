"""Local Demucs adapter. Requires a separately verified local model repository."""
from pathlib import Path
import subprocess
import sys
import hashlib

def separate(source, model_repo, output, model="955717e8"):
    source=Path(source).resolve(strict=True)
    repo=Path(model_repo).resolve(strict=True)
    output=Path(output).resolve()
    if not source.is_file() or not repo.is_dir():
        raise ValueError("local input and model repository required")
    if model != "955717e8":
        raise ValueError("only verified checkpoint supported")
    checkpoint=repo/"955717e8-8726e21a.th"
    if not checkpoint.is_file():
        raise FileNotFoundError("verified Demucs checkpoint missing")
    with checkpoint.open("rb") as f:
        digest=hashlib.file_digest(f,"sha256").hexdigest() if hasattr(hashlib,"file_digest") else hashlib.sha256(f.read()).hexdigest()
    if digest != "8726e21a993978c7ba086d3872e7608d7d5bfca646ca4aca459ffda844faa8b4":
        raise ValueError("checkpoint digest mismatch")
    output.mkdir(parents=True,exist_ok=False)
    subprocess.run([sys.executable,"-m","demucs","--repo",str(repo),
        "-n",model,"-d","cpu","--two-stems","vocals","--float32",
        "--shifts","0","-o",str(output),str(source)],check=True,timeout=3600)
    folder=output/model/source.stem
    stems={k:folder/(k+".wav") for k in ("vocals","no_vocals")}
    if not all(p.is_file() and p.stat().st_size>44 for p in stems.values()):
        raise RuntimeError("missing stems")
    return {"status":"awaiting_review","stems":{k:str(p) for k,p in stems.items()}}
