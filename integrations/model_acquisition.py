"""Explicit, bounded acquisition of reviewed model artifacts."""
import hashlib
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def acquire(root, record, allowed_hosts, max_bytes):
    if record.get("license_reviewed") is not True or type(record.get("cost")) not in (int,float) or record["cost"] != 0:
        raise ValueError("license or cost gate")
    if not all(record.get(k) for k in ("id","revision","license","source","file","sha256")):
        raise ValueError("missing metadata")
    url=urlsplit(record["source"])
    if url.scheme!="https" or url.hostname not in allowed_hosts or url.username or url.password or url.port not in (None,443):
        raise ValueError("source not allowed")
    if not re.fullmatch(r"[0-9a-fA-F]{64}",record["sha256"]) or type(max_bytes) is not int or max_bytes<=0:
        raise ValueError("invalid checksum or size limit")
    root=Path(root).resolve()
    root.mkdir(parents=True,exist_ok=True)
    dest=(root/record["file"]).resolve()
    if not dest.is_relative_to(root) or dest==root:
        raise ValueError("outside cache")
    dest.parent.mkdir(parents=True,exist_ok=True)
    digest=hashlib.sha256()
    count=0
    temporary=None
    try:
        with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as out:
            temporary=Path(out.name)
            with build_opener(NoRedirect()).open(record["source"],timeout=30) as response:
                while chunk:=response.read(1024*1024):
                    count+=len(chunk)
                    if count>max_bytes:
                        raise ValueError("size limit exceeded")
                    digest.update(chunk)
                    out.write(chunk)
        if digest.hexdigest()!=record["sha256"].lower():
            raise ValueError("checksum mismatch")
        os.replace(temporary,dest)
        return {"file":str(dest),"bytes":count,"sha256":digest.hexdigest()}
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
