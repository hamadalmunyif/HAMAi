"""Meta Piano CC0 sample mapping, no silent fallback."""
from pathlib import Path
import json
NAMES=("C","Cs","D","Ds","E","F","Fs","G","Gs","A","As","B")
def sample_name(midi,velocity):
    if type(midi) is not int or not 21<=midi<=108 or type(velocity) is not int or not 1<=velocity<=127:
        raise ValueError("Unsupported note or velocity")
    layer=min(4,1+(velocity-1)//32)
    return f"INSPiano_Vel{layer:02d}_{NAMES[midi%12]}{midi//12-1}_01.wav"
def resolve(root,midi,velocity):
    root=Path(root)
    name=sample_name(midi,velocity)
    manifest=json.loads((root/"manifest.json").read_text())
    if manifest.get("id")!="meta-piano" or name not in {s["file"] for s in manifest["samples"]}:
        raise ValueError("Sample not in expected collection")
    path=root/"ogg"/Path(name).with_suffix(".ogg")
    if not path.is_file(): raise FileNotFoundError(path)
    return path
