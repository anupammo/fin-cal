"""Add the Bengali 80C planner to the Finance menu on all Bengali pages, after the income tax calculator. Safe to re-run."""
import glob, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
anchor = '<li><a class="dropdown-item" href="income-tax-calculator">আয়কর ক্যালকুলেটর</a></li>'
item = '\n                                    <li><a class="dropdown-item" href="80c-tax-saving-calculator">80C কর সাশ্রয় প্ল্যানার</a></li>'
n = 0
for f in sorted(glob.glob('bn/*.html')):
    h = open(f, encoding='utf-8', newline='').read()
    if anchor in h and 'dropdown-item" href="80c-tax-saving-calculator"' not in h:
        h = h.replace(anchor, anchor + item, 1)
        open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
print('bn menus updated', n)
