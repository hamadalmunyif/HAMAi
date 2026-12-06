import importlib.util, json, shutil, platform
def present(name):
    return importlib.util.find_spec(name) is not None
print(json.dumps({"platform":platform.platform(),"python":platform.python_version(),"ffmpeg":bool(shutil.which("ffmpeg")),"gpu_tool":bool(shutil.which("nvidia-smi")),"libraries":{n:present(n) for n in ["torch","onnxruntime","demucs","basic_pitch","audio_separator"]}},indent=2))
