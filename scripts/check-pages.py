#!/usr/bin/env python3
"""Check a built GitHub Pages folder (default _site) before it goes live.

- Required files are there (index, 404, offline page, CNAME, sitemap, robots, ads.txt, service worker).
- No source or working files slipped in.
- Every internal link and asset on every page resolves the way GitHub Pages serves it:
  /ppf-calculator -> ppf-calculator.html, /hi/ -> hi/index.html, /x.png -> x.png.
- Every URL in the service worker's pre-cache list resolves.
Exits 1 on any problem.
"""
import os, re, sys
from urllib.parse import urlsplit, unquote

root = sys.argv[1] if len(sys.argv) > 1 else "_site"
problems = []

def resolves(path):
    p = unquote(path).lstrip("/")
    full = os.path.join(root, p)
    if p == "" or path.endswith("/"):
        return os.path.isfile(os.path.join(full, "index.html"))
    if os.path.isfile(full):
        return True
    if os.path.isdir(full) and os.path.isfile(os.path.join(full, "index.html")):
        return True
    return os.path.isfile(full + ".html")

for f in ["index.html", "404.html", "offline.html", "CNAME", ".nojekyll", "sitemap.xml",
          "robots.txt", "ads.txt", "manifest.json", "serviceWorker.js", "hi/index.html", "bn/index.html"]:
    if not os.path.isfile(os.path.join(root, f)):
        problems.append("missing required file: " + f)

cname = open(os.path.join(root, "CNAME")).read().strip() if os.path.isfile(os.path.join(root, "CNAME")) else ""
if cname != "nivesguru.in":
    problems.append("CNAME should be nivesguru.in, found %r" % cname)

for bad in ["src", "tools", "scripts", "docs", ".github", ".claude", "node_modules", "undefined",
            "package.json", "eleventy.config.js", "README.md"]:
    if os.path.exists(os.path.join(root, bad)):
        problems.append("source/working file published: " + bad)
for dp, _, fs in os.walk(root):
    for n in fs:
        if n.endswith(".md"):
            problems.append("Markdown file published: " + os.path.relpath(os.path.join(dp, n), root))

attr = re.compile(r'(?:href|src)\s*=\s*"([^"]+)"', re.I)
pages = 0
for dp, _, fs in os.walk(root):
    for n in fs:
        if not n.endswith(".html"):
            continue
        pages += 1
        rel = os.path.relpath(os.path.join(dp, n), root)
        html = open(os.path.join(dp, n), encoding="utf-8", errors="replace").read()
        html = re.sub(r"<script\b[^>]*>(?!\s*</script>).*?</script>", "", html, flags=re.S | re.I)
        for url in set(attr.findall(html)):
            u = urlsplit(url)
            if u.scheme or u.netloc:
                if u.netloc in ("nivesguru.in", "www.nivesguru.in"):
                    path = u.path or "/"
                else:
                    continue
            else:
                if not u.path or url.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
                    continue
                path = u.path if u.path.startswith("/") else "/" + os.path.normpath(
                    os.path.join(os.path.dirname(rel), u.path)).replace(os.sep, "/")
                if u.path.endswith("/") and not path.endswith("/"):
                    path += "/"
            if not resolves(path):
                problems.append("%s: broken link %s" % (rel, url))

sw = open(os.path.join(root, "serviceWorker.js")).read() if os.path.isfile(os.path.join(root, "serviceWorker.js")) else ""
m = re.search(r"const CORE = \[(.*?)\]", sw, re.S)
for url in re.findall(r"'([^']+)'", m.group(1) if m else ""):
    if not resolves(urlsplit(url).path):
        problems.append("serviceWorker.js pre-caches a URL that does not exist: " + url)

for p in problems:
    print("  x " + p)
print("Checked %d pages in %s: %s" % (pages, root, "%d problem(s)" % len(problems) if problems else "all good"))
sys.exit(1 if problems else 0)
