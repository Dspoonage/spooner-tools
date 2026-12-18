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
