/* Portál školáka – offline cache. Při změně souborů zvyš číslo verze. */
const CACHE = "skolni-partak-v131";
const FILES = ["./", "./index.html", "./hra.html", "./auth.js", "./look.js", "./qrcode.js", "./fonts/PlaywriteCZ-400.woff2", "./fonts/PlaywriteCZ-300.woff2", "./fonts/Inter-latin.woff2", "./fonts/Inter-latinext.woff2", "./manifest.json", "./icon-192.png", "./icon-512.png", "./apple-touch-icon.png", "./icon-192-maskable.png", "./icon-512-maskable.png", "./favicon.svg", "./favicon-32.png",
  "./fonts/IBMPlexSans-Regular.woff2","./fonts/IBMPlexSans-Medium.woff2","./fonts/IBMPlexSans-SemiBold.woff2","./fonts/IBMPlexSans-Bold.woff2",
  "./fonts/IBMPlexMono-Medium.woff2","./fonts/IBMPlexMono-SemiBold.woff2","./fonts/TitanOne-latin.woff2","./fonts/TitanOne-latinext.woff2","./fonts/PlaywriteCZ-Regular.woff2",
  "./pet/pig/l1.webp","./pet/pig/l2.webp","./pet/pig/l3.webp","./pet/pig/l4.webp","./pet/pig/l5.webp","./pet/pig/l6.webp","./pet/pig/l7.webp","./pet/pig/l8.webp","./pet/hero/stand.webp","./pet/hero/run1.webp","./pet/hero/run2.webp","./pet/hero/jump.webp","./pet/cat/l1.webp","./pet/cat/l2.webp","./pet/cat/l3.webp","./pet/cat/l4.webp","./pet/cat/l5.webp","./pet/cat/l6.webp","./pet/cat/l7.webp","./pet/cat/l8.webp","./pet/cat/sad.webp","./pet/cat/eat.webp","./pet/cat/treat.webp","./pet/cat/love.webp","./pet/cat/dance.webp","./pet/cat/happy.webp","./pet/cat/squat.webp","./pet/cat/push.webp","./pet/cat/jump.webp","./pet/cat/hold.webp","./pet/cat/flamingo.webp","./pet/cat/weights.webp","./pet/cat/card.webp","./pet/cat/card-gold.webp","./pet/cat/card-rare.webp","./pet/hero/cat/stand.webp","./pet/hero/cat/run1.webp","./pet/hero/cat/run2.webp","./pet/hero/cat/jump.webp","./pet/dog/l1.webp","./pet/dog/l2.webp","./pet/dog/l3.webp","./pet/dog/l4.webp","./pet/dog/l5.webp","./pet/dog/l6.webp","./pet/dog/l7.webp","./pet/dog/l8.webp","./pet/items/cap.webp","./pet/items/beanie.webp","./pet/items/crown.webp"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  // Písma z Google Fonts: uložit při prvním načtení, offline použít z cache
  if (url.hostname.endsWith("fonts.googleapis.com") || url.hostname.endsWith("fonts.gstatic.com")) {
    e.respondWith(caches.open(CACHE).then(c => c.match(e.request).then(hit => hit || fetch(e.request).then(r => { c.put(e.request, r.clone()); return r; }).catch(() => hit))));
    return;
  }
  if (url.origin !== location.origin) return;
  if (url.pathname.startsWith("/api/")) return;
  // Vlastní soubory: nejdřív síť (kvůli aktualizacím), offline z cache
  e.respondWith(fetch(e.request).then(r => {
    const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); return r;
  }).catch(() => caches.match(e.request).then(hit => hit || caches.match("./index.html"))));
});
