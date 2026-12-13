/* Service worker — Cameroun BTP Ongono
   Stratégies : pages en réseau d'abord, ressources statiques en cache.
   Aucune soumission de formulaire hors ligne n'est simulée.

   Le worker est publié à la racine du site (/sw.js en Flask, /sw.js dans le
   sous-dossier GitHub Pages). Toutes les URL sont donc calculées à partir de
   sa portée réelle pour fonctionner aussi bien à la racine qu'à un sous-chemin.
*/
const VERSION = "btp-ongono-v7";
const STATIC_CACHE = "static-" + VERSION;
const MEDIA_CACHE = "media-" + VERSION;
const PAGE_CACHE = "pages-" + VERSION;

const SCOPE = self.registration.scope; // ex. https://exemple.tld/btp_ongono/
const OFFLINE_URL = new URL("hors-ligne/", SCOPE).href;
const BASE_PATH = new URL(SCOPE).pathname;

const PRECACHE = [
  new URL("static/css/style.css", SCOPE).href,
  new URL("static/js/app.js", SCOPE).href,
  new URL("static/manifest.webmanifest", SCOPE).href,
  new URL("static/icons/favicon.svg", SCOPE).href,
  new URL("static/icons/icon-192.png", SCOPE).href,
  new URL("static/icons/icon-512.png", SCOPE).href,
  new URL("static/img/hero-blueprint.svg", SCOPE).href,
  OFFLINE_URL,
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
  if (!url.pathname.startsWith(BASE_PATH)) return;

  const relativePath = url.pathname.slice(BASE_PATH.length);
  if (relativePath.startsWith("admin") || relativePath === "sante") return;
  if (relativePath === "robots.txt" || relativePath === "sitemap.xml") return;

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
  if (relativePath.startsWith("static/") || relativePath.startsWith("media/")) {
    const cacheName = relativePath.startsWith("media/") ? MEDIA_CACHE : STATIC_CACHE;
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
