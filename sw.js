// Comnt Hub service worker: network-first for the site (always fresh), cache-first for fonts; works offline.
const V = 'comnt-hub-v12';
const SHELL = ['./', 'index.html', 'css/hub.css', 'js/app.js', 'js/art.js', 'js/brand.js', 'manifest.webmanifest',
  'data/catalog.json', 'data/khamseena.json',
  'assets/logo/comnt-logo-animated.svg', 'assets/logo/comnt-logo-arabic-color.svg', 'assets/logo/comnt-logo-arabic-reverse.svg', 'assets/logo/comnt-logo-animated-reverse.svg',
  ...['live', 'still'].flatMap(m => ['wave', 'tea', 'think', 'explain'].map(p => `assets/mint/${m}/${p}.svg`)),
  'icons/favicon.svg', 'icons/icon-192.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  const isFont = /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if (u.origin !== location.origin && !isFont) return; // apps open on their own origins
  if (!isFont) {
    // same-origin: network-first, so every deploy shows up right away; cache is the offline fallback
    e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(V).then(x => x.put(e.request, c)); return r; })
      .catch(() => caches.match(e.request).then(r => r || caches.match('index.html'))));
    return;
  }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {
    if (res.ok || res.type === 'opaque') { const c = res.clone(); caches.open(V).then(x => x.put(e.request, c)); }
    return res;
  })));
});
