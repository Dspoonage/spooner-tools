# Monthly price and link check

The Camera & Lens Finder on the Spooner Photography Wix site reads `prices.json` from this folder
(through jsDelivr), so editing that file updates the live tool. No change to Wix is needed.

## What to check each month

For every entry in `prices.json` (`bodies` and `lenses`):

1. Open `https://www.cliftoncameras.co.uk/` + the entry's `url`.
2. If the page loads and is the same product, set `price` to the current price shown (new, not used).
3. If the page is gone or the product is discontinued, find its replacement on Clifton Cameras
   (search: `https://www.cliftoncameras.co.uk/Clifton-Cameras-%7C-Products/?url=1&q=<words>`),
   and update `model`, `url` and `price`, or remove the entry.
4. Keep at least 3 bodies for each `fmt` (`1in`, `mft`, `apsc`, `ff`, `mf` can have 2) and from
   different brands where possible. Notable new models may be added in the same format.
   Lens `type` values: `uwz`, `std`, `trav`, `tele`, `stele`, `p50`, `p85`, `p35`, `astro`, `macro`, `vlog`;
   `fmt` lists the sensor formats the example suits (`ff`, `apsc`, `mft`).
5. Set `checked` to today's date (YYYY-MM-DD).

Rules:
- Only list products Clifton Cameras sells new. Store `url` as the path after `cliftoncameras.co.uk/`.
- Never add voucher codes (Clifton's affiliate terms forbid it).
- Do not change the affiliate link; it lives in `source.html` (`AFF`).
- Validate the JSON before committing (`python3 -c "import json;json.load(open('prices.json'))"`).

After committing to `main`, purge the CDN copy so visitors see it the same day:
`https://purge.jsdelivr.net/gh/Dspoonage/spooner-tools@main/camera-lens-finder/prices.json`
(otherwise jsDelivr refreshes it within about 12 hours).
