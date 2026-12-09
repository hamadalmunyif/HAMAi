"""Fetch one approved fork; never execute its code."""
import argparse,json,re,subprocess
from pathlib import Path
def main():
    p=argparse.ArgumentParser()
    p.add_argument("name")
    p.add_argument("--root",type=Path,required=True)
    a=p.parse_args()
    rows=json.loads((Path(__file__).resolve().parents[1]/"integrations/forks-lock.json").read_text())
    row=next((r for r in rows if r["repo"].split("/")[-1]==a.name),None)
    if not row or not re.fullmatch(r"hamadalmunyif/[A-Za-z0-9_.-]+",row["repo"]) or not re.fullmatch(r"[0-9a-f]{40}",row["revision"]):
        p.error("Unknown or invalid locked source")
    dest=a.root.resolve()/a.name
    dest.mkdir(parents=True,exist_ok=False)
    def git(*args):
        subprocess.run(["git","-C",str(dest),*args],check=True,timeout=1800)
    git("init")
    git("remote","add","origin","https://github.com/"+row["repo"]+".git")
    git("fetch","--depth=1","origin",row["revision"])
    git("checkout","--detach","FETCH_HEAD")
    actual=subprocess.check_output(["git","-C",str(dest),"rev-parse","HEAD"],text=True).strip()
    if actual!=row["revision"]: raise RuntimeError("Revision mismatch")
    print(json.dumps({"source":row["repo"],"revision":actual,"status":"checked_out_not_installed"}))
if __name__=="__main__": main()
