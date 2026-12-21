"""Add a section of birds: python3 add_section.py new-birds-sN.json <staged png folder>"""
import json, os, sys
from PIL import Image, ImageFilter, ImageDraw
new = json.load(open(sys.argv[1], encoding="utf-8")); src = sys.argv[2]
d = json.load(open("birds.json", encoding="utf-8"))
have = {b["id"] for b in d["birds"]}
def soft(size, f=0.07):
    m = Image.new("L", (size, size), 0); e = int(size * f)
    ImageDraw.Draw(m).rectangle([e, e, size - e, size - e], fill=255)
    return m.filter(ImageFilter.GaussianBlur(e / 2))
masks = {600: soft(600), 240: soft(240)}
added = []
for b in new:
    p = os.path.join(src, b["id"] + ".png")
    if not os.path.exists(p): print("MISSING image", b["id"]); continue
    im = Image.open(p).convert("RGB")
    for sz, suf, q in [(600, "", 80), (240, "-sm", 78)]:
        r = im.resize((sz, sz), Image.LANCZOS)
        Image.composite(r, Image.new("RGB", (sz, sz), (247, 239, 228)), masks[sz]).save("birds/%s%s.webp" % (b["id"], suf), "WEBP", quality=q, method=6)
    if b["id"] not in have: d["birds"].append(b); added.append(b["id"])
d["birds"].sort(key=lambda x: x["name"])
json.dump(d, open("birds.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("added", len(added), "-> total", len(d["birds"]))
