"""Make the light WebP copies of each banner that the /blog/ cards use.

Usage, from the repo root:  python3 marketing/banners/thumbs.py
Reads docs/assets/blog/<slug>.jpg and writes <slug>-640.webp and
<slug>-1200.webp next to it. Safe to rerun; it only rewrites files.
"""
import glob, os
from PIL import Image

for jpg in sorted(glob.glob('docs/assets/blog/*.jpg')):
    base = jpg[:-4]
    im = Image.open(jpg).convert('RGB')
    for w in (640, 1200):
        out = f'{base}-{w}.webp'
        im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(out, 'WEBP', quality=80, method=6)
        print(out, os.path.getsize(out) // 1024, 'KB')
