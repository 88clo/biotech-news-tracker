/* Biotech News Tracker — service worker.
   Goal: the installed app always shows the latest build when online, and still
   opens when offline. Strategy: NETWORK-FIRST for the page (index.html) so a new
   deploy is picked up on the next launch; stale-while-revalidate for icons/manifest. */
const CACHE = 'biotrack-v1';
const CORE = ['./', './index.html', './manifest.webmanifest',
              './icon-192.png', './icon-512.png', './apple-touch-icon.png'];

self.addEventListener('install', e => {
  self.skipWaiting();                       // a new worker takes over without waiting
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE).catch(() => {})));
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)));
    await self.clients.claim();             // control open pages immediately
  })());
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  let url;
  try { url = new URL(req.url); } catch (_) { return; }
  if (url.origin !== location.origin) return;          // only same-origin

  const isDoc = req.mode === 'navigate' ||
                (req.headers.get('accept') || '').includes('text/html');

  if (isDoc) {
    // network-first: fetch fresh, cache it, fall back to cache when offline
    e.respondWith((async () => {
      try {
        const net = await fetch(req, { cache: 'no-store' });
        const c = await caches.open(CACHE);
        c.put('./index.html', net.clone());
        return net;
      } catch (_) {
        return (await caches.match('./index.html')) ||
               (await caches.match(req)) || Response.error();
      }
    })());
    return;
  }

  // other same-origin assets: serve cached fast, refresh in the background
  e.respondWith((async () => {
    const cached = await caches.match(req);
    const fetching = fetch(req).then(net => {
      caches.open(CACHE).then(c => c.put(req, net.clone()));
      return net;
    }).catch(() => cached);
    return cached || fetching;
  })());
});
