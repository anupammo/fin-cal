"""Build every PAGES entry from the given content modules: python3 build_pages.py rc_invest rc_bank ..."""
import sys, importlib
from base import page
only = {a[5:] for a in sys.argv[1:] if a.startswith('only=')}
for m in [a for a in sys.argv[1:] if not a.startswith('only=')]:
    for p in importlib.import_module(m).PAGES:
        if only and f"{p['lang']}/{p['slug']}" not in only:
            continue
        page(p); print('built', p['lang'] + '/' + p['slug'])
