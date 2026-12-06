"""Offline model artifact verification. Never downloads or executes model files."""
import hashlib
from pathlib import Path
import re

def verify_model(root, record):
    required=("id","revision","source","sha256","license","license_reviewed","file","cost")
    missing=[k for k in required if k not in record]
    if missing:
        return {"ready":False,"reason":"missing metadata","missing":missing}
    if record["license_reviewed"] is not True or type(record["cost"]) not in (int,float) or record["cost"] != 0:
        return {"ready":False,"reason":"license or cost gate"}
    if not re.fullmatch(r"[0-9a-fA-F]{64}",str(record["sha256"])):
        return {"ready":False,"reason":"invalid checksum"}
    root=Path(root).resolve()
    path=(root/record["file"]).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        return {"ready":False,"reason":"artifact missing or outside cache"}
    with path.open("rb") as stream:
        digest=hashlib.file_digest(stream,"sha256").hexdigest()
    return {"ready":digest==record["sha256"].lower(),"reason":"checksum match" if digest==record["sha256"].lower() else "checksum mismatch","sha256":digest}
