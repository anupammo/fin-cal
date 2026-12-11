/*! Nivesguru 3D-style vector icons. Each icon is drawn with layered gradients, a top highlight and a soft
 * contact shadow so it reads as a tactile "3D" object. Usage: NGIcon('piggy', 56) -> SVG string. */
(function (root) {
    'use strict';
    var n = 0;
    // Colour pairs: [light, dark]
    var C = {
        blue: ['#6ea8ff', '#2848d6'], green: ['#5fe3a1', '#0f9d58'], orange: ['#ffc46b', '#ff7a1a'],
        pink: ['#ff9ec4', '#e5397a'], purple: ['#b79bff', '#6b4ce6'], gold: ['#ffe08a', '#f2a50c'],
        red: ['#ff8a80', '#e53935'], teal: ['#7eeadf', '#0d9488'], slate: ['#cbd5e1', '#64748b'], sky: ['#8fd3ff', '#1d8fe0']
    };
    function g(id, c) {
        return '<linearGradient id="' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + c[0] +
            '"/><stop offset="1" stop-color="' + c[1] + '"/></linearGradient>';
    }
    function wrap(body, defs, size, label) {
        var s = size || 48;
        return '<svg class="ng3d" width="' + s + '" height="' + s + '" viewBox="0 0 64 64" role="img" aria-label="' + (label || '') +
            '"' + (label ? '' : ' aria-hidden="true"') + '><defs>' + defs +
            '<radialGradient id="sh' + n + '" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#0b1b4a" stop-opacity=".28"/><stop offset="1" stop-color="#0b1b4a" stop-opacity="0"/></radialGradient></defs>' +
            '<ellipse cx="32" cy="58" rx="20" ry="4" fill="url(#sh' + n + ')"/>' + body + '</svg>';
    }
    var hl = function (cx, cy, rx, ry) { return '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + rx + '" ry="' + ry + '" fill="#fff" opacity=".35"/>'; };
    var ICONS = {
        piggy: function (i) {
            return [g('a' + i, C.pink) + g('b' + i, C.gold),
                '<path d="M12 33c0-10 9-17 20-17 5 0 9 1 12 4l6-3-1 8c2 2 3 5 3 8 0 6-4 11-10 13v5h-6v-3h-8v3h-6v-6c-6-3-10-7-10-12z" fill="url(#a' + i + ')"/>' +
                '<rect x="27" y="12" width="12" height="4" rx="2" fill="#b0245c" opacity=".55"/>' +
                '<circle cx="34" cy="8" r="6" fill="url(#b' + i + ')"/><text x="34" y="10.5" font-size="7" font-weight="800" text-anchor="middle" fill="#8a5a00">₹</text>' +
                '<circle cx="44" cy="29" r="2" fill="#5b1030"/>' + hl(26, 22, 9, 4)];
        },
        wallet: function (i) {
            return [g('a' + i, C.blue) + g('b' + i, C.sky),
                '<rect x="8" y="16" width="48" height="36" rx="9" fill="url(#a' + i + ')"/>' +
                '<rect x="10" y="12" width="40" height="10" rx="5" fill="url(#b' + i + ')" opacity=".9"/>' +
                '<rect x="38" y="28" width="18" height="12" rx="6" fill="#1e39b5"/><circle cx="45" cy="34" r="3" fill="#ffe08a"/>' + hl(26, 22, 14, 3.5)];
        },
        shield: function (i) {
            return [g('a' + i, C.green),
                '<path d="M32 6l20 7v14c0 13-8 22-20 27C20 49 12 40 12 27V13z" fill="url(#a' + i + ')"/>' +
                '<path d="M23 30l6 6 12-13" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + hl(26, 15, 8, 4)];
        },
        umbrella: function (i) {
            return [g('a' + i, C.purple),
                '<path d="M8 32C8 18 19 8 32 8s24 10 24 24c-3-3-6-3-8 0-3-3-6-3-8 0-3-3-6-3-8 0-3-3-6-3-8 0-3-3-6-3-8 0z" fill="url(#a' + i + ')"/>' +
                '<path d="M32 32v14a4 4 0 0 1-8 0" stroke="#94a3b8" stroke-width="3.5" fill="none" stroke-linecap="round"/>' + hl(24, 16, 10, 4)];
        },
        target: function (i) {
            return [g('a' + i, C.red) + g('b' + i, ['#fff', '#e2e8f0']),
                '<circle cx="30" cy="34" r="22" fill="url(#a' + i + ')"/><circle cx="30" cy="34" r="15" fill="url(#b' + i + ')"/>' +
                '<circle cx="30" cy="34" r="8" fill="url(#a' + i + ')"/>' +
                '<path d="M30 34L52 12" stroke="#0b1b4a" stroke-width="3.5" stroke-linecap="round"/><path d="M48 8l6 2-2 6-6-2z" fill="#f2a50c"/>' + hl(22, 22, 8, 3.5)];
        },
        flame: function (i) {
            return [g('a' + i, C.orange) + g('b' + i, C.gold),
                '<path d="M32 6c3 9 16 14 16 30a16 16 0 0 1-32 0c0-8 5-12 7-17 1 5 3 8 6 9-1-9 1-16 3-22z" fill="url(#a' + i + ')"/>' +
                '<path d="M32 30c2 5 8 7 8 14a8 8 0 0 1-16 0c0-5 4-7 5-11 1 2 2 3 3 3z" fill="url(#b' + i + ')"/>' + hl(27, 26, 4, 7)];
        },
        trophy: function (i) {
            return [g('a' + i, C.gold),
                '<path d="M18 10h28v12c0 9-6 16-14 16s-14-7-14-16z" fill="url(#a' + i + ')"/>' +
                '<path d="M18 14H10c0 8 4 12 9 12M46 14h8c0 8-4 12-9 12" stroke="#f2a50c" stroke-width="4" fill="none"/>' +
                '<rect x="28" y="38" width="8" height="8" fill="#e09400"/><rect x="20" y="46" width="24" height="8" rx="3" fill="url(#a' + i + ')"/>' +
                '<path d="M32 16l2.4 4.8 5.3.8-3.8 3.7.9 5.3-4.8-2.5-4.8 2.5.9-5.3-3.8-3.7 5.3-.8z" fill="#fff" opacity=".9"/>' + hl(26, 14, 6, 2.5)];
        },
        star: function (i) {
            return [g('a' + i, C.gold),
                '<path d="M32 6l7.6 15.6 17.2 2.5-12.4 12.1 2.9 17.1L32 45.3l-15.3 8 2.9-17.1L7.2 24.1l17.2-2.5z" fill="url(#a' + i + ')"/>' +
                '<text x="32" y="38" font-size="12" font-weight="900" text-anchor="middle" fill="#8a5a00">XP</text>' + hl(28, 20, 6, 3)];
        },
        family: function (i) {
            return [g('a' + i, C.blue) + g('b' + i, C.pink) + g('c' + i, C.gold),
                '<circle cx="20" cy="18" r="7" fill="url(#c' + i + ')"/><path d="M8 50c0-12 5-20 12-20s12 8 12 20z" fill="url(#a' + i + ')"/>' +
                '<circle cx="44" cy="18" r="7" fill="url(#c' + i + ')"/><path d="M32 50c0-12 5-20 12-20s12 8 12 20z" fill="url(#b' + i + ')"/>' +
                '<circle cx="32" cy="32" r="5" fill="url(#c' + i + ')"/><path d="M24 54c0-8 4-13 8-13s8 5 8 13z" fill="#5fe3a1"/>' + hl(18, 36, 4, 2) + hl(42, 36, 4, 2)];
        },
        chart: function (i) {
            return [g('a' + i, C.teal) + g('b' + i, C.green) + g('c' + i, C.sky),
                '<rect x="10" y="34" width="10" height="18" rx="3" fill="url(#c' + i + ')"/><rect x="24" y="26" width="10" height="26" rx="3" fill="url(#a' + i + ')"/>' +
                '<rect x="38" y="16" width="10" height="36" rx="3" fill="url(#b' + i + ')"/>' +
                '<path d="M10 28l14-10 10 6 18-14" stroke="#ff7a1a" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + hl(42, 20, 3, 2)];
        },
        coin: function (i) {
            return [g('a' + i, C.gold) + g('b' + i, ['#ffd25e', '#d48806']),
                '<ellipse cx="32" cy="38" rx="20" ry="8" fill="url(#b' + i + ')"/><rect x="12" y="24" width="40" height="14" fill="url(#b' + i + ')"/>' +
                '<ellipse cx="32" cy="24" rx="20" ry="8" fill="url(#a' + i + ')"/><text x="32" y="28" font-size="10" font-weight="900" text-anchor="middle" fill="#8a5a00">₹</text>' + hl(26, 21, 8, 2.5)];
        },
        home: function (i) {
            return [g('a' + i, C.orange) + g('b' + i, C.sky),
                '<path d="M8 30L32 10l24 20" fill="url(#a' + i + ')" stroke="#ff7a1a" stroke-width="3" stroke-linejoin="round"/>' +
                '<rect x="14" y="28" width="36" height="24" rx="4" fill="url(#b' + i + ')"/><rect x="27" y="36" width="10" height="16" rx="2" fill="#1e39b5"/>' + hl(24, 32, 6, 2.5)];
        },
        cap: function (i) {
            return [g('a' + i, C.purple),
                '<path d="M32 12L6 24l26 12 26-12z" fill="url(#a' + i + ')"/><path d="M16 30v10c0 5 7 8 16 8s16-3 16-8V30l-16 7z" fill="#6b4ce6"/>' +
                '<path d="M54 25v14" stroke="#f2a50c" stroke-width="3" stroke-linecap="round"/><circle cx="54" cy="41" r="3" fill="#f2a50c"/>' + hl(28, 20, 9, 2.5)];
        },
        check: function (i) {
            return [g('a' + i, C.green),
                '<rect x="10" y="10" width="44" height="44" rx="13" fill="url(#a' + i + ')"/>' +
                '<path d="M21 33l8 8 15-17" stroke="#fff" stroke-width="5.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + hl(26, 17, 10, 3)];
        },
        bell: function (i) {
            return [g('a' + i, C.gold),
                '<path d="M32 8c-9 0-15 7-15 16v10l-5 8h40l-5-8V24c0-9-6-16-15-16z" fill="url(#a' + i + ')"/>' +
                '<circle cx="32" cy="48" r="5" fill="#f2a50c"/>' + hl(26, 18, 5, 4)];
        },
        heart: function (i) {
            return [g('a' + i, C.red),
                '<path d="M32 52S8 38 8 22c0-7 5-12 12-12 5 0 9 3 12 7 3-4 7-7 12-7 7 0 12 5 12 12 0 16-24 30-24 30z" fill="url(#a' + i + ')"/>' +
                '<path d="M14 30h8l4-7 5 12 4-8h15" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + hl(20, 18, 5, 3)];
        },
        gift: function (i) {
            return [g('a' + i, C.pink) + g('b' + i, C.gold),
                '<rect x="10" y="24" width="44" height="28" rx="5" fill="url(#a' + i + ')"/><rect x="8" y="18" width="48" height="10" rx="4" fill="url(#a' + i + ')"/>' +
                '<rect x="28" y="18" width="8" height="34" fill="url(#b' + i + ')"/>' +
                '<path d="M32 18c-4-8-14-8-12-2 1 3 7 2 12 2zM32 18c4-8 14-8 12-2-1 3-7 2-12 2z" fill="url(#b' + i + ')"/>' + hl(20, 21, 7, 2)];
        },
        rocket: function (i) {
            return [g('a' + i, ['#f1f5f9', '#94a3b8']) + g('b' + i, C.orange),
                '<path d="M32 6c9 6 13 16 13 28l-6 8H25l-6-8c0-12 4-22 13-28z" fill="url(#a' + i + ')"/>' +
                '<circle cx="32" cy="26" r="5" fill="#2848d6"/><path d="M19 34l-7 10 9-2zM45 34l7 10-9-2z" fill="#e5397a"/>' +
                '<path d="M27 44h10l-5 12z" fill="url(#b' + i + ')"/>' + hl(28, 18, 3, 6)];
        },
        bulb: function (i) {
            return [g('a' + i, C.gold),
                '<path d="M32 6a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7a16 16 0 0 0-9-29z" fill="url(#a' + i + ')"/>' +
                '<rect x="25" y="44" width="14" height="5" rx="2" fill="#94a3b8"/><rect x="27" y="50" width="10" height="5" rx="2" fill="#64748b"/>' + hl(27, 16, 5, 5)];
        },
        receipt: function (i) {
            return [g('a' + i, ['#ffffff', '#dbe3f0']),
                '<path d="M14 8h36v46l-6-4-6 4-6-4-6 4-6-4-6 4z" fill="url(#a' + i + ')" stroke="#cbd5e1"/>' +
                '<path d="M22 20h20M22 28h20M22 36h12" stroke="#2848d6" stroke-width="3.5" stroke-linecap="round"/>' +
                '<circle cx="44" cy="40" r="8" fill="#0f9d58"/><text x="44" y="43.5" font-size="9" font-weight="900" text-anchor="middle" fill="#fff">₹</text>'];
        }
    };
    root.NGIcon = function (name, size, label) {
        var f = ICONS[name] || ICONS.coin;
        n++;
        var parts = f(n);
        return wrap(parts[1], parts[0], size, label);
    };
    root.NGIcon.names = Object.keys(ICONS);
})(window);
