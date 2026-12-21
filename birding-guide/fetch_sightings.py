"""Fetch recent UK sightings from eBird for every bird in birds.json.

Run by the GitHub Actions workflow .github/workflows/birding-sightings.yml every 6 hours.
Needs the eBird API key in the environment variable EBIRD_API_KEY (a repository secret).
Writes sightings.json, which the Birding Guide page loads.

Sightings data: eBird.org (Cornell Lab of Ornithology). Non-commercial use; credit eBird wherever shown.
"""
import json, os, sys, time, urllib.parse, urllib.request, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = os.environ.get("EBIRD_API_KEY", "").strip()
REGION = "GB"          # eBird region code for the United Kingdom
DAYS = 14              # how far back to look (eBird allows 1-30)
MAX_PER_BIRD = 80      # map pins kept per bird
API = "https://api.ebird.org/v2/"


def get(path, params=None):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, headers={"X-eBirdApiToken": KEY, "User-Agent": "SpoonerPhotographyBirdingGuide/1.0"})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # network blip or rate limit: wait and retry
            if attempt == 1:
                raise
            print("  retry after error:", e)
            time.sleep(5 * (attempt + 1))


def main():
    if not KEY:
        sys.exit("EBIRD_API_KEY is not set")
    birds = json.load(open(os.path.join(HERE, "birds.json"), encoding="utf-8"))["birds"]

    # eBird species codes, cached in ebird-codes.json (looked up once from the eBird taxonomy)
    codes_path = os.path.join(HERE, "ebird-codes.json")
    codes = json.load(open(codes_path, encoding="utf-8")) if os.path.exists(codes_path) else {}
    need = [b for b in birds if not (b.get("ebird") or codes.get(b["id"]))]
    if need:
        print("Looking up eBird codes for", len(need), "birds")
        tax = get("ref/taxonomy/ebird", {"fmt": "json", "cat": "species"})
        by_sci = {t["sciName"].lower(): t["speciesCode"] for t in tax}
        for b in need:
            sci = " ".join(b["sci"].split()[:2]).lower()   # species level, e.g. Motacilla alba
            if sci in by_sci:
                codes[b["id"]] = by_sci[sci]
            else:
                print("  NO eBird code for", b["id"], b["sci"], "- add an \"ebird\" field to birds.json")
        json.dump(codes, open(codes_path, "w", encoding="utf-8"), indent=1, sort_keys=True)

    out = {"updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
           "days": DAYS, "region": REGION,
           "source": "eBird.org (Cornell Lab of Ornithology)", "birds": {}}
    for b in birds:
        code = b.get("ebird") or codes.get(b["id"])
        if not code:
            continue
        try:
            obs = get("data/obs/%s/recent/%s" % (REGION, code), {"back": DAYS, "maxResults": 300})
        except Exception as e:
            print("  failed", b["id"], e)
            continue
        obs.sort(key=lambda o: o.get("obsDt", ""), reverse=True)
        pins = []
        for o in obs[:MAX_PER_BIRD]:
            if "lat" not in o or "lng" not in o:
                continue
            pins.append([round(o["lat"], 3), round(o["lng"], 3), o.get("obsDt", "")[:16],
                         o.get("howMany"), (o.get("locName") or "")[:60]])
        out["birds"][b["id"]] = {"code": code, "n": len(obs), "obs": pins}
        print("%-26s %4d sightings" % (b["id"], len(obs)))
        time.sleep(0.4)   # be gentle with eBird's servers

    json.dump(out, open(os.path.join(HERE, "sightings.json"), "w", encoding="utf-8"),
              ensure_ascii=False, separators=(",", ":"))
    print("Wrote sightings.json for", len(out["birds"]), "birds")


if __name__ == "__main__":
    main()
