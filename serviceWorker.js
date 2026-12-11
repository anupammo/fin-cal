/* Nivesguru service worker v2
 * - Pages: network first (always fresh), cached copy when offline, offline.html as last resort.
 * - Static files (CSS, JS, fonts, images): served from cache, refreshed in the background.
 * - Third-party requests (ads, analytics) are never touched.
 * - Money Hub: daily check-in reminder via Periodic Background Sync (where supported) and notification clicks.
 * Bump VERSION whenever cached assets change in a way that must reach users at once.
 */
const VERSION = 'ng-v2-2026-12-11b';
const STATIC = VERSION + '-static';
const PAGES = VERSION + '-pages';
const CORE = [
    '/',
    '/offline.html',
    '/assets/css/theme.css?v=2',
    '/assets/js/theme.js?v=2',
    '/assets/vendor/bootstrap.min.css',
    '/assets/vendor/bootstrap.bundle.min.js',
    '/assets/fonts/inter-var.woff2',
    '/calc-core.js',
    '/app.js',
    '/favicon-32x32.png'
];

self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(STATIC).then((cache) => cache.addAll(CORE)).then(() => self.skipWaiting())
    );
});

self.addEventListener('activate', (event) => {
    event.waitUntil(
        caches.keys()
            .then((keys) => Promise.all(keys.filter((k) => !k.startsWith(VERSION)).map((k) => caches.delete(k))))
            .then(() => self.clients.claim())
    );
});

function isStatic(url) {
    return url.pathname.startsWith('/assets/') ||
        /\.(?:css|js|woff2|png|jpe?g|webp|gif|svg|ico)$/i.test(url.pathname);
}

self.addEventListener('fetch', (event) => {
    const req = event.request;
    if (req.method !== 'GET') return;
    const url = new URL(req.url);
    if (url.origin !== self.location.origin) return;

    if (req.mode === 'navigate' || (req.headers.get('accept') || '').includes('text/html')) {
        event.respondWith(
            fetch(req)
                .then((res) => {
                    if (res.ok) {
                        const copy = res.clone();
                        caches.open(PAGES).then((c) => c.put(req, copy));
                    }
                    return res;
                })
                .catch(() => caches.match(req).then((hit) => hit || caches.match('/offline.html')))
        );
        return;
    }

    if (isStatic(url)) {
        event.respondWith(
            caches.open(STATIC).then((cache) =>
                cache.match(req).then((hit) => {
                    const network = fetch(req).then((res) => {
                        if (res.ok) cache.put(req, res.clone());
                        return res;
                    }).catch(() => hit);
                    return hit || network;
                })
            )
        );
    }
});

/* ---------- Money Hub daily reminder ---------- */
function readReminder() {
    return new Promise((resolve) => {
        const rq = indexedDB.open('ng-hub', 1);
        rq.onupgradeneeded = () => rq.result.createObjectStore('kv');
        rq.onerror = () => resolve(null);
        rq.onsuccess = () => {
            try {
                const g = rq.result.transaction('kv', 'readonly').objectStore('kv').get('reminder');
                g.onsuccess = () => resolve(g.result || null);
                g.onerror = () => resolve(null);
            } catch (e) { resolve(null); }
        };
    });
}
function localDate(d) {
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
}
async function dailyNudge() {
    const r = await readReminder();
    const now = new Date(), today = localDate(now);
    if (!r || !r.enabled || now.getHours() < r.hour || r.checkedToday === today) return;
    const shown = await self.registration.getNotifications({ tag: 'ng-daily' });
    if (shown.length) return;
    await self.registration.showNotification(r.streak ? 'Keep your ' + r.streak + '-day streak!' : 'Your daily money check-in', {
        body: 'Tick today\'s habits and log your spends \u2014 it takes a minute.',
        icon: '/android-icon-192x192.png', badge: '/maskable_icon_x96.png', tag: 'ng-daily', data: { url: '/money-hub#today' }
    });
}
self.addEventListener('periodicsync', (event) => {
    if (event.tag === 'ng-daily') event.waitUntil(dailyNudge());
});
self.addEventListener('notificationclick', (event) => {
    event.notification.close();
    const target = new URL((event.notification.data && event.notification.data.url) || '/money-hub', self.location.origin).href;
    event.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then((list) => {
        for (const c of list) {
            if (new URL(c.url).pathname.replace(/\.html$/, '') === '/money-hub' && 'focus' in c) return c.focus();
        }
        return self.clients.openWindow(target);
    }));
});
