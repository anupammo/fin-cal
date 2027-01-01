/* Nivesguru wish card maker. Draws a branded wish card in the browser (nothing is uploaded) and lets the visitor
   download it or share it. Config comes from <script type="application/json" id="ng-wish-cfg">. Also wires the
   Copy and "Use on card" buttons next to each wish on the page. */
(function () {
    var el = document.getElementById('ng-wish-cfg');
    if (!el) return;
    var C = JSON.parse(el.textContent);
    var cv = document.getElementById('wcCanvas'), ctx = cv.getContext('2d');
    var $ = function (id) { return document.getElementById(id); };
    var FONT = '"Noto Sans Devanagari","Noto Sans Bengali","Nirmala UI","Mukta","Hind",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif';
    var state = { wish: 0, design: 0, tall: false, name: '', to: '', style: 0, photo: null, logo: null };
    function clean(v) { return String(v || '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 40); }
    var Q = new URLSearchParams(location.search), qTo = clean(Q.get('to')), qFrom = clean(Q.get('from')), qW = parseInt(Q.get('w'), 10);
    if (qTo || qFrom) {
        // Personalised greeting link: keep these variants out of search (the canonical stays the clean URL).
        var rb = document.querySelector('meta[name="robots"]'); if (!rb) { rb = document.createElement('meta'); rb.name = 'robots'; document.head.appendChild(rb); }
        rb.content = 'noindex, follow';
        state.to = qTo; state.name = qFrom;
        if (qW >= 0 && qW < C.wishes.length) state.wish = qW;
    }

    function track(n, p) { try { if (typeof window.gtag === 'function') window.gtag('event', n, p || {}); } catch (e) { } }

    function wrap(text, maxW, size, weight) {
        ctx.font = (weight || 400) + ' ' + size + 'px ' + FONT;
        var words = String(text).split(/\s+/), lines = [], line = '';
        for (var i = 0; i < words.length; i++) {
            var t = line ? line + ' ' + words[i] : words[i];
            if (ctx.measureText(t).width > maxW && line) { lines.push(line); line = words[i]; } else line = t;
        }
        if (line) lines.push(line);
        return lines;
    }

    function fit(text, maxW, maxH, start, min, weight, lh) {
        for (var s = start; s >= min; s -= 2) {
            var ls = wrap(text, maxW, s, weight);
            if (ls.length * s * lh <= maxH) return { lines: ls, size: s };
        }
        return { lines: wrap(text, maxW, min, weight), size: min };
    }

    function rr(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }

    function kite(x, y, s, col, rot) {
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
        ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(0, -s); ctx.lineTo(s * 0.75, 0); ctx.lineTo(0, s * 1.1); ctx.lineTo(-s * 0.75, 0); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, -s); ctx.lineTo(0, s * 1.1); ctx.moveTo(-s * 0.75, 0); ctx.lineTo(s * 0.75, 0); ctx.stroke();
        ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, s * 1.1);
        ctx.bezierCurveTo(s * 0.4, s * 1.7, -s * 0.4, s * 2.1, s * 0.2, s * 2.8); ctx.stroke();
        ctx.restore();
    }

    function motif(W, H, P) {
        var m = C.motif;
        if (m === 'kite') {
            ctx.fillStyle = P[3]; ctx.globalAlpha = 0.95; ctx.beginPath(); ctx.arc(W * 0.82, H * 0.13, W * 0.09, 0, 7); ctx.fill();
            ctx.globalAlpha = 0.25; ctx.beginPath(); ctx.arc(W * 0.82, H * 0.13, W * 0.15, 0, 7); ctx.fill(); ctx.globalAlpha = 1;
            kite(W * 0.12, H * 0.12, W * 0.06, P[3], -0.3); kite(W * 0.6, H * 0.08, W * 0.04, '#ffffff', 0.25); kite(W * 0.4, H * 0.1, W * 0.035, P[3], 0.4);
        } else if (m === 'flag') {
            var b = H * 0.035, y0 = H * 0.06;
            [['#FF9933', 0], ['#ffffff', 1], ['#138808', 2]].forEach(function (c) { ctx.fillStyle = c[0]; ctx.fillRect(0, y0 + c[1] * b, W, b); });
            var cx = W * 0.5, cy = y0 + 1.5 * b, r = b * 0.42;
            ctx.strokeStyle = '#000080'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 7); ctx.stroke();
            for (var i = 0; i < 24; i++) { var a = i * Math.PI / 12; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + r * Math.cos(a), cy + r * Math.sin(a)); ctx.stroke(); }
        } else if (m === 'holi') {
            var cols = ['#facc15', '#f472b6', '#22c55e', '#38bdf8', '#fb923c', '#ffffff'];
            [[0.15, 0.1, 0.11], [0.42, 0.06, 0.07], [0.7, 0.12, 0.12], [0.9, 0.05, 0.06], [0.88, 0.3, 0.07], [0.28, 0.22, 0.05], [0.58, 0.25, 0.04]].forEach(function (c, i) {
                ctx.fillStyle = cols[i % cols.length]; ctx.globalAlpha = 0.75;
                for (var j = 0; j < 9; j++) { var a2 = j * 0.7 + i, rr = W * c[2] * (j ? 0.32 : 1); ctx.beginPath(); ctx.arc(W * c[0] + (j ? Math.cos(a2) * W * c[2] * 1.3 : 0), H * c[1] + (j ? Math.sin(a2) * W * c[2] * 1.1 : 0), rr, 0, 7); ctx.fill(); }
            });
            ctx.globalAlpha = 1;
        } else if (m === 'flower' || m === 'heart' || m === 'star' || m === 'confetti') {
            var pts = [[0.12, 0.1, 1], [0.86, 0.12, 1.3], [0.62, 0.06, 0.6], [0.36, 0.16, 0.5], [0.92, 0.36, 0.55]];
            pts.forEach(function (q, i) {
                var x = W * q[0], y = H * q[1], r = W * 0.045 * q[2];
                ctx.fillStyle = i % 2 ? '#ffffff' : P[3]; ctx.globalAlpha = i % 2 ? 0.8 : 1;
                if (m === 'flower') { for (var k2 = 0; k2 < 5; k2++) { var an = k2 * 1.2566; ctx.beginPath(); ctx.arc(x + Math.cos(an) * r * 0.7, y + Math.sin(an) * r * 0.7, r * 0.55, 0, 7); ctx.fill(); } ctx.fillStyle = P[0]; ctx.beginPath(); ctx.arc(x, y, r * 0.35, 0, 7); ctx.fill(); }
                else if (m === 'heart') { ctx.beginPath(); ctx.moveTo(x, y + r * 0.9); ctx.bezierCurveTo(x - r * 1.6, y - r * 0.2, x - r * 0.6, y - r * 1.3, x, y - r * 0.4); ctx.bezierCurveTo(x + r * 0.6, y - r * 1.3, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); ctx.fill(); }
                else if (m === 'star') { ctx.beginPath(); for (var k3 = 0; k3 < 10; k3++) { var rad = k3 % 2 ? r * 0.45 : r, a3 = -Math.PI / 2 + k3 * Math.PI / 5; ctx.lineTo(x + Math.cos(a3) * rad, y + Math.sin(a3) * rad); } ctx.closePath(); ctx.fill(); }
                else { for (var k4 = 0; k4 < 7; k4++) { ctx.save(); ctx.translate(x + Math.cos(k4 * 0.9) * r * 1.6, y + Math.sin(k4 * 1.3) * r * 1.2); ctx.rotate(k4); ctx.fillStyle = ['#facc15', '#f472b6', '#38bdf8', '#ffffff', '#4ade80'][k4 % 5]; ctx.fillRect(-r * 0.25, -r * 0.1, r * 0.5, r * 0.2); ctx.restore(); } }
            });
            ctx.globalAlpha = 1;
        } else if (m === 'diya') {
            [[0.2, 0.15, 1.2], [0.8, 0.12, 1], [0.5, 0.08, 0.7]].forEach(function (q) {
                var x = W * q[0], y = H * q[1], r = W * 0.05 * q[2];
                ctx.fillStyle = P[3]; ctx.globalAlpha = 0.25; ctx.beginPath(); ctx.arc(x, y - r * 0.6, r * 1.4, 0, 7); ctx.fill(); ctx.globalAlpha = 1;
                ctx.beginPath(); ctx.moveTo(x, y - r * 1.4); ctx.quadraticCurveTo(x + r * 0.45, y - r * 0.6, x, y - r * 0.2); ctx.quadraticCurveTo(x - r * 0.45, y - r * 0.6, x, y - r * 1.4); ctx.fill();
                ctx.fillStyle = '#ffffff'; ctx.globalAlpha = 0.9; ctx.beginPath(); ctx.ellipse(x, y, r * 1.1, r * 0.45, 0, 0, Math.PI); ctx.fill(); ctx.globalAlpha = 1;
            });
        } else if (m === 'moon') {
            var mx = W * 0.8, my = H * 0.14, mr = W * 0.09;
            ctx.fillStyle = P[3]; ctx.beginPath(); ctx.arc(mx, my, mr, 0, 7); ctx.fill();
            var gm = ctx.createLinearGradient(0, 0, W * 0.3, H); gm.addColorStop(0, P[0]); gm.addColorStop(1, P[1]);
            ctx.fillStyle = gm; ctx.beginPath(); ctx.arc(mx + mr * 0.45, my - mr * 0.2, mr * 0.85, 0, 7); ctx.fill();
            ctx.fillStyle = '#ffffff';
            [[0.15, 0.08], [0.3, 0.16], [0.55, 0.06], [0.92, 0.32], [0.1, 0.3]].forEach(function (q, i) { ctx.globalAlpha = 0.7; ctx.beginPath(); ctx.arc(W * q[0], H * q[1], i % 2 ? 5 : 8, 0, 7); ctx.fill(); });
            ctx.globalAlpha = 1;
        } else if (m === 'sun') {
            var sx = W * 0.82, sy = H * 0.13, sr = W * 0.08;
            ctx.strokeStyle = P[3]; ctx.lineWidth = 8; ctx.lineCap = 'round';
            for (var k5 = 0; k5 < 12; k5++) { var a5 = k5 * Math.PI / 6; ctx.beginPath(); ctx.moveTo(sx + Math.cos(a5) * sr * 1.3, sy + Math.sin(a5) * sr * 1.3); ctx.lineTo(sx + Math.cos(a5) * sr * 1.75, sy + Math.sin(a5) * sr * 1.75); ctx.stroke(); }
            ctx.fillStyle = P[3]; ctx.beginPath(); ctx.arc(sx, sy, sr, 0, 7); ctx.fill();
        } else if (m === 'book') {
            var bx = W * 0.78, by = H * 0.13, bs = W * 0.12;
            ctx.fillStyle = '#ffffff'; ctx.globalAlpha = 0.92;
            ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(bx - bs * 0.5, by - bs * 0.25, bx - bs, by - bs * 0.1); ctx.lineTo(bx - bs, by + bs * 0.55); ctx.quadraticCurveTo(bx - bs * 0.5, by + bs * 0.4, bx, by + bs * 0.65); ctx.closePath(); ctx.fill();
            ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(bx + bs * 0.5, by - bs * 0.25, bx + bs, by - bs * 0.1); ctx.lineTo(bx + bs, by + bs * 0.55); ctx.quadraticCurveTo(bx + bs * 0.5, by + bs * 0.4, bx, by + bs * 0.65); ctx.closePath(); ctx.fill();
            ctx.globalAlpha = 1; ctx.strokeStyle = P[3]; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bs * 0.65); ctx.stroke();
            ctx.fillStyle = P[3]; [[0.14, 0.1], [0.3, 0.06]].forEach(function (q) { ctx.beginPath(); ctx.arc(W * q[0], H * q[1], 9, 0, 7); ctx.fill(); });
        } else if (m === 'rakhi') {
            var rx = W * 0.5, ry = H * 0.14, rr2 = W * 0.06;
            ctx.strokeStyle = P[3]; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(0, ry); ctx.bezierCurveTo(W * 0.25, ry - 30, W * 0.75, ry + 30, W, ry); ctx.stroke();
            ctx.fillStyle = '#ffffff'; for (var k6 = 0; k6 < 8; k6++) { var a6 = k6 * Math.PI / 4; ctx.beginPath(); ctx.ellipse(rx + Math.cos(a6) * rr2, ry + Math.sin(a6) * rr2, rr2 * 0.55, rr2 * 0.3, a6, 0, 7); ctx.fill(); }
            ctx.fillStyle = P[3]; ctx.beginPath(); ctx.arc(rx, ry, rr2 * 0.7, 0, 7); ctx.fill();
            ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.arc(rx, ry, rr2 * 0.3, 0, 7); ctx.fill();
        } else if (m === 'lotus') {
            var lx = W * 0.5, ly = H * 0.2, s = W * 0.12;
            ctx.fillStyle = P[3];
            for (var k = -2; k <= 2; k++) {
                ctx.save(); ctx.translate(lx, ly + s * 0.5); ctx.rotate(k * 0.42);
                ctx.globalAlpha = k === 0 ? 1 : 0.8; ctx.beginPath(); ctx.ellipse(0, -s * 0.55, s * 0.24, s * 0.62, 0, 0, 7); ctx.fill(); ctx.restore();
            }
            ctx.globalAlpha = 1; ctx.fillStyle = '#ffffff';
            [[0.15, 0.1], [0.86, 0.16], [0.1, 0.42], [0.9, 0.48]].forEach(function (p) { ctx.globalAlpha = 0.5; ctx.beginPath(); ctx.arc(W * p[0], H * p[1], 7, 0, 7); ctx.fill(); });
            ctx.globalAlpha = 1;
        }
    }

    function draw() {
        var W = 1080, H = state.tall ? 1920 : 1080, P = C.palettes[state.design];
        cv.width = W; cv.height = H;
        var light = state.style === 1;
        var g = ctx.createLinearGradient(0, 0, W * 0.3, H); g.addColorStop(0, P[0]); g.addColorStop(1, P[1]);
        ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
        if (light) { ctx.fillStyle = '#fffaf2'; rr(34, 34, W - 68, H - 68 - 150, 36); ctx.fill(); }
        ctx.save(); if (light) { ctx.beginPath(); rr(34, 34, W - 68, H - 68 - 150, 36); ctx.clip(); }
        ctx.globalAlpha = state.photo ? 0.35 : 1; motif(W, H, light ? [P[0], P[1], P[0], P[0]] : P); ctx.globalAlpha = 1; ctx.restore();
        if (state.photo) {
            var pr = state.tall ? 190 : 125, px = W / 2, py = state.tall ? H * 0.17 : H * 0.15, im = state.photo;
            var sc = Math.max(pr * 2 / im.width, pr * 2 / im.height);
            ctx.save(); ctx.beginPath(); ctx.arc(px, py, pr, 0, 7); ctx.clip();
            ctx.drawImage(im, px - im.width * sc / 2, py - im.height * sc / 2, im.width * sc, im.height * sc); ctx.restore();
            ctx.lineWidth = 10; ctx.strokeStyle = light ? P[0] : '#ffffff'; ctx.beginPath(); ctx.arc(px, py, pr, 0, 7); ctx.stroke();
        }
        if (state.logo) {
            var lg = state.logo, ls = 130 / Math.max(lg.width, lg.height), lw = lg.width * ls, lh = lg.height * ls;
            ctx.fillStyle = '#ffffff'; rr(56, 56, lw + 28, lh + 28, 18); ctx.fill();
            ctx.drawImage(lg, 70, 70, lw, lh);
        }
        var pad = light ? 90 : 70, top = state.tall ? H * 0.3 : H * 0.3, foot = 150;
        ctx.fillStyle = light ? P[0] : P[2]; ctx.textBaseline = 'top';
        if (state.photo) top = state.tall ? H * 0.3 : H * 0.34;
        if (state.to) { ctx.font = '600 42px ' + FONT; ctx.globalAlpha = 0.92; ctx.fillText((C.labels.forName || 'For {to}').replace('{to}', state.to), pad, top - 78); ctx.globalAlpha = 1; }
        var t = fit(C.title, W - pad * 2, H * 0.22, 104, 60, 800, 1.15), y = top;
        ctx.font = '800 ' + t.size + 'px ' + FONT;
        t.lines.forEach(function (l) { ctx.fillText(l, pad, y); y += t.size * 1.15; });
        y += 30;
        var room = H - foot - 70 - y - (state.name ? 80 : 0);
        var w = fit(C.wishes[state.wish], W - pad * 2, room, 52, 30, 500, 1.4);
        ctx.font = '500 ' + w.size + 'px ' + FONT; ctx.globalAlpha = 0.95; if (light) ctx.fillStyle = '#1f2937';
        w.lines.forEach(function (l) { ctx.fillText(l, pad, y); y += w.size * 1.4; });
        ctx.globalAlpha = 1;
        if (state.name) { ctx.font = '700 44px ' + FONT; if (light) ctx.fillStyle = P[0]; ctx.fillText('— ' + state.name, pad, y + 26); }
        ctx.fillStyle = light ? 'rgba(0,0,0,.12)' : 'rgba(0,0,0,.22)'; ctx.fillRect(0, H - foot, W, foot);
        ctx.fillStyle = '#ffffff'; ctx.textBaseline = 'middle'; pad = 70;
        ctx.font = '800 46px ' + FONT; ctx.fillText('Nivesguru', pad, H - foot / 2 - 18);
        ctx.font = '400 28px ' + FONT; ctx.globalAlpha = 0.9; ctx.fillText(C.tagline, pad, H - foot / 2 + 26);
        ctx.globalAlpha = 1;
        ctx.font = '800 46px ' + FONT; var bw = ctx.measureText('Nivesguru').width;
        ctx.font = '400 28px ' + FONT; bw = Math.max(bw, ctx.measureText(C.tagline).width);
        var url = 'nivesguru.in/' + C.path, room2 = W - pad * 2 - bw - 40, us = 32;
        do { ctx.font = '600 ' + us + 'px ' + FONT; us -= 1; } while (ctx.measureText(url).width > room2 && us > 18);
        ctx.textAlign = 'right'; ctx.fillText(url, W - pad, H - foot / 2); ctx.textAlign = 'left';
    }

    var poster = $('wcPoster'), drawn = false;
    var _draw = draw; draw = function () { _draw(); if (!drawn) { drawn = true; cv.hidden = false; if (poster) poster.remove(); } };
    function blob(cb) { cv.toBlob(cb, 'image/png'); }
    function fileName() { return C.slug + (state.name ? '-' + state.name.replace(/[^\w\u0900-\u097f\u0980-\u09ff]+/g, '-').slice(0, 30) : '') + '.png'; }

    var wSel = $('wcWish');
    // Every wish on the page, grouped by section, so the picker and the lists below always match.
    function opt(i) { var o = document.createElement('option'); o.value = i; var x = C.wishes[i]; o.textContent = x.length > 70 ? x.slice(0, 68) + '…' : x; return o; }
    if (C.groups) C.groups.forEach(function (g) { var og = document.createElement('optgroup'); og.label = g[0]; for (var k = g[1]; k < g[1] + g[2]; k++) og.appendChild(opt(k)); wSel.appendChild(og); });
    else C.wishes.forEach(function (x, i) { wSel.appendChild(opt(i)); });
    var dBox = $('wcDesigns');
    dBox.innerHTML = C.palettes.map(function (p, i) {
        return '<button type="button" class="wc-sw" data-i="' + i + '" aria-label="' + C.labels.design + ' ' + (i + 1) + '" style="background:linear-gradient(135deg,' + p[0] + ',' + p[1] + ')"></button>';
    }).join('');
    function mark() { [].forEach.call(dBox.children, function (b, i) { b.setAttribute('aria-pressed', i === state.design ? 'true' : 'false'); }); }
    dBox.addEventListener('click', function (e) { var b = e.target.closest('.wc-sw'); if (!b) return; state.design = +b.dataset.i; mark(); draw(); });
    wSel.addEventListener('change', function () { state.wish = +wSel.value; draw(); });
    $('wcName').addEventListener('input', function () { state.name = clean(this.value); draw(); });
    if ($('wcTo')) $('wcTo').addEventListener('input', function () { state.to = clean(this.value); draw(); });
    if (state.name) $('wcName').value = state.name;
    if (state.to && $('wcTo')) $('wcTo').value = state.to;
    if (state.wish) wSel.value = state.wish;
    var gb = $('wcGreet');
    if (gb && (qTo || qFrom)) {
        var msg = qTo && qFrom ? C.labels.greetBoth : qFrom ? C.labels.greetFrom : C.labels.greetTo;
        gb.querySelector('b').textContent = msg.replace('{to}', qTo).replace('{from}', qFrom);
        gb.hidden = false; track('wish_link_open', { occasion: C.slug });
    }
    // Countdown chip next to the date.
    var cd = $('wcCount');
    if (cd && C.iso) {
        var t0 = new Date(); t0.setHours(0, 0, 0, 0);
        var dd = Math.round((new Date(C.iso + 'T00:00:00') - t0) / 864e5);
        if (dd >= 0 && dd <= 400) { cd.textContent = dd === 0 ? C.labels.today : dd === 1 ? C.labels.tomorrow : C.labels.inDays.replace('{n}', dd); cd.hidden = false; }
    }
    $('wcTall').addEventListener('change', function () { state.tall = this.checked; draw(); });
    var sBox = $('wcStyles');
    function markS() { if (sBox) [].forEach.call(sBox.children, function (b, i) { b.setAttribute('aria-pressed', i === state.style ? 'true' : 'false'); }); }
    if (sBox) sBox.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; state.style = +b.dataset.s; markS(); draw(); track('wish_card_style', { occasion: C.slug, style: state.style }); });
    markS();
    // Photo and logo stay in this browser: read with FileReader, drawn on the canvas, never uploaded.
    function pick(id, key, ev) {
        var inp = $(id); if (!inp) return;
        inp.addEventListener('change', function () {
            var fl = inp.files && inp.files[0]; if (!fl || !/^image\//.test(fl.type)) return;
            var url = URL.createObjectURL(fl), im = new Image();
            im.onload = function () { state[key] = im; draw(); var rm = $(id + 'X'); if (rm) rm.hidden = false; track(ev, { occasion: C.slug }); };
            im.src = url;
        });
        var rm = $(id + 'X'); if (rm) rm.addEventListener('click', function () { state[key] = null; inp.value = ''; rm.hidden = true; draw(); });
    }
    pick('wcPhoto', 'photo', 'wish_card_photo'); pick('wcLogo', 'logo', 'wish_card_logo');
    // Animated card: a 5-second video recorded from the canvas (MP4 where the browser can, else WebM).
    var vb = $('wcVideo'), mime = '';
    if (vb && window.MediaRecorder && cv.captureStream) {
        ['video/mp4;codecs=avc1', 'video/mp4', 'video/webm;codecs=vp9', 'video/webm'].some(function (m) { if (MediaRecorder.isTypeSupported(m)) { mime = m; return true; } });
        if (mime) vb.hidden = false;
    }
    if (vb) vb.addEventListener('click', function () {
        if (vb.disabled) return; vb.disabled = true; var lbl = vb.querySelector('span'), old = lbl.textContent; lbl.textContent = C.labels.recording;
        draw(); var snap = document.createElement('canvas'); snap.width = cv.width; snap.height = cv.height; snap.getContext('2d').drawImage(cv, 0, 0);
        var W = cv.width, H = cv.height, P = C.palettes[state.design], parts = [];
        for (var k = 0; k < 40; k++) parts.push({ x: Math.random() * W, y: H * (0.2 + Math.random() * 0.8), r: 4 + Math.random() * 10, v: 1 + Math.random() * 2.5, a: Math.random() * 6 });
        var st = cv.captureStream(30), rec = new MediaRecorder(st, { mimeType: mime, videoBitsPerSecond: 4e6 }), chunks = [], t0 = performance.now(), D = 5000;
        rec.ondataavailable = function (e) { if (e.data.size) chunks.push(e.data); };
        rec.onstop = function () {
            draw(); vb.disabled = false; lbl.textContent = old;
            var ext = mime.indexOf('mp4') > -1 ? 'mp4' : 'webm', bl = new Blob(chunks, { type: mime.split(';')[0] }), name = fileName().replace(/\.png$/, '.' + ext), fv;
            try { fv = new File([bl], name, { type: bl.type }); } catch (e) { }
            if (fv && navigator.canShare && navigator.canShare({ files: [fv] })) navigator.share({ files: [fv], text: C.wishes[state.wish] }).catch(function () { });
            else { var a = document.createElement('a'); a.href = URL.createObjectURL(bl); a.download = name; document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 2000); }
            track('wish_card_video', { occasion: C.slug, format: ext }); nextStep();
        };
        rec.start();
        (function frame(now) {
            var t = Math.min(1, (now - t0) / D), e = Math.min(1, t / 0.3), ease = 1 - Math.pow(1 - e, 3);
            var g = ctx.createLinearGradient(0, 0, W * 0.3, H); g.addColorStop(0, P[0]); g.addColorStop(1, P[1]); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
            ctx.save(); ctx.globalAlpha = ease; ctx.translate(0, (1 - ease) * 60); ctx.drawImage(snap, 0, 0); ctx.restore();
            ctx.fillStyle = P[3];
            parts.forEach(function (q) { var yy = (q.y - (now - t0) * q.v * 0.06) % H; if (yy < 0) yy += H; ctx.globalAlpha = 0.35 + 0.35 * Math.sin(q.a + (now - t0) / 300); ctx.beginPath(); ctx.arc(q.x, yy, q.r, 0, 7); ctx.fill(); });
            ctx.globalAlpha = 1;
            if (t < 1) requestAnimationFrame(frame); else { ctx.drawImage(snap, 0, 0); setTimeout(function () { rec.stop(); }, 120); }
        })(t0);
    });
    $('wcDown').addEventListener('click', function () {
        blob(function (b) { var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = fileName(); document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1500); });
        track('wish_card_download', { occasion: C.slug, design: state.design, tall: state.tall }); nextStep();
    });
    // Shared links carry UTM tags so GA4 can attribute visits from the share loop (canonical URLs stay clean).
    function link(src, med) { return 'https://nivesguru.in/' + C.path + '?utm_source=' + src + '&utm_medium=' + med + '&utm_campaign=' + C.slug; }
    $('wcShare').addEventListener('click', function () {
        var personal = state.to ? '&to=' + encodeURIComponent(state.to) + (state.name ? '&from=' + encodeURIComponent(state.name) : '') + '&w=' + state.wish : '';
        var text = (state.to ? state.to + ', ' : '') + C.wishes[state.wish] + (state.name ? ' — ' + state.name : '') + '\n' + (state.to ? C.labels.openLine : C.shareLine) + ' ' + link('share', state.to ? 'wish_link' : 'wish_card') + personal;
        if (state.to) track('wish_link_create', { occasion: C.slug });
        nextStep();
        blob(function (b) {
            var f; try { f = new File([b], fileName(), { type: 'image/png' }); } catch (e) { }
            if (f && navigator.canShare && navigator.canShare({ files: [f] })) {
                navigator.share({ files: [f], text: text }).catch(function () { });
                track('wish_card_share', { occasion: C.slug, method: 'native' });
            } else {
                window.open('https://wa.me/?text=' + encodeURIComponent(text), '_blank', 'noopener');
                track('wish_card_share', { occasion: C.slug, method: 'whatsapp_text' });
            }
        });
    });
    // Copy and "use on card" buttons on the list of wishes.
    document.addEventListener('click', function (e) {
        var wa = e.target.closest('.ng-wa'); if (wa) { track('wish_share_whatsapp', { occasion: C.slug }); return; }
        var b = e.target.closest('.ng-copy, .ng-use'); if (!b) return;
        var li = b.closest('.ng-wish'), txt = li.querySelector('.ng-wt').textContent.trim();
        if (b.classList.contains('ng-copy')) {
            var lb = b.querySelector('.ng-bl') || b;
            var done = function () { var o = lb.textContent; lb.textContent = C.labels.copied; b.classList.add('is-done'); setTimeout(function () { lb.textContent = o; b.classList.remove('is-done'); }, 1500); };
            if (navigator.clipboard) navigator.clipboard.writeText(txt + '\n' + link('copy', 'wish_text')).then(done, function () { });
            track('wish_copy', { occasion: C.slug });
        } else {
            var i = C.wishes.indexOf(txt);
            if (i < 0) { C.wishes.push(txt); wSel.appendChild(opt(C.wishes.length - 1)); i = C.wishes.length - 1; }
            state.wish = i; wSel.value = i; draw();
            // Take the visitor to the preview, keep focus visible, announce it, and offer a way back to the wish.
            origin = b; var back = $('wcBack'); if (back) back.hidden = false;
            var target = innerWidth < 992 ? document.querySelector('.wp-stage') : $('wcMaker');
            target.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' });
            try { cv.focus({ preventScroll: true }); } catch (e2) { }
            var lv = $('wcLive'); if (lv) { lv.textContent = ''; setTimeout(function () { lv.textContent = C.labels.added; }, 50); }
            track('wish_use_on_card', { occasion: C.slug });
        }
    });
    // After a card is saved or shared, offer one useful next step on Nivesguru (shown once per visit).
    function nextStep() { var n = $('wcNext'); if (n && n.hidden) { n.hidden = false; track('wish_next_step_shown', { occasion: C.slug }); } }
    // Every click from a wish page to a calculator or the Money Hub is tracked with where it came from.
    document.addEventListener('click', function (e) {
        var a = e.target.closest('a[href]'); if (!a) return;
        var h = a.getAttribute('href'); if (!h || h.charAt(0) !== '/' || /-wishes$|\/wishes$|^\/res\//.test(h)) return;
        var box = a.closest('.wp-occtip, .wp-money, .wp-tools, .wp-inline, .wp-next, .ng-season'), p = { occasion: C.slug, link_url: h, placement: box ? box.className.split(' ')[0].replace('wp-', '') : 'other' };
        if (box && box.dataset.tip) p.tip = box.dataset.tip; // occasion money tip: which tip (gold, child, harvest…) was clicked
        track('wish_to_calculator', p);
    });
    var origin = null, RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if ($('wcBack')) $('wcBack').addEventListener('click', function () {
        if (!origin) return; var li = origin.closest('.ng-wish');
        li.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' }); try { origin.focus({ preventScroll: true }); } catch (e) { }
        this.hidden = true; origin = null;
    });
    // Sticky "On this page" chips: header height drives the offsets, and the chip for the section in view is highlighted.
    var hdr = document.querySelector('header, .navbar');
    function setHdr() { if (hdr && getComputedStyle(hdr).position !== 'static') document.documentElement.style.setProperty('--ng-hdr', Math.round(hdr.getBoundingClientRect().height) + 'px'); }
    setHdr(); addEventListener('resize', setHdr);
    var jump = document.querySelector('.wp-jump');
    if (jump && 'IntersectionObserver' in window) {
        var chips = {}; [].forEach.call(jump.querySelectorAll('a[href^="#"]'), function (a) { chips[a.getAttribute('href').slice(1)] = a; });
        var vis = {};
        var io = new IntersectionObserver(function (es) {
            es.forEach(function (e) { vis[e.target.id] = e.isIntersecting; });
            var ids = Object.keys(chips), cur = null;
            for (var k = 0; k < ids.length; k++) if (vis[ids[k]]) { cur = ids[k]; break; }
            if (!cur) return;
            ids.forEach(function (id) { if (id === cur) chips[id].setAttribute('aria-current', 'true'); else chips[id].removeAttribute('aria-current'); });
            var c = chips[cur], l = c.offsetLeft - jump.offsetLeft - 12;
            if (l < jump.scrollLeft || l + c.offsetWidth > jump.scrollLeft + jump.clientWidth) jump.scrollTo({ left: l, behavior: RM ? 'auto' : 'smooth' });
        }, { rootMargin: '-35% 0px -55% 0px' });
        Object.keys(chips).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
    }
    // Phones: when the form is on screen but the preview is not, a bar at the bottom shows the live card with Download and Share.
    var stage = document.querySelector('.wp-stage'), panel = document.querySelector('.wp-panel'), dock = null, dctx = null;
    if (stage && panel && 'IntersectionObserver' in window) {
        dock = document.createElement('div'); dock.className = 'wp-dock'; dock.id = 'wcDock'; dock.setAttribute('aria-hidden', 'true');
        dock.innerHTML = '<canvas width="104" height="104" aria-hidden="true"></canvas><button type="button" class="wd-t" tabindex="-1">' + C.labels.dock + '<small>' + C.labels.see_card + ' ↑</small></button>' +
            '<button type="button" class="btn btn-primary" tabindex="-1" aria-label="' + C.labels.down + '">' + $('wcDown').querySelector('svg').outerHTML + '</button>' +
            '<button type="button" class="btn btn-success" tabindex="-1" aria-label="' + C.labels.share + '">' + $('wcShare').querySelector('svg').outerHTML + '</button>';
        document.body.appendChild(dock); dctx = dock.querySelector('canvas').getContext('2d');
        var bs = dock.querySelectorAll('button');
        bs[0].addEventListener('click', function () { stage.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }); });
        bs[1].addEventListener('click', function () { $('wcDown').click(); });
        bs[2].addEventListener('click', function () { $('wcShare').click(); });
        var sv = true, pv = false;
        var upd = function () { var on = pv && !sv && innerWidth < 992; dock.classList.toggle('is-on', on); dock.setAttribute('aria-hidden', on ? 'false' : 'true'); [].forEach.call(bs, function (b) { b.tabIndex = on ? 0 : -1; }); };
        new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.target === stage) sv = e.isIntersecting; else pv = e.isIntersecting; }); upd(); }).observe(stage);
        new IntersectionObserver(function (es) { es.forEach(function (e) { pv = e.isIntersecting; }); upd(); }).observe(panel);
    }
    var _draw2 = draw; draw = function () { _draw2(); if (dctx) { dctx.clearRect(0, 0, 104, 104); var h = 104 * cv.height / cv.width; dctx.drawImage(cv, 0, (104 - h) / 2, 104, h); } };
    mark();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
    draw();
})();
