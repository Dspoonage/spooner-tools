"""Build the British Birding Guide embed for Wix.

python3 make.py   -> "British Birding Guide v1 (hosted).html": paste into a Wix Embed HTML element.
                     Bird data is built in; pictures load from this repo via jsDelivr (pinned to the
                     last commit that changed them), and sightings.json loads from GitHub so the
                     6-hourly eBird updates show without rebuilding.

Commit the pictures before building so the pinned picture address exists.
"""
import json, os, subprocess

VERSION = "v10"
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "Dspoonage/spooner-tools"
SHA = subprocess.run(["git", "log", "-1", "--format=%H", "--", "birds"], cwd=HERE,
                     capture_output=True, text=True).stdout.strip() or "main"
IMG_BASE = "https://raw.githubusercontent.com/%s/main/birding-guide/" % REPO
SIGHTINGS = "https://raw.githubusercontent.com/%s/main/birding-guide/sightings.json" % REPO

src = open(os.path.join(HERE, "source.html"), encoding="utf-8").read()
birds = json.load(open(os.path.join(HERE, "birds.json"), encoding="utf-8"))

out = (src.replace('/*IMGBASE*/""', json.dumps(IMG_BASE))
          .replace('/*SIGHTINGS*/"sightings.json"', json.dumps(SIGHTINGS))
          .replace("/*BIRDS*/null", json.dumps(birds, ensure_ascii=False, separators=(",", ":"))))
for marker in ("/*IMGBASE*/", "/*SIGHTINGS*/", "/*BIRDS*/"):
    assert marker not in out, marker + " was not replaced"
name = "British Birding Guide %s (hosted).html" % VERSION
open(os.path.join(HERE, name), "w", encoding="utf-8").write(out)
print(name, len(out) // 1024, "KB, pictures from", IMG_BASE)
