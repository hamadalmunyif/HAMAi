"""Explicit local installation; never installs into the host interpreter."""
import subprocess
import sys
from pathlib import Path

def install(environment, lockfile):
    environment=Path(environment).resolve()
    lockfile=Path(lockfile).resolve(strict=True)
    if environment.exists():
        raise ValueError("use a new isolated environment")
    subprocess.run([sys.executable,"-m","venv",str(environment)],check=True,timeout=120)
    python=environment/("Scripts/python.exe" if sys.platform=="win32" else "bin/python")
    subprocess.run([str(python),"-m","pip","--isolated","install","--require-hashes","--only-binary=:all:","--index-url","https://pypi.org/simple","-r",str(lockfile)],check=True,timeout=900)
    return str(python)
