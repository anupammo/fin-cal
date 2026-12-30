/* Nivesguru shared calculator helpers (tax, formatting). Tax rules: tools/page-generator/tax_rules.py. */
(function (root) {
    'use strict';

    function inr(v) {
        v = Math.round(Number(v) || 0);
        return '₹ ' + v.toLocaleString('en-IN');
    }

    function val(id) {
        var el = document.getElementById(id);
        if (!el) return 0;
        var n = parseFloat(String(el.value).replace(/,/g, ''));
        return isFinite(n) && n > 0 ? n : 0;
    }

    // Tax on income using [upperLimit, rate] slabs. Returns {tax, rows}.
    function slabTax(income, slabs) {
        var tax = 0, lower = 0, rows = [];
        for (var i = 0; i < slabs.length; i++) {
            var upper = slabs[i][0], rate = slabs[i][1];
            if (income > lower) {
                var part = Math.min(income, upper) - lower;
                var t = part * rate;
                rows.push({ from: lower, to: upper, rate: rate, amount: part, tax: t });
                tax += t;
            }
            lower = upper;
        }
        return { tax: tax, rows: rows };
    }

    // Tax rules: window.NG_TAX from /assets/js/tax-rules.js when the page loads it, else this copy.
    // Both are written by tools/page-generator/tax_apply.py from tools/page-generator/tax_rules.py.
    // <taxrules:fallback> generated, do not edit by hand
    var FALLBACK = {"fy":"2026-27","ay":"2027-28","newSlabs":[[400000,0.0],[800000,0.05],[1200000,0.1],[1600000,0.15],[2000000,0.2],[2400000,0.25],[null,0.3]],"oldSlabs":[[250000,0.0],[500000,0.05],[1000000,0.2],[null,0.3]],"oldExempt":{"normal":250000,"senior":300000,"super":500000},"std":{"new":75000,"old":50000},"rebate":{"new":{"limit":1200000,"max":60000,"marginal":true},"old":{"limit":500000,"max":12500,"marginal":false}},"cess":0.04,"surcharge":[[5000000,0.1,0.1],[10000000,0.15,0.15],[20000000,0.25,0.25],[50000000,0.25,0.37]],"limits":{"c80":150000,"ccd1b":50000,"d80Self":25000,"d80SelfSenior":50000,"d80Parents":25000,"d80ParentsSenior":50000,"homeLoan":200000,"profTax":2500},"advance":{"due":["2026-06-15","2026-09-15","2026-12-15","2027-03-15"],"pct":[0.15,0.45,0.75,1.0],"safe":[0.12,0.36,0.75,1.0],"months":[3,3,3,1],"presumptive":[0,0,0,1.0],"threshold":10000,"interest":0.01,"fyEnd":"2027-03-31","labels":{"en":["15 June 2026","15 September 2026","15 December 2026","15 March 2027"],"hi":["15 जून 2026","15 सितंबर 2026","15 दिसंबर 2026","15 मार्च 2027"],"bn":["15 জুন 2026","15 সেপ্টেম্বর 2026","15 ডিসেম্বর 2026","15 মার্চ 2027"]}}};
    // </taxrules:fallback>

    function rules() {
        var t = root.NG_TAX;
        return (t && t.newSlabs && t.oldSlabs) ? t : FALLBACK;
    }

    function toSlabs(list) {
        return list.map(function (s) { return [s[0] === null ? Infinity : s[0], s[1]]; });
    }

    var NEW_SLABS = toSlabs(rules().newSlabs);

    function oldSlabs(ageGroup) {
        var R = rules(), ex = R.oldExempt;
        var exempt = ageGroup === 'super' ? ex['super'] : (ageGroup === 'senior' ? ex.senior : ex.normal);
        return [[exempt, 0]].concat(toSlabs(R.oldSlabs).filter(function (s) { return s[0] > exempt; }));
    }

    // Surcharge with marginal relief. baseTaxFn(income) gives tax after rebate, before surcharge.
    function surcharge(income, tax, regime, baseTaxFn) {
        var bands = rules().surcharge, col = regime === 'new' ? 1 : 2;
        var rate = 0, threshold = 0, prevRate = 0;
        for (var i = 0; i < bands.length; i++) {
            if (income > bands[i][0]) { prevRate = rate; rate = bands[i][col]; threshold = bands[i][0]; }
        }
        if (!rate) return 0;
        var sc = tax * rate;
        // Marginal relief: extra (tax + surcharge) over the threshold cannot exceed the extra income.
        var atThreshold = baseTaxFn(threshold);
        var limit = atThreshold * (1 + prevRate) + (income - threshold);
        if (tax + sc > limit) sc = Math.max(0, limit - tax);
        return sc;
    }

    /*
     * opts: { gross, other, salaried, ageGroup: 'normal'|'senior'|'super',
     *         ded80C, ded80D, hra, homeLoan, nps1B, otherDed, employerNps, profTax }
     */
    function computeTax(regime, o) {
        var R = rules(), L = R.limits;
        var gross = (o.gross || 0) + (o.other || 0);
        var stdDed, deductions, slabs;
        if (regime === 'new') {
            stdDed = o.salaried ? Math.min(R.std['new'], o.gross || 0) : 0;
            deductions = (o.employerNps || 0);
            slabs = toSlabs(R.newSlabs);
        } else {
            stdDed = o.salaried ? Math.min(R.std.old, o.gross || 0) : 0;
            deductions = Math.min(o.ded80C || 0, L.c80) + (o.ded80D || 0) + (o.hra || 0) +
                Math.min(o.homeLoan || 0, L.homeLoan) + Math.min(o.nps1B || 0, L.ccd1b) +
                (o.otherDed || 0) + (o.employerNps || 0) + Math.min(o.profTax || 0, L.profTax);
            slabs = oldSlabs(o.ageGroup);
        }
        var taxable = Math.max(0, gross - stdDed - deductions);
        var reb = R.rebate[regime === 'new' ? 'new' : 'old'];

        function afterRebate(inc) {
            var t = slabTax(inc, slabs).tax;
            if (inc <= reb.limit) return Math.max(0, t - reb.max);
            return reb.marginal ? Math.min(t, inc - reb.limit) : t; // marginal relief just above the rebate limit
        }

        var slab = slabTax(taxable, slabs);
        var tax = afterRebate(taxable);
        var rebate = slab.tax - tax;
        var sc = surcharge(taxable, tax, regime, afterRebate);
        var cess = (tax + sc) * R.cess;
        var total = Math.round(tax + sc + cess);
        return {
            regime: regime, grossIncome: gross, stdDeduction: stdDed, deductions: deductions,
            taxable: taxable, slabTax: slab.tax, rows: slab.rows, rebate: rebate,
            surcharge: sc, cess: cess, total: total,
            effectiveRate: gross > 0 ? total / gross * 100 : 0
        };
    }

    // Keeps number boxes and sliders (data-sync="otherId") in step and recalculates on every change.
    function bind(onChange) {
        var els = document.querySelectorAll('.ng-calc input, .ng-calc select');
        Array.prototype.forEach.call(els, function (el) {
            var handler = function () {
                if (el.dataset.sync) {
                    var other = document.getElementById(el.dataset.sync);
                    if (other) other.value = el.value;
                }
                onChange();
            };
            el.addEventListener('input', handler);
            el.addEventListener('change', handler);
        });
        onChange();
    }

    function setText(id, text) {
        var el = document.getElementById(id);
        if (el) el.textContent = text;
    }

    function setHTML(id, html) {
        var el = document.getElementById(id);
        if (el) el.innerHTML = html;
    }

    root.NG = {
        inr: inr, val: val, slabTax: slabTax, computeTax: computeTax, NEW_SLABS: NEW_SLABS,
        oldSlabs: oldSlabs, rules: rules, bind: bind, setText: setText, setHTML: setHTML
    };
    if (typeof module !== 'undefined') module.exports = root.NG;
})(typeof window !== 'undefined' ? window : globalThis);
