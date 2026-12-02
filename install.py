"""Install the reviewed Ork Meter for Kiro wheel into an isolated environment."""
import argparse
import hashlib
import json
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile
from urllib.request import urlopen
import venv

BASE="https://orkmeter.com/releases/kiro/"
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--venv",type=Path,default=Path.home()/".local/share/ork-meter-kiro/venv")
    args=parser.parse_args()
    if sys.version_info<(3,11):
        sys.exit("Python 3.11 or later is required")
    pin=Path(__file__).with_name("release.json")
    if not pin.is_file():
        sys.exit("The first production release is awaiting a reviewed runtime pin.")
    info=json.loads(pin.read_text())
    version=info["version"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+",version):
        sys.exit("Invalid version")
    wheel=f"ork_meter_kiro-{version}-py3-none-any.whl"
    if wheel!=info["wheel"] or info["base"]!=BASE:
        sys.exit("Invalid release pointer")
    with tempfile.TemporaryDirectory() as d:
        with urlopen(BASE+version+"/"+wheel,timeout=60) as response:
            body=response.read()
        if hashlib.sha256(body).hexdigest()!=info["sha256"]:
            sys.exit("Wheel SHA-256 mismatch")
        target=Path(d)/wheel
        target.write_bytes(body)
        venv.EnvBuilder(with_pip=True).create(args.venv)
        bindir=args.venv/("Scripts" if os.name=="nt" else "bin")
        subprocess.run([bindir/("python.exe" if os.name=="nt" else "python"),"-m","pip","install",target],check=True)
        print(f"Installed {version}. Run {bindir/'ork-kiro'} install --help")
if __name__=="__main__":
    main()
