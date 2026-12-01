const CACHE_NAME = 'cs-helper-v20';

const STATIC_ASSETS = [
  './',
  './index.html',
  './app.css?v=20',
  './app.js?v=20',
  './books-shared.css?v=20',
  './app-manifest.yml',
  './app-manifest-ru.yml',
  './libs/js-yaml.min.js',
  './libs/marked.min.js',
  './manifest.json',
  './books/icd/diagnoses.json',
  './books/icd/procedures.json',
  './books_ru/icd/diagnoses.json',
  './books_ru/icd/procedures.json'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(async cache => {
      console.log(`[SW] Installing ${CACHE_NAME} and pre-caching core assets...`);
      for (const url of STATIC_ASSETS) {
        try {
          const resp = await fetch(new Request(url, { cache: 'no-cache' }));
          if (resp && resp.ok) await cache.put(url, resp);
        } catch (err) {
          console.warn(`[SW] Could not pre-cache: ${url}. Check if file exists on server.`);
        }
      }
    })
  );
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', event => {
  if (!event.request.url.startsWith('http')) return;
  if (event.request.method !== 'GET') return;

  const isSameOrigin = event.request.url.startsWith(self.location.origin);
  const netReq = (isSameOrigin && event.request.mode !== 'navigate')
    ? new Request(event.request.url, { cache: 'no-cache' })
    : event.request;

  // Network First Strategy (bypassing stale HTTP disk cache for same-origin updates)
  event.respondWith(
    fetch(netReq)
      .then(response => {
        if (response && response.status === 200) {
          const clone = response.clone();
          caches.open(CACHE_NAME).then(cache => cache.put(event.request, clone));
        }
        return response;
      })
      .catch(() => {
        return caches.match(event.request, { ignoreSearch: true }).then(cached => {
          if (cached) return cached;
          if (event.request.destination === 'document') {
            return caches.match('./index.html');
          }
        });
      })
  );
});
