"""Generate a pin only after the production origin serves the matching wheel."""
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen
version=sys.argv[1]
if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+",version):
    sys.exit("Expected a semantic version")
base="https://orkmeter.com/releases/kiro/"
def fetch(name):
    with urlopen(base+version+"/"+name,timeout=60) as r:
        return r.read()
manifest=json.loads(fetch("manifest.json"))
wheel=f"ork_meter_kiro-{version}-py3-none-any.whl"
digest=hashlib.sha256(fetch(wheel)).hexdigest()
if (manifest["plugin"],manifest["plugin_version"],manifest["wheel"],manifest["assets"][wheel])!=("ork-meter-kiro",version,wheel,digest):
    sys.exit("Manifest mismatch")
pin=Path("release.json")
if pin.exists() and tuple(map(int,json.loads(pin.read_text())["version"].split(".")))>=tuple(map(int,version.split("."))):
    sys.exit("A new release must advance the pinned version")
pin.write_text(json.dumps(dict(version=version,wheel=wheel,sha256=digest,base=base),indent=2)+"\n")
