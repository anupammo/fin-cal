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
    var state = { wish: 0, design: 0, tall: false, name: '' };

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
        var g = ctx.createLinearGradient(0, 0, W * 0.3, H); g.addColorStop(0, P[0]); g.addColorStop(1, P[1]);
        ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
        motif(W, H, P);
        var pad = 70, top = state.tall ? H * 0.3 : H * 0.3, foot = 150;
        ctx.fillStyle = P[2]; ctx.textBaseline = 'top';
        var t = fit(C.title, W - pad * 2, H * 0.22, 104, 60, 800, 1.15), y = top;
        ctx.font = '800 ' + t.size + 'px ' + FONT;
        t.lines.forEach(function (l) { ctx.fillText(l, pad, y); y += t.size * 1.15; });
        y += 30;
        var room = H - foot - 70 - y - (state.name ? 80 : 0);
        var w = fit(C.wishes[state.wish], W - pad * 2, room, 52, 30, 500, 1.4);
        ctx.font = '500 ' + w.size + 'px ' + FONT; ctx.globalAlpha = 0.95;
        w.lines.forEach(function (l) { ctx.fillText(l, pad, y); y += w.size * 1.4; });
        ctx.globalAlpha = 1;
        if (state.name) { ctx.font = '700 44px ' + FONT; ctx.fillText('— ' + state.name, pad, y + 26); }
        ctx.fillStyle = 'rgba(0,0,0,.22)'; ctx.fillRect(0, H - foot, W, foot);
        ctx.fillStyle = '#ffffff'; ctx.textBaseline = 'middle';
        ctx.font = '800 46px ' + FONT; ctx.fillText('Nivesguru', pad, H - foot / 2 - 18);
        ctx.font = '400 28px ' + FONT; ctx.globalAlpha = 0.9; ctx.fillText(C.tagline, pad, H - foot / 2 + 26);
        ctx.globalAlpha = 1;
        ctx.font = '800 46px ' + FONT; var bw = ctx.measureText('Nivesguru').width;
        ctx.font = '400 28px ' + FONT; bw = Math.max(bw, ctx.measureText(C.tagline).width);
        var url = 'nivesguru.in/' + C.path, room2 = W - pad * 2 - bw - 40, us = 32;
        do { ctx.font = '600 ' + us + 'px ' + FONT; us -= 1; } while (ctx.measureText(url).width > room2 && us > 18);
        ctx.textAlign = 'right'; ctx.fillText(url, W - pad, H - foot / 2); ctx.textAlign = 'left';
    }

    function blob(cb) { cv.toBlob(cb, 'image/png'); }
    function fileName() { return C.slug + (state.name ? '-' + state.name.replace(/[^\w\u0900-\u097f\u0980-\u09ff]+/g, '-').slice(0, 30) : '') + '.png'; }

    var wSel = $('wcWish');
    wSel.innerHTML = C.wishes.map(function (x, i) { var o = document.createElement('option'); o.value = i; o.textContent = x.length > 70 ? x.slice(0, 68) + '…' : x; return o.outerHTML; }).join('');
    var dBox = $('wcDesigns');
    dBox.innerHTML = C.palettes.map(function (p, i) {
        return '<button type="button" class="wc-sw" data-i="' + i + '" aria-label="' + C.labels.design + ' ' + (i + 1) + '" style="background:linear-gradient(135deg,' + p[0] + ',' + p[1] + ')"></button>';
    }).join('');
    function mark() { [].forEach.call(dBox.children, function (b, i) { b.setAttribute('aria-pressed', i === state.design ? 'true' : 'false'); }); }
    dBox.addEventListener('click', function (e) { var b = e.target.closest('.wc-sw'); if (!b) return; state.design = +b.dataset.i; mark(); draw(); });
    wSel.addEventListener('change', function () { state.wish = +wSel.value; draw(); });
    $('wcName').addEventListener('input', function () { state.name = this.value.trim().slice(0, 40); draw(); });
    $('wcTall').addEventListener('change', function () { state.tall = this.checked; draw(); });
    $('wcDown').addEventListener('click', function () {
        blob(function (b) { var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = fileName(); document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1500); });
        track('wish_card_download', { occasion: C.slug, design: state.design, tall: state.tall });
    });
    $('wcShare').addEventListener('click', function () {
        var text = C.wishes[state.wish] + (state.name ? ' — ' + state.name : '') + '\n' + C.shareLine + ' https://nivesguru.in/' + C.path;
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
        var b = e.target.closest('.ng-copy, .ng-use'); if (!b) return;
        var li = b.closest('.ng-wish'), txt = li.querySelector('.ng-wt').textContent.trim();
        if (b.classList.contains('ng-copy')) {
            var done = function () { var o = b.textContent; b.textContent = C.labels.copied; setTimeout(function () { b.textContent = o; }, 1500); };
            if (navigator.clipboard) navigator.clipboard.writeText(txt + '\nhttps://nivesguru.in/' + C.path).then(done, function () { });
            track('wish_copy', { occasion: C.slug });
        } else {
            var i = C.wishes.indexOf(txt);
            if (i < 0) { C.wishes.push(txt); var o = document.createElement('option'); o.value = C.wishes.length - 1; o.textContent = txt.length > 70 ? txt.slice(0, 68) + '…' : txt; wSel.appendChild(o); i = C.wishes.length - 1; }
            state.wish = i; wSel.value = i; draw();
            $('wcMaker').scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
    mark();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
    draw();
})();
