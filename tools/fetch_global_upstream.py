"""Fetch one pinned research upstream without creating a GitHub fork."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def main():
    p = argparse.ArgumentParser()
    p.add_argument("repo", nargs="?")
    p.add_argument("--list", action="store_true")
    p.add_argument("--ack-license", action="store_true")
    p.add_argument("--dest", type=Path, default=ROOT.parent / "HAMAi-upstreams")
    a = p.parse_args()
    entries = json.loads((ROOT / "integrations/global-instruments-lock.json").read_text())["repositories"]
    if a.list:
        for e in entries: print(e["repo"], e["license"], e["sha"])
        return
    e = next((e for e in entries if e["repo"] == a.repo), None)
    if not e: p.error("select a registered repository")
    if not a.ack_license: p.error("review upstream license and pass --ack-license")
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", e["repo"]) or not re.fullmatch(r"[0-9a-f]{40}", e["sha"]):
        raise ValueError("invalid lock entry")
    target = a.dest / e["repo"].replace("/", "__")
    if target.exists(): raise FileExistsError(target)
    target.mkdir(parents=True)
    def git(*args): return subprocess.check_output(["git", "-C", str(target), *args], text=True).strip()
    git("init")
    git("remote", "add", "origin", "https://github.com/" + e["repo"] + ".git")
    git("fetch", "--depth=1", "origin", e["sha"])
    git("checkout", "--detach", "FETCH_HEAD")
    if git("rev-parse", "HEAD") != e["sha"]: raise RuntimeError("revision mismatch")
    print(target)
if __name__ == "__main__": main()
