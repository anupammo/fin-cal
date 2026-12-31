#!/usr/bin/env python3
"""Contact sheets for share images: python3 tools/og/contact_sheet.py OUT.png [--square] img1.jpg img2.jpg ...
--square shows the centred 630x630 crop that WhatsApp/Telegram use for small thumbnails."""
import os, sys
from PIL import Image, ImageDraw
args = sys.argv[1:]
out = args.pop(0)
square = '--square' in args
files = [a for a in args if a != '--square']
tw, th = (300, 300) if square else (600, 315)
cols = 5 if square else 3
rows = (len(files) + cols - 1) // cols
pad, lab = 12, 22
sheet = Image.new('RGB', (cols * (tw + pad) + pad, rows * (th + lab + pad) + pad), '#d9dce3')
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB')
    if square:
        im = im.crop((285, 0, 915, 630))
    im = im.resize((tw, th), Image.LANCZOS)
    x, y = pad + (i % cols) * (tw + pad), pad + (i // cols) * (th + lab + pad)
    sheet.paste(im, (x, y + lab))
    d.text((x, y + 4), '/'.join(f.split('/')[-2:])[:70], fill='#111')
sheet.save(out)
print(out, sheet.size)
