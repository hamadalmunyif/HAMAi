"""Hub metadata preflight; no inference or implicit downloads."""
import re

def preflight(record, api):
    revision=record.get("revision","")
    if not re.fullmatch(r"[0-9a-f]{40}",revision):
        raise ValueError("full revision required")
    info=api.model_info(record["id"],revision=revision,files_metadata=True)
    if info.sha!=revision:
        raise ValueError("revision mismatch")
    return {"id":record["id"],"revision":revision,"gated":info.gated,
            "files":[{"name":f.rfilename,"bytes":f.size} for f in info.siblings],
            "ready":False}

def main():
    import argparse,json
    from huggingface_hub import HfApi
    p=argparse.ArgumentParser()
    p.add_argument("id")
    p.add_argument("revision")
    a=p.parse_args()
    print(json.dumps(preflight(vars(a),HfApi()),indent=2))

if __name__=="__main__":
    main()
