# Builds src/real/found-generator.png and found-result.png: the real QR generator and Scan result screens
# with the field text, the QR code and the result text swapped for the "If found, please call" dummy
# details. Layout, colours and type match the originals. Run with the kvenv python (needs segno), then
# node shoot (see the end of this file) renders the PNGs.
import json, segno
TEXT = "If found, please call: +91 00000 00000"
q = segno.make(TEXT, error='h', micro=False)
M = [[1 if v else 0 for v in row] for row in q.matrix]
json.dump({"text": TEXT, "m": M}, open('src/qr-found.json', 'w'))
n = len(M); cell = 820 / n
svg = "".join(f'<rect x="{x*cell:.2f}" y="{y*cell:.2f}" width="{cell+.6:.2f}" height="{cell+.6:.2f}"/>' for y, r in enumerate(M) for x, v in enumerate(r) if v)
head = '<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400&display=block" rel="stylesheet"><style>body{margin:0}.w{position:relative;width:1080px;height:2104px}.w img{position:absolute;left:0;top:0}.t{position:absolute;font:400 45px/70px Inter;color:#1B2033;background:#F1E9DE}</style></head><body><div class="w">'
gen = head + f'''<img src="../src/real/qr-generator.png"><div class="t" style="left:100px;top:298px;width:880px;height:150px;padding:8px 12px;box-sizing:border-box">If found, please call:<br>+91 00000 00000</div>
<div style="position:absolute;left:100px;top:960px;width:880px;height:860px;background:#fff"></div>
<svg style="position:absolute;left:130px;top:975px" width="820" height="820" viewBox="0 0 820 820">{svg}</svg>
<div style="position:absolute;left:485px;top:1330px;width:110px;height:110px;border-radius:50%;background:#E8500F;display:grid;place-items:center"><svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg></div></div></body></html>'''
res = head + '''<img src="../src/real/qr-scan-result.png"><div class="t" style="left:30px;top:1528px;width:1000px;height:130px;padding:0 14px;font-size:44px;line-height:68px">If found, please call:<br>+91 00000 00000</div></div></body></html>'''
import os; os.makedirs('build', exist_ok=True)
open('build/found-gen.html', 'w').write(gen); open('build/found-res.html', 'w').write(res)
print(n, "modules")
