"""Explicit local download; no private audio upload or model execution."""
import argparse,json
from pathlib import Path
from huggingface_hub import snapshot_download
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--model",required=True)
    p.add_argument("--cache",required=True)
    a=p.parse_args()
    models=json.loads((Path(__file__).resolve().parents[1]/"integrations/voice-models.json").read_text())
    m=next((m for m in models if m["id"]==a.model),None)
    if not m or m["license"]!="apache-2.0":
        p.error("Model not approved for download by this workflow")
    print(snapshot_download(repo_id=m["id"],revision=m["revision"],cache_dir=a.cache,allow_patterns=["*.safetensors","*.json","*.txt","*.md","*.yaml","*.model","*.ckpt"]))
if __name__=="__main__": main()
