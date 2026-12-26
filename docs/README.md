# Project website (GitHub Pages)

Hand-built static site served from this `docs/` folder — no framework, no build step to serve.

## Preview locally
```bash
cd docs
python3 -m http.server 8000
# open http://localhost:8000/
```

## Regenerate the device explorer
The device cards and the `Dataset` structured data are generated from the single source of
truth, [`../devices/compatibility.json`](../devices/compatibility.json). After the dataset
changes, run:
```bash
cd docs
python3 build.py
```
This rewrites only the content between the marker comments in `index.html`.

## Publishing
GitHub Pages → Settings → Pages → Source: *Deploy from a branch* → branch `master`, folder `/docs`.
The social-preview card lives at `assets/social-preview.png` (set separately under Settings → Social preview).
