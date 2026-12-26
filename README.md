# Comnt brand guidelines

The site at https://brand.comnt.samueledward.com. Arabic at `/`, English at `/en/`.

- `src/build.py` holds all text and page content. Run `python3 src/build.py && python3 src/lib/packs.py && python3 src/build.py` (the second build writes the file sizes) to rebuild `public/`.
- `src/stage2.py` holds Dr. Mint, illustration, icons, leaf and motion pages plus the home page. `src/art.py` draws the scenes.
- `src/stage3.py` holds social, video, print, app and subject pages. Every template is one SVG with live text; `site.js` re-wraps and exports it.
- `src/stage4.py` holds files, check, AI and log pages, plus `brand.md`, the AI skill and the version log (`LOG`). Add a line to `LOG` for every release; the site version comes from its first entry.
- `src/icons_draw.py` draws the 62 colored icons from scratch into `icons.json` (two flat tones, gloss, real paths; needs `skia-pathops` and `fonttools`). Change an icon there. `icons_color.py` and `icons.orig.json` are the older versions, kept for reference.
- `src/tour.py`, `public/assets/tour.css` and `tour.js` are the seven-stop tour at `/tour/`.
- `src/lib/packs.py` runs after the build and makes the template packs and PDFs with the page's own export code.
- `src/comnt-ui.css` is the app component file, copied to `/downloads/comnt-ui.css`.
- `src/drmint.py` draws all 12 faces and 7 poses of Dr. Mint from clean shapes into `src/mint-source/`. Change him there, never by tracing.
- `src/icons.json` holds the icon library, made by `icons_draw.py` (no salmon).
- `src/app_kit.py` copies icons, scenes and Dr. Mint (moving and still) into a lesson app; `src/hub.py` does the same for the hub.
- Motion: `html[data-motion]` follows the device and the reader can override it. Animated files exist as `face/` (follows device), `live/` (always moves) and `still/`.
- `src/logos.py` draws every logo file from one set of paths (needs `rsvg-convert`).
- `public/assets/site.css` and `site.js` are edited by hand.
- `public/downloads/` is generated: tokens, palette and the logo pack.

Rules: no emoji or typed symbols, no gradients or shadows, text on mint is always navy, never green on green (on mint use navy or paper), and salmon is for alerts only (never in icons, drawings, covers or panels).

- `src/stage5.py` + `public/assets/v2.css` + `v2.js`: the site's frame since 1.3 (top menu, covers, leaf-edge bands, footer) and the home page tour. It loads last and replaces `shell()`, `sec()` and `home()` from the older files; `/tour/` keeps its own frame.
