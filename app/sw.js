/* MaiCity service worker — offline shell (docs/MOBILE.md, docs/FREE.md).
   Cache-first for the app shell and brand assets; network-first with
   runtime caching for everything else same-origin. Bump CACHE on shell changes. */
var CACHE = "maicity-shell-v1";
var ASSETS = [
  "./index.html",
  "./manifest.webmanifest",
  "../assets/favicon_io/favicon.ico",
  "../assets/favicon_io/favicon-16x16.png",
  "../assets/favicon_io/favicon-32x32.png",
  "../assets/favicon_io/apple-touch-icon.png",
  "../assets/favicon_io/android-chrome-192x192.png",
  "../assets/favicon_io/android-chrome-512x512.png",
  "../assets/milimo_logo.png"
];

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(ASSETS); }).then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (k) { return k !== CACHE ? caches.delete(k) : null; }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== self.location.origin) return;
  e.respondWith(
    caches.match(req).then(function (hit) {
      if (hit) return hit;
      return fetch(req).then(function (res) {
        if (res.ok) {
          var copy = res.clone();
          caches.open(CACHE).then(function (c) { c.put(req, copy); });
        }
        return res;
      }).catch(function () {
        if (req.mode === "navigate") return caches.match("./index.html");
      });
    })
  );
});
