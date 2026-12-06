"""Local content-addressed storage; no network access."""
import hashlib
import json
import os
import tempfile
from pathlib import Path

def put(root, payload, operation, parents=(), parameters=None):
    root=Path(root)
    root.mkdir(parents=True,exist_ok=True)
    digest=hashlib.sha256(payload).hexdigest()
    for parent in parents:
        if not isinstance(parent,str) or len(parent)!=64 or any(c not in "0123456789abcdef" for c in parent):
            raise ValueError("invalid parent")
        read(root,parent)
    receipt={"schema":1,"sha256":digest,"operation":operation,"parents":list(parents),"parameters":parameters or {}}
    encoded=json.dumps(receipt,sort_keys=True,allow_nan=False).encode()
    def publish(path,data):
        if path.exists():
            if path.read_bytes()!=data:
                raise ValueError("artifact integrity failure")
            return
        with tempfile.NamedTemporaryFile(dir=root,delete=False) as f:
            temp=Path(f.name)
            f.write(data)
        try:
            os.link(temp,path)
        except FileExistsError:
            if path.read_bytes()!=data:
                raise ValueError("artifact integrity failure")
        finally:
            temp.unlink(missing_ok=True)
    publish(root/digest,payload)
    receipt_id=hashlib.sha256(encoded).hexdigest()
    publish(root/(receipt_id+".json"),encoded)
    return {**receipt,"receipt_id":receipt_id}

def read(root,digest):
    if not isinstance(digest,str) or len(digest)!=64 or any(c not in "0123456789abcdef" for c in digest):
        raise ValueError("invalid digest")
    data=(Path(root)/digest).read_bytes()
    if hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError("artifact integrity failure")
    return data
