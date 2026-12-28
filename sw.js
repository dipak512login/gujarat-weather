// Gujarat Havaman service worker: makes the site installable and shows the last
// forecast when the network is weak or offline. Fresh data always comes first.
const V = 'gh-v6';
const SHELL = ['/', '/index.html', '/manifest.webmanifest', '/icons/icon-192.png', '/icons/logo-96.png', '/geo/gujarat-districts.json'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  const same = u.origin === location.origin;
  // Fonts and map library from CDNs: cache first, they never change.
  if (!same) {
    if (/fonts\.(googleapis|gstatic)\.com|cdnjs\.cloudflare\.com/.test(u.host)) {
      e.respondWith(caches.match(r).then(hit => hit || fetch(r).then(res => {
        const copy = res.clone(); caches.open(V).then(c => c.put(r, copy)); return res;
      })));
    }
    return;
  }
  // The page script has its content hash in its name (/js/app-<hash>.js): it never changes, so cache first.
  if (/^\/js\/app-[0-9a-f]+\.js$/.test(u.pathname)) {
    e.respondWith(caches.match(r).then(hit => hit || fetch(r).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(V).then(c => c.put(r, copy)); }
      return res;
    })));
    return;
  }
  // Our own pages and data: network first, saved copy when offline.
  // Pages are always checked with the server (cheap ETag check), so a new version shows at once.
  const nav = r.mode === 'navigate';
  const get = nav ? fetch(u.href, { cache: 'no-cache', credentials: 'same-origin' })
    .then(res => res.redirected ? Response.redirect(res.url, 302) : res) : fetch(r);
  e.respondWith(get.then(res => {
    if (res.ok) { const copy = res.clone(); caches.open(V).then(c => c.put(u.origin + u.pathname, copy)); }
    return res;
  }).catch(() => caches.match(u.origin + u.pathname).then(hit => hit ||
    (r.mode === 'navigate' ? caches.match('/') : Response.error()))));
});
