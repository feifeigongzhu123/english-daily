/* Root service worker retired: the app now lives in ./junior/ and ./senior/. */
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((key) => key.startsWith("english-daily-")).map((key) => caches.delete(key)));
    await self.registration.unregister();
  })());
});
