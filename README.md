# Spooner Photography tools

Files for the free photography tools on the Spooner Photography website (embedded in Wix with Embed HTML).

## camera-lens-finder

The Camera & Lens Finder: sensor-size and lens recommendations, a field-of-view comparer and a focal length guide.

- `prices.json` - example cameras and lenses with Clifton Cameras prices and product links. Updated monthly; see `UPDATING.md`.
- `*.webp` - pictures used by the tool (made with ChatGPT image generation).
- `source.html` - the tool's source. `make.py` builds the Wix embed from it.

The Wix embed loads these files from
`https://cdn.jsdelivr.net/gh/Dspoonage/spooner-tools@main/camera-lens-finder/`, so this repository must stay public.

Links to Clifton Cameras are affiliate links (Awin).

## drone-finder

The Drone Finder: camera drone recommendations, a side-by-side drone comparer and a UK drone rules check.

- `prices.json` - the drones, their specs and Clifton Cameras kit prices and product links. Updated monthly; see `UPDATING.md`.
- `drones/*.webp`, `subjects/*.webp` - pictures used by the tool (made with ChatGPT image generation).
- `source.html` - the tool's source. `make.py` builds the Wix embed from it.

The Wix embed loads these files from
`https://cdn.jsdelivr.net/gh/Dspoonage/spooner-tools@main/drone-finder/`. Links to Clifton Cameras are affiliate links (Awin).

## birding-guide

The British Birding Guide: 113 British birds with watercolour illustrations (made with ChatGPT image generation),
ID notes, photography tips, a quiz, a personal tick list, and a map of recent UK sightings.

- `birds.json` - the birds (names, habitats, UK conservation status, photo notes).
- `birds/*.webp` - illustrations.
- `sightings.json` - recent UK sightings from eBird.org, refreshed every 6 hours by
  `.github/workflows/birding-sightings.yml` (needs the `EBIRD_API_KEY` repository secret). See `UPDATING.md`.
- `source.html` - the tool's source. `make.py` builds the Wix embed from it.

## shutterfell

Shutterfell: a browser-based photography simulator around Mill Island (landscapes, wildlife, macro and a studio).

- `Shutterfell vN (Wix embed).html` - the small snippet to paste into Wix (Embed Code > Embed HTML).
- `vN/` - the code and styles for each version. Older versions keep working at their own address.
- `assets/` - pictures, models and sounds shared by all versions. File names change when their contents do.
  Pictures were made with ChatGPT image generation.

The Wix embed loads these files from
`https://cdn.jsdelivr.net/gh/Dspoonage/spooner-tools@main/shutterfell/`, so this repository must stay public.
