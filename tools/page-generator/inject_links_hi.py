"""Add the Hindi income tax and 80C pages to the Finance menu on all Hindi pages. Safe to re-run."""
import glob, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
anchor = '<li><a class="dropdown-item" href="emi-calculator-online">EMI कैलकुलेटर</a></li>'
items = ('<li><a class="dropdown-item" href="income-tax-calculator">इनकम टैक्स कैलकुलेटर</a></li>\n'
         '                                    <li><a class="dropdown-item" href="80c-tax-saving-calculator">80C टैक्स बचत प्लानर</a></li>\n'
         '                                    ')
n = 0
for f in glob.glob('hi/*.html'):
    h = open(f, encoding='utf-8', newline='').read()
    if anchor in h and 'dropdown-item" href="80c-tax-saving-calculator"' not in h:
        h = h.replace(anchor, items + anchor, 1)
        open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
print('hi menus updated', n)
