"""Build the Camera & Lens Finder embed for Wix.

python3 make.py            -> "Camera Lens Finder (hosted).html": small file that loads
                              prices.json and the pictures from this repo via jsDelivr
python3 make.py --inline   -> "Camera Lens Finder.html": everything built in (no internet needed)
"""
import base64, glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://cdn.jsdelivr.net/gh/Dspoonage/spooner-tools@main/camera-lens-finder/"

src = open(os.path.join(HERE, "source.html"), encoding="utf-8").read()
prices = json.load(open(os.path.join(HERE, "prices.json"), encoding="utf-8"))


def build(out, base, inline):
    inl = {}
    if inline:
        for p in sorted(glob.glob(os.path.join(HERE, "**", "*.webp"), recursive=True)):
            k = os.path.relpath(p, HERE).replace(os.sep, "/")
            inl[k] = "data:image/webp;base64," + base64.b64encode(open(p, "rb").read()).decode()
    s = (src.replace('/*BASE*/""', json.dumps(base))
            .replace("/*INLINE*/{}", json.dumps(inl, separators=(",", ":")))
            .replace("/*PRICES*/null", json.dumps(prices, separators=(",", ":"))))
    open(out, "w", encoding="utf-8").write(s)
    print(out, len(s) // 1024, "KB")


if __name__ == "__main__":
    if "--inline" in sys.argv:
        build(os.path.join(HERE, "Camera Lens Finder.html"), "", True)
    else:
        build(os.path.join(HERE, "Camera Lens Finder (hosted).html"), BASE, False)
