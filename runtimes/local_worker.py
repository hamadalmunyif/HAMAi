"""Local worker: no network requests or implicit dependency installation."""
import argparse
import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

def probe():
    return {"ffmpeg": shutil.which("ffmpeg"), "ffprobe": shutil.which("ffprobe"),
            "libraries": {n: importlib.util.find_spec(n) is not None
                          for n in ("torch", "demucs", "basic_pitch", "onnxruntime", "audio_separator")}}

def inspect_audio(source):
    if not source.is_file():
        raise FileNotFoundError(source)
    executable = shutil.which("ffprobe")
    if not executable:
        raise RuntimeError("ffprobe unavailable")
    result = subprocess.run([executable, "-v", "error", "-select_streams", "a:0",
                             "-show_streams", "-show_format", "-of", "json", str(source.resolve())],
                            capture_output=True, text=True, check=True, timeout=60)
    data = json.loads(result.stdout)
    if not data.get("streams"):
        raise RuntimeError("No audio stream")
    return data

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["probe", "inspect"])
    parser.add_argument("--input", type=Path)
    args = parser.parse_args()
    if args.command == "inspect" and args.input is None:
        parser.error("--input required")
    print(json.dumps(probe() if args.command == "probe" else inspect_audio(args.input), indent=2))

if __name__ == "__main__":
    main()
