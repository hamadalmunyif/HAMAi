import json, importlib.util, shutil
from pathlib import Path
catalog=json.loads(Path(__file__).with_name("catalog.json").read_text())
for engine in catalog["engines"]:
    module=engine.get("module")
    executable=engine.get("executable")
    detected=bool((module and importlib.util.find_spec(module)) or (executable and shutil.which(executable)))
    print(json.dumps({"id":engine["id"],"detected":detected,"ready":False,"reason":"requires runtime, model and license verification" if detected else "not detected or manual setup required"}))
