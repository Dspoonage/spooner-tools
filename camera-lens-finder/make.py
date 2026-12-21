"""Build the Camera & Lens Finder embed for Wix.

python3 make.py            -> "Camera Lens Finder v2 (hosted).html": small file that loads
                              prices.json and the pictures from this repo via jsDelivr
python3 make.py --inline   -> "Camera Lens Finder v2.html": everything built in (no internet needed)
"""
import base64, glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
import subprocess
REPO = "Dspoonage/spooner-tools"
BASE = "https://cdn.jsdelivr.net/gh/%s@main/camera-lens-finder/" % REPO
RAW = "https://raw.githubusercontent.com/%s/main/camera-lens-finder/" % REPO
# pictures are pinned to the last commit that changed them (commit them before building)
IMG_SHA = subprocess.run(["git", "log", "-1", "--format=%H", "--", "."], cwd=os.path.dirname(os.path.abspath(__file__)),
                         capture_output=True, text=True).stdout.strip()
IMG_BASE = "https://cdn.jsdelivr.net/gh/%s@%s/camera-lens-finder/" % (REPO, IMG_SHA) if IMG_SHA else BASE

src = open(os.path.join(HERE, "source.html"), encoding="utf-8").read()
prices = json.load(open(os.path.join(HERE, "prices.json"), encoding="utf-8"))


def build(out, base, inline, img_base="", raw=""):
    inl = {}
    if inline:
        for p in sorted(glob.glob(os.path.join(HERE, "**", "*.webp"), recursive=True)):
            k = os.path.relpath(p, HERE).replace(os.sep, "/")
            inl[k] = "data:image/webp;base64," + base64.b64encode(open(p, "rb").read()).decode()
    s = (src.replace('/*BASE*/""', json.dumps(base))
            .replace('/*IMGBASE*/""', json.dumps(img_base))
            .replace('/*RAW*/""', json.dumps(raw))
            .replace("/*INLINE*/{}", json.dumps(inl, separators=(",", ":")))
            .replace("/*PRICES*/null", json.dumps(prices, separators=(",", ":"))))
    open(out, "w", encoding="utf-8").write(s)
    print(out, len(s) // 1024, "KB")


if __name__ == "__main__":
    if "--inline" in sys.argv:
        build(os.path.join(HERE, "Camera Lens Finder v2.html"), "", True)
    else:
        build(os.path.join(HERE, "Camera Lens Finder v2 (hosted).html"), BASE, False, IMG_BASE, RAW)
