# Builds the real generator / Scan result screens for the QR chat Short, one pair per message, with the
# message typed in the field, its QR code on the generator and the message on the Scan result sheet.
# Same method as found_screens.py. Run with the kvenv python (segno), then the node step it prints.
import json, os, segno
MSGS = {"chat1": "Lunch at 1? 🍕", "chat2": "Yes! Gate 2 at 1 👍"}
os.makedirs('build', exist_ok=True)
head = ('<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400&display=block" rel="stylesheet"><style>body{margin:0}'
        '.w{position:relative;width:1080px;height:2104px}.w img{position:absolute;left:0;top:0}.t{position:absolute;font:400 45px/70px Inter;color:#1B2033;background:#F1E9DE}</style></head><body><div class="w">')
SHARE = ('<div style="position:absolute;left:485px;top:1330px;width:110px;height:110px;border-radius:50%;background:#E8500F;display:grid;place-items:center">'
         '<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg></div>')
out = {}
for key, text in MSGS.items():
    q = segno.make(text, error='h', micro=False)
    M = [[1 if v else 0 for v in row] for row in q.matrix]
    out[key] = {"text": text, "m": M}
    n = len(M); cell = 820 / n
    svg = "".join(f'<rect x="{x*cell:.2f}" y="{y*cell:.2f}" width="{cell+.6:.2f}" height="{cell+.6:.2f}"/>' for y, r in enumerate(M) for x, v in enumerate(r) if v)
    gen = head + f'''<img src="../src/real/qr-generator.png"><div class="t" style="left:100px;top:298px;width:880px;height:150px;padding:8px 12px;box-sizing:border-box">{text}</div>
<div style="position:absolute;left:100px;top:960px;width:880px;height:860px;background:#fff"></div>
<svg style="position:absolute;left:130px;top:975px" width="820" height="820" viewBox="0 0 820 820">{svg}</svg>{SHARE}</div></body></html>'''
    res = head + f'''<img src="../src/real/qr-scan-result.png"><div class="t" style="left:30px;top:1528px;width:1000px;height:130px;padding:0 14px;font-size:44px;line-height:68px">{text}</div></div></body></html>'''
    open(f'build/{key}-gen.html', 'w').write(gen); open(f'build/{key}-res.html', 'w').write(res)
json.dump(out, open('src/qr-chat.json', 'w'), ensure_ascii=False)
print("ok", {k: len(v["m"]) for k, v in out.items()})
