// Match the Block's service worker: plays offline after the first visit.
//
// The site's other apps share this origin, so this worker only ever touches caches named
// "matchtheblock-play-..." and only answers requests inside /match-the-block/play/ (its scope). GitHub Pages
// sends max-age=600, so files are fetched with cache: "reload" when a new build is cached.
//
// precache.js is written by the build: it sets BUILD (changes every release) and FILES (every
// file of the build, relative to this folder).
importScripts("precache.js");

const PREFIX = "matchtheblock-play-";
const CACHE = PREFIX + "v" + self.BUILD;
// Compose's own resource cache, renamed by index.html; Compose clears it itself
const COMPOSE_CACHE = PREFIX + "compose-resources";

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE).then((cache) =>
      cache.addAll(self.FILES.map((file) => new Request(file, { cache: "reload" })))
    )
  );
  // No skipWaiting here: a page that's open keeps the build it started with, which may still
  // load resources lazily. The page offers to switch (see index.html), or the new build takes
  // over once every Match the Block window has closed.
});

self.addEventListener("message", (event) => {
  if (event.data === "SKIP_WAITING") self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((names) =>
      Promise.all(
        names
          .filter((name) => name.startsWith(PREFIX) && name !== CACHE && name !== COMPOSE_CACHE)
          .map((name) => caches.delete(name))
      )
    )
  );
});

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  // Only this app's own files; everything else goes to the network untouched
  if (url.origin !== self.location.origin || !url.pathname.startsWith(new URL("./", self.location).pathname)) return;

  if (request.mode === "navigate") {
    // The app is one page: serve it from the cache so it opens offline
    event.respondWith(
      caches.match("index.html", { cacheName: CACHE }).then((page) => page || fetch(request))
    );
    return;
  }
  event.respondWith(
    caches.match(request, { cacheName: CACHE, ignoreSearch: true }).then((hit) => hit || fetch(request))
  );
});
