# Ork Meter for Kiro

Public runtime installer for Kiro CLI V3 and the Kiro workspace agent. The first production runtime pin is pending release review. After the pin lands, clone this repository and run `python3 install.py` (Windows: `py -3.11 install.py`). The installer checks the wheel against the SHA-256 digest in `release.json` and installs it in a dedicated virtual environment.

The private build produces an attested Python wheel and Kiro Power bundle. The release operator delivers immutable, versioned assets under `https://orkmeter.com/releases/kiro/`. This repository’s sync workflow reads back the manifest and wheel, checks their digests, and opens a pull request for the new pin.

The workspace plugin requires Rust MCP and Bacon MCP. The installed `ork-kiro install --help` describes how to select their paths. The default agent exposes their full catalogs with standard Ork Meter reductions. Pass `--focused` to install the test-and-diagnostics profile.
