/* Decommissioned service worker. Any browser that still has the old caching
   worker installed will fetch this on its next update check; it unregisters
   itself and clears all caches, leaving the app fully service-worker-free. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    try {
      const keys = await caches.keys();
      await Promise.all(keys.map(k => caches.delete(k)));
    } catch (_) {}
    try { await self.registration.unregister(); } catch (_) {}
    const clients = await self.clients.matchAll({ type: 'window' });
    clients.forEach(c => { try { c.navigate(c.url); } catch (_) {} });
  })());
});
/* no fetch handler: requests go straight to the network */
