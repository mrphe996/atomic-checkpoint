/* Camday service worker: makes the site installable and shows study reminders (Web Push). It caches nothing on purpose,
   so learners always get the current lessons and answers are always saved online. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (x) { d = { body: e.data && e.data.text() }; }
  e.waitUntil(self.registration.showNotification(d.title || 'Camday', { body: d.body || 'Your daily practice is waiting.', icon: 'camday_icon.png', badge: 'camday_icon.png', tag: d.tag || 'camday-daily', data: { url: d.url || '/#home' } }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close(); const url = (e.notification.data && e.notification.data.url) || '/#home';
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(ws => { const w = ws.find(x => 'focus' in x); if (w) { w.navigate(url).catch(() => { }); return w.focus(); } return self.clients.openWindow(url); }));
});
