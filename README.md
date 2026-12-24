# Comnt brand guidelines

The site at https://brand.comnt.samueledward.com. Arabic at `/`, English at `/en/`.

- `src/build.py` holds all text and page content. Run `python3 src/build.py` to rebuild `public/`.
- `src/stage2.py` holds Dr. Mint, illustration, icons, leaf and motion pages plus the home page. `src/art.py` draws the scenes.
- `src/icons.json` is exported from `comnt-icons.js` in the apps; `src/mint-source/` holds the approved Dr. Mint files.
- Motion: `html[data-motion]` follows the device and the reader can override it. Animated files exist as `face/` (follows device), `live/` (always moves) and `still/`.
- `src/logos.py` draws every logo file from one set of paths (needs `rsvg-convert`).
- `public/assets/site.css` and `site.js` are edited by hand.
- `public/downloads/` is generated: tokens, palette and the logo pack.

Rules: no emoji or typed symbols, no gradients or shadows, text on mint is always navy, and salmon stays a tiny accent (never a cover or panel).
