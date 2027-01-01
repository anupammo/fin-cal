/* Nivesguru service worker v2
 * - Pages: network first (always fresh), cached copy when offline, the offline page as last resort.
 * - Static files (CSS, JS, fonts, images): served from cache, refreshed in the background.
 * - Third-party requests (ads, analytics) are never touched.
 * - Money Hub: smart notifications via Periodic Background Sync (where supported) and notification clicks.
 * Bump VERSION whenever cached assets change in a way that must reach users at once.
 */
const VERSION = 'ng-v3-2027-01-01d';
const STATIC = VERSION + '-static';
const PAGES = VERSION + '-pages';
const CORE = [
    '/',
    '/offline',
    '/assets/css/theme.css?v=5',
    '/assets/js/theme.js?v=5',
    '/assets/vendor/bootstrap.min.css',
    '/assets/vendor/bootstrap.bundle.min.js',
    '/assets/fonts/inter-var.woff2',
    '/calc-core.js',
    '/assets/js/tax-rules.js?v=1b54bab8ed',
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
                .catch(() => caches.match(req).then((hit) => hit || caches.match('/offline')))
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
/* Smart nudges: the page stores a snapshot of the hub in IndexedDB; the same planning code picks the message here. */
try { importScripts('/assets/js/hub-core.js?v=4', '/assets/js/hub-tools.js?v=4'); } catch (e) { }
/* Notifications in the language of the hub page the family last used (Hindi and Bengali wording). */
try { importScripts('/assets/js/hub-i18n.js?v=2', '/assets/js/hub-i18n-hi.js?v=1', '/assets/js/hub-i18n-bn.js?v=1'); } catch (e) { }
function say(text, lang) { return self.HubL && lang !== 'en' ? self.HubL.tr(text, lang) : text; }
function hubUrl(lang, hash) { return (lang === 'hi' || lang === 'bn' ? '/' + lang : '') + '/money-hub#' + hash; }
function idbGet(key) {
    return new Promise((resolve) => {
        const rq = indexedDB.open('ng-hub', 1);
        rq.onupgradeneeded = () => rq.result.createObjectStore('kv');
        rq.onerror = () => resolve(null);
        rq.onsuccess = () => {
            try {
                const g = rq.result.transaction('kv', 'readonly').objectStore('kv').get(key);
                g.onsuccess = () => resolve(g.result || null);
                g.onerror = () => resolve(null);
            } catch (e) { resolve(null); }
        };
    });
}
function idbPut(key, value) {
    return new Promise((resolve) => {
        const rq = indexedDB.open('ng-hub', 1);
        rq.onupgradeneeded = () => rq.result.createObjectStore('kv');
        rq.onerror = () => resolve();
        rq.onsuccess = () => {
            try { const tx = rq.result.transaction('kv', 'readwrite'); tx.objectStore('kv').put(value, key); tx.oncomplete = () => resolve(); tx.onerror = () => resolve(); } catch (e) { resolve(); }
        };
    });
}
async function dailyNudge() {
    const now = new Date(), today = localDate(now);
    const state = await idbGet('state');
    const lang = (await idbGet('lang')) || 'en';
    if (state && self.HubCore && self.HubTools && state.members && state.members.length) {
        const s = Object.assign(self.HubCore.blank(), state);
        const sent = await idbGet('sent');
        const list = sent && sent.date === today ? sent.list : [];
        const n = self.HubTools.pickNotification(s, now, list);
        if (!n) return;
        list.push(n.id + '|' + n.slot);
        await idbPut('sent', { date: today, list: list });
        try {
            await self.registration.showNotification(say(n.title, lang), {
                body: say(n.body, lang), icon: '/android-icon-192x192.png', badge: '/maskable_icon_x96.png', tag: 'ng-nudge', data: { url: hubUrl(lang, n.go || 'today') }
            });
        } catch (e) { /* permission withdrawn: the nudge still shows under the bell in the app */ }
        return;
    }
    const r = await readReminder();           // fallback: plain daily check-in reminder
    if (!r || !r.enabled || now.getHours() < r.hour || r.checkedToday === today) return;
    const shown = await self.registration.getNotifications({ tag: 'ng-daily' });
    if (shown.length) return;
    await self.registration.showNotification(say(r.streak ? 'Keep your ' + r.streak + '-day streak!' : 'Your daily money check-in', lang), {
        body: say('Tick today\'s habits and log your spends \u2014 it takes a minute.', lang),
        icon: '/android-icon-192x192.png', badge: '/maskable_icon_x96.png', tag: 'ng-daily', data: { url: hubUrl(lang, 'today') }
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
            if (/^\/((hi|bn)\/)?money-hub$/.test(new URL(c.url).pathname.replace(/\.html$/, '')) && 'focus' in c) {
                return c.focus().then((w) => (w && w.navigate ? w.navigate(target) : w)).catch(() => c);
            }
        }
        return self.clients.openWindow(target);
    }));
});
