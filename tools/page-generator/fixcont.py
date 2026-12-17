"""Join 24-space continuation lines inside string literals (authoring convenience)."""
import re, sys
for f in sys.argv[1:]:
    s = open(f).read(); n = re.sub(r'\n {24}(?=\S)', ' ', s)
    if n != s: open(f, 'w').write(n); print('joined', f)
