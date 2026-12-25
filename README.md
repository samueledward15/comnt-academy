# Comnt Academy · كومنت أكاديمي — Hub

The home of all Comnt interactive apps: one place to find lessons, labs and games.
Arabic first (RTL) with an English toggle. Static PWA — no build step.

## Add a new app
Add one item to `data/catalog.json` (`status: "live"` + `url`). That's it.
Each item has `access: "free"` — ready for paid content later.

## Files
- `index.html` shell · `css/hub.css` Comnt tokens + components · `js/app.js` router, views, i18n · `js/art.js` card illustrations · `js/brand.js` brand scenes and icons, generated: run `python3 src/hub.py <this folder>` in the `brand-site` branch
- `data/catalog.json` the catalog · `data/khamseena.json` daily "tea in a khamseena" facts
- `sw.js` offline cache · `manifest.webmanifest` install as an app
- My shelf: favourites + recently opened, stored on the device, with export/import (for phone changes or a domain move)
