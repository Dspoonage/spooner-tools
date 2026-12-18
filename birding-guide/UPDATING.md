# British Birding Guide – how it updates

## Sightings (automatic)

`.github/workflows/birding-sightings.yml` runs every 6 hours (and on demand from the
**Actions** tab → *Birding guide - update eBird sightings* → *Run workflow*).
It runs `fetch_sightings.py`, which asks eBird for recent UK (region `GB`) reports of every bird in
`birds.json` from the last 14 days and saves them to `sightings.json`. The page reads that file from
`raw.githubusercontent.com`, so new sightings appear without touching Wix.

- The eBird key lives in the repository secret **`EBIRD_API_KEY`** (Settings → Secrets and variables → Actions).
  Never put the key in any file in this repository; the repository is public.
- eBird species codes are looked up once and cached in `ebird-codes.json`. If the log says
  `NO eBird code for …`, add `"ebird": "<code>"` to that bird in `birds.json`
  (find the code in the address of the species page on ebird.org, e.g. `ebird.org/species/eurrob1`).
- eBird terms: non-commercial use only, credit eBird.org wherever the data is shown (the page footer and
  every map note do), don't share the key, and keep requests light (about 115 requests every 6 hours).
  Keep affiliate links and adverts off the page that shows this guide.

## UK distribution map

The *UK distribution* layer comes straight from the NBN Atlas map service in the visitor's browser
(no key). NBN Atlas records are also licensed for non-commercial use.

## Adding or changing a bird

1. Add an entry to `birds.json` (copy an existing one). `id` is the picture's file name.
   `status` is the UK Birds of Conservation Concern list: `Red`, `Amber`, `Green` or `Not assessed` (introduced species).
   `season`: `resident`, `summer` or `winter`. `habitats` from: garden, town, woodland, farmland, wetland, coast, upland.
2. Make the illustration with ChatGPT image generation in the same style:
   *Classic British field-guide watercolour illustration. One bird in side profile, perched or standing naturally,
   anatomically accurate plumage, fine pen detail with soft watercolour washes. Plain warm off-white paper background
   (#f7f3ea) with a faint wash shadow beneath the bird, no text, no border, no frame. Bird centred, filling about 70% of the frame.*
3. Save it as `birds/<id>.webp` (600×600) and `birds/<id>-sm.webp` (240×240).
4. Commit, then run `python3 make.py`, bump `VERSION` in `make.py` if you want a new file name, commit the new
   `British Birding Guide vN (hosted).html` and paste it into the Wix Embed HTML element.

When BoCC6 is published, update the `status` values in `birds.json` and rebuild.
