# Monthly price and link check

The Drone Finder on the Spooner Photography Wix site reads `prices.json` from this folder
(through jsDelivr), so editing that file updates the live tool. No change to Wix is needed.

## What to check each month

For every drone in `prices.json` (`drones`), and every kit in its `kits` list:

1. Open `https://www.cliftoncameras.co.uk/` + the kit's `u` (URL path).
2. If the page loads and is the same product, set `p` to the current price shown (new, not used).
3. If a kit is gone, remove it. If a drone is discontinued or out of stock with no date, look for its
   replacement on Clifton Cameras (search: `https://www.cliftoncameras.co.uk/Clifton-Cameras-%7C-Products/?url=1&q=<words>`
   or the drone list `https://www.cliftoncameras.co.uk/all-brands-of-drone-aircrafts`) and swap it in, or remove the drone.
4. Notable new camera drones Clifton sells new may be added. A new entry needs every field the others have:
   - `img`: the picture type, one of `palm`, `guarded`, `mini`, `mid`, `flagship`, `fpv`, `threesixty`
   - `weight` (grams), `sensor`, `mp`, `video`, `flight` (minutes per battery), `cls` (class mark, e.g. `UK0`, `C1`)
   - `q`: image-quality score, roughly 0.5 (1/2-inch) / 1.8 (1/1.3-inch) / 3 (1-inch) / 4+ (Four Thirds)
   - `obs`: obstacle sensing 0 none, 1 forward only, 2 all-round, 3 all-round + LiDAR; `obsTxt` describes it
   - `noCtl`, `zoom`, `guards`, `fpv`, `fpvOk`, `s360` flags (1 or leave out), `ctl` (how it's flown)
   - `pros`, `cons`: one short sentence each, in plain British English
   - kits: `n` (name), `p` (price), `u` (URL path); add `"part":1` to a kit that can't fly on its own
     (for example drone-only FPV kits that need goggles)
   Check specs against the maker's own page.
5. Set `checked` to today's date (YYYY-MM-DD).

Rules:
- Only list products Clifton Cameras sells new. Store `u` as the path after `cliftoncameras.co.uk/`.
- Never add voucher codes (Clifton's affiliate terms forbid it).
- Do not change the affiliate link; it lives in `source.html` (`AFF`).
- Validate the JSON before committing (`python3 -c "import json;json.load(open('prices.json'))"`).

After committing to `main`, purge the CDN copy so visitors see it the same day:
`https://purge.jsdelivr.net/gh/Dspoonage/spooner-tools@main/drone-finder/prices.json`
(otherwise jsDelivr refreshes it within about 12 hours).

## UK rules

The "UK rules check" tab summarises the CAA rules in force from 1 January 2026 (Flyer ID from 100g,
Operator ID for camera drones from 100g, A1/A2/A3 by class mark, EU C-class marks accepted until
31 December 2027). If the CAA changes these, update `rulesFor()` and the text in `source.html`,
rebuild with `make.py` and give the new file a new version number.
