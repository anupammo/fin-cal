"""VAT and service tax pages: honest content for taxes that GST replaced on 1 July 2017.

The two legacy pages were filler text that never said GST had replaced these taxes, and claimed the
calculators "ensure compliance". This keeps their URLs and calculators, and replaces the body text,
titles, labels and FAQs. Idempotent: the body is rebuilt between <!-- oldtax:body --> markers.
Run from anywhere:  python3 tools/page-generator/oldtax_rewrite.py  then  python3 tools/sync-faq-schema.py --fix vat-calculator.html service-tax-calculator.html
"""
import os
import re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MOD = '2026-12-30T10:00:00+05:30'


def card(h, body):
    return f'''        <div class="container">
            <div class="row">
                <div class="col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-4 px-md-5">
                            <h2 class="h3 my-3">{h}</h2>
{body}
                        </div>
                    </div>
                </div>
            </div>
        </div>
'''


def faqs(pairs):
    cols = ''.join(f'''                <div class="col-md-6 col-12">
                    <p>{q}</p>
                    <p class="lead fs-6">{a}</p>
                </div>
''' for q, a in pairs)
    return f'''    <section class="my-5" id="faqs">
        <div class="container">
            <h2 class="h3 my-3">Frequently asked questions</h2>
            <div class="row">
{cols}            </div>
        </div>
    </section>
'''


def inr(n):
    s = str(int(round(n)))
    if len(s) <= 3:
        return '₹' + s
    return '₹' + re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]


def ex_table(rate_rows, label):
    rows = ''.join(f'<tr><th scope="row">{inr(p)}</th><td>{r:g}%</td><td>{inr(p * r / 100)}</td><td>{inr(p * (1 + r / 100))}</td></tr>'
                   for p, r in rate_rows)
    return (f'<div class="table-responsive"><table class="table table-sm lead fs-6 align-middle">'
            f'<thead><tr><th scope="col">Price</th><th scope="col">Rate</th><th scope="col">{label}</th><th scope="col">Total</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


GST_NOTE = ('<div class="alert alert-warning my-3" role="note"><strong>{name} was replaced by GST on 1 July 2017.</strong> {extra} '
            'For anything you buy or sell today, use the <a href="/gst-calculator">GST calculator</a>.</div>')

VAT = dict(
    file='vat-calculator.html',
    title='VAT Calculator: Add VAT to a Price (and What GST Replaced in India) | Nivesguru',
    h1='VAT calculator: add VAT to a price',
    desc='Work out VAT on a price in seconds. In India, VAT was replaced by GST on 1 July 2017 except for petrol, diesel, ATF, natural gas, crude oil and alcohol. See how it works and when to use the GST calculator.',
    label='VAT',
    note=GST_NOTE.format(name='In India, VAT on most goods', extra='State VAT still applies to petrol, diesel, aviation fuel (ATF), natural gas, crude oil and alcohol for drinking, which are outside GST.'),
    body=lambda: (
        card('How VAT is worked out', f'''                            <p class="lead fs-6">VAT (value added tax) is a percentage added to the price: <b>VAT = price × rate ÷ 100</b>, and the
                                amount you pay is the price plus the VAT. To find the VAT inside a price that already includes it, use
                                <b>VAT = total × rate ÷ (100 + rate)</b>. The calculator above adds VAT to a price.</p>
                            {ex_table([(1000, 5), (10000, 5), (10000, 12.5), (100000, 14.5)], 'VAT')}
                            <p class="small text-muted mb-0">Example rates only. Before GST, Indian states charged different VAT rates (often around 5% and 12.5–14.5%),
                                so the same item could be taxed differently in two states.</p>''')
        + card('VAT in India today', '''                            <ul class="lead fs-6">
                                <li><b>Most goods:</b> VAT was one of the state taxes that GST replaced on 1 July 2017, together with central excise, service tax, entry tax and octroi.</li>
                                <li><b>Still under VAT:</b> petrol, diesel, aviation fuel, natural gas and crude oil, and alcohol for human consumption. Each state sets its own rate, which is one reason fuel prices differ between states.</li>
                                <li><b>Old bills and disputes:</b> VAT still matters for sales made before July 2017, for example in pending assessments.</li>
                                <li><b>Outside India:</b> many countries still call their sales tax VAT, for example the UK and the UAE. The formula above works for any rate.</li>
                            </ul>
                            <p class="lead fs-6 mb-0">For tax on a purchase or invoice in India today, use the <a href="/gst-calculator">GST calculator</a>.
                                Other tax tools: <a href="/income-tax-calculator">income tax</a>, <a href="/tds-calculator">TDS</a> and all <a href="/tax-calculators">tax calculators</a>.</p>''')),
    faqs=[('Is VAT still charged in India?', 'Only on a few items. GST replaced VAT on most goods from 1 July 2017. State VAT still applies to petrol, diesel, aviation fuel, natural gas, crude oil and alcohol for drinking.'),
          ('How do I calculate VAT on a price?', 'Multiply the price by the VAT rate and divide by 100, then add it to the price. For example, 5% VAT on ₹10,000 is ₹500, so you pay ₹10,500.'),
          ('How do I remove VAT from a price that includes it?', 'VAT inside the price = total × rate ÷ (100 + rate). For ₹10,500 at 5%, that is ₹500, so the price before VAT is ₹10,000.'),
          ('What is the difference between VAT and GST?', 'VAT was a state tax on goods, with different rates in each state. GST is one tax on goods and services across India, shared between the Centre and the states, with input tax credit across states.'),
          ('Does this calculator save what I enter?', 'No. The calculation runs in your browser and nothing you type is sent to us.')])

ST = dict(
    file='service-tax-calculator.html',
    title='Service Tax Calculator: Old 15% Service Tax and Today\'s GST | Nivesguru',
    h1='Service tax calculator (old 15% rate)',
    desc='Work out the old Indian service tax on a bill: 14% plus 0.5% Swachh Bharat cess plus 0.5% Krishi Kalyan cess, 15% in all. Service tax was replaced by GST on 1 July 2017; use the GST calculator for bills today.',
    label='Service tax',
    note=GST_NOTE.format(name='Service tax', extra='Use this calculator only for bills dated before July 2017, for example to check an old invoice or a pending dispute.'),
    body=lambda: (
        card('How the old service tax was worked out', f'''                            <p class="lead fs-6">From 1 June 2016 until GST, service tax was <b>15% of the bill value</b>: 14% service tax, 0.5%
                                Swachh Bharat cess and 0.5% Krishi Kalyan cess. <b>Service tax = bill × 15 ÷ 100.</b> Earlier the rate was lower
                                (14% from June 2015, 14.5% with Swachh Bharat cess from November 2015, and 12.36% before that).</p>
                            {ex_table([(1000, 15), (10000, 15), (100000, 15), (100000, 14.5)], 'Service tax')}
                            <p class="small text-muted mb-0">Some services were taxed on a reduced value under abatement rules, so the tax on an old bill
                                can be lower than 15% of the full amount. Check the invoice.</p>''')
        + card('Service tax and GST', '''                            <ul class="lead fs-6">
                                <li><b>When it ended:</b> service tax was replaced by GST on 1 July 2017. Services today carry GST, most commonly at 18%.</li>
                                <li><b>Who paid it:</b> the service provider charged it on the bill and paid it to the Centre. Small providers below ₹10 lakh of yearly turnover were exempt.</li>
                                <li><b>Why it can still matter:</b> old invoices, refunds and pending cases from before July 2017 still use service tax rules.</li>
                            </ul>
                            <p class="lead fs-6 mb-0">For a bill today, use the <a href="/gst-calculator">GST calculator</a>. Other tax tools:
                                <a href="/income-tax-calculator">income tax</a>, <a href="/tds-calculator">TDS</a> and all <a href="/tax-calculators">tax calculators</a>.</p>''')),
    faqs=[('Is service tax still charged in India?', 'No. Service tax was replaced by GST on 1 July 2017. Services now carry GST, most often at 18%.'),
          ('What was the last service tax rate?', '15% from 1 June 2016: 14% service tax, 0.5% Swachh Bharat cess and 0.5% Krishi Kalyan cess.'),
          ('How do I calculate service tax on an old bill?', 'Multiply the bill value by 15 and divide by 100 for bills from June 2016 to June 2017. For ₹10,000 that is ₹1,500. Some services were taxed on a reduced value, so check the invoice.'),
          ('What replaced service tax?', 'GST. It taxes goods and services together, and the GST charged on business purchases can be set off against the GST you collect.'),
          ('Does this calculator save what I enter?', 'No. The calculation runs in your browser and nothing you type is sent to us.')])


for P in (VAT, ST):
    f = P['file']
    s = open(f, encoding='utf-8').read()
    # body: everything from the first content <section> after the header up to the internal-links section
    if '<!-- oldtax:body -->' in s:
        s = re.sub(r'<!-- oldtax:body -->.*?<!-- /oldtax:body -->\n', '@@BODY@@', s, flags=re.S)
    else:
        i = s.index('    </header>\n') + len('    </header>\n')
        j = s.index('    <section class="internal-links')
        s = s[:i] + '@@BODY@@' + s[j:]
    body = ('<!-- oldtax:body -->\n    <section class="mt-4">\n' + card('Before you start', '                            ' + P['note'])
            + P['body']() + '    </section>\n' + faqs(P['faqs']) + '<!-- /oldtax:body -->\n')
    s = s.replace('@@BODY@@', body, 1)
    # titles and descriptions
    t, d = P['title'], P['desc']
    s = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t, s, count=1)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*', lambda m: m.group(1) + t, s, count=1)
    s = re.sub(r'(<meta name="description"\s+content=")[^"]*', lambda m: m.group(1) + d, s, count=1)
    s = re.sub(r'(<meta property="og:description"\s+content=")[^"]*', lambda m: m.group(1) + d, s, count=1)
    s = re.sub(r'(<meta name="twitter:description"\s+content=")[^"]*', lambda m: m.group(1) + d, s, count=1)
    s = re.sub(r'("headline": ")[^"]*', lambda m: m.group(1) + P['h1'][0].upper() + P['h1'][1:], s, count=1)
    s = re.sub(r'(<h1 class="lead fs-3 mb-(?:5 px-5|2)">).*?(</h1>)', lambda m: m.group(1) + P['h1'][0].upper() + P['h1'][1:] + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MOD}"', s)
    # calculator: correct labels, and show a real result on load instead of the placeholder ₹5400
    s = s.replace("<td>Total GST</td>", f"<td>{P['label']}</td>").replace('["Total Investment", "Total Interest"]', f'["Price", "{P["label"]}"]')
    s = s.replace('new Chart("myChart", {', 'window.ngChart && window.ngChart.destroy(); window.ngChart = new Chart("myChart", {', 1) if 'window.ngChart' not in s else s
    if 'oldtax:onload' not in s:
        s = s.replace('        function calculateTax() {', '        window.addEventListener("load", function () { calculateTax(); }); /* oldtax:onload */\n        function calculateTax() {', 1)
    open(f, 'w', encoding='utf-8').write(s)
    print(f, 'ok')
