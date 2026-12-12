/* Service worker — Cameroun BTP Ongono
   Stratégies : pages en réseau d'abord, ressources statiques en cache.
   Aucune soumission de formulaire hors ligne n'est simulée. */
const VERSION = "btp-ongono-v5";
const STATIC_CACHE = "static-" + VERSION;
const MEDIA_CACHE = "media-" + VERSION;
const PAGE_CACHE = "pages-" + VERSION;
const OFFLINE_URL = "/hors-ligne";

const PRECACHE = [
  "/static/css/style.css",
  "/static/js/app.js",
  "/static/manifest.webmanifest",
  "/static/icons/favicon.svg",
  "/static/icons/icon-192.png",
  "/static/icons/icon-512.png",
  "/static/img/hero-blueprint.svg",
  "/hors-ligne",
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(STATIC_CACHE)
      .then((cache) => cache.addAll(PRECACHE))
      .then(() => self.skipWaiting())
      .catch(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  const keep = [STATIC_CACHE, MEDIA_CACHE, PAGE_CACHE];
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys.filter((key) => keep.indexOf(key) === -1).map((key) => caches.delete(key))
        )
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET") return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.startsWith("/admin") || url.pathname === "/sante") return;
  if (url.pathname === "/robots.txt" || url.pathname === "/sitemap.xml") return;

  // Pages : réseau d'abord, cache de secours, puis page hors ligne.
  if (request.mode === "navigate") {
    event.respondWith(
      fetch(request)
        .then((response) => {
          const copy = response.clone();
          caches.open(PAGE_CACHE).then((cache) => cache.put(request, copy));
          return response;
        })
        .catch(() =>
          caches
            .match(request)
            .then((cached) => cached || caches.match(OFFLINE_URL))
        )
    );
    return;
  }

  // Images et ressources statiques : cache d'abord, mise à jour en arrière-plan.
  if (url.pathname.startsWith("/static/") || url.pathname.startsWith("/media/")) {
    const cacheName = url.pathname.startsWith("/media/") ? MEDIA_CACHE : STATIC_CACHE;
    event.respondWith(
      caches.open(cacheName).then((cache) =>
        cache.match(request).then((cached) => {
          const network = fetch(request)
            .then((response) => {
              if (response && response.status === 200) cache.put(request, response.clone());
              return response;
            })
            .catch(() => cached);
          return cached || network;
        })
      )
    );
  }
});
