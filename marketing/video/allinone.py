# "All-in-one scanner" Short (1080x1920): python3 allinone.py
# Six single-purpose apps merge into Scannera, then each tool gets ~2 s with its own effect.
# Follows the Shorts v2 rules in shorts_v2.py: hook on screen at frame 0, hard cuts, brand at the end,
# text inside y 200..1450 and clear of the right-hand Shorts buttons.
import json, os, random

NAME = "short-all-in-one"
DUR = json.load(open('vo/durations.json')).get(NAME, []) if os.path.exists('vo/durations.json') else []
LEAD, TAIL = 0.2, 0.45
BASE = [3.0, 2.2, 2.4, 2.4, 2.2, 2.2, 2.4, 2.4, 2.4, 3.4, 3.2]
L = [round(max(b, LEAD + x + TAIL), 2) for b, x in zip(BASE, DUR or [0] * len(BASE))]
ST = [0.0]
for x in L[:-1]: ST.append(round(ST[-1] + x, 2))
TOTAL = round(ST[-1] + L[-1], 2)
UI = "../../docs/assets/ui/"
ICON = "../../docs/assets/icon.png"

BARCODE_SVG = '<svg viewBox="0 0 24 24" width="1em" height="1em"><path fill="currentColor" d="M2 4h2v16H2zm3 0h1v16H5zm2 0h3v16H7zm4 0h1v16h-1zm3 0h2v16h-2zm3 0h1v16h-1zm2 0h3v16h-3z"/></svg>'
# The seven tools, in the order they're shown. (glyph, short label, title, kicker, pro?)
TOOLS = [
    ("📄", "Scan", "Scan to PDF", "Document scanner", False),
    ("🔤", "Text", "Copy text<br>from photos", "Text recognition (OCR)", False),
    ("📷", "QR", "Scan QR codes", "QR scanner", False),
    (BARCODE_SVG, "Barcode", "…and barcodes", "Barcode scanner", False),
    ("🔳", "Make QR", "Create QR codes", "QR generator", True),
    ("💧", "Watermark", "Your own<br>watermark", "Custom watermark", True),
    ("✍️", "Sign", "Sign &amp; edit PDFs", "PDF editor", True),
]
# The six separate apps of the hook (glyph, label, gradient)
APPS = [("📷", "QR Scanner", "#3B82F6,#1D4ED8"), (BARCODE_SVG, "Barcode", "#10B981,#047857"),
        ("📄", "Doc Scanner", "#F59E0B,#B45309"), ("🔳", "QR Maker", "#8B5CF6,#6D28D9"),
        ("💧", "Watermark", "#06B6D4,#0E7490"), ("🔤", "Text Scan", "#EC4899,#BE185D")]
APP_POS = [(150 + c * 290, 640 + r * 360) for r in range(2) for c in range(3)]  # tile top-left

CSS = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;700;800&family=Playfair+Display:wght@800&display=block" rel="stylesheet">
<link rel="stylesheet" href="common.css"><style>
:root{--w:1080px;--h:1920px}
body{background:var(--navy);perspective:1400px}
.orb{position:absolute;border-radius:50%;filter:blur(120px);opacity:.55}
.o1{width:900px;height:900px;left:-300px;top:-200px;background:#1E3A8A;animation:drift1 12s ease-in-out infinite alternate}
.o2{width:800px;height:800px;right:-320px;bottom:120px;background:#9A3412;animation:drift2 10s ease-in-out infinite alternate}
@keyframes drift1{to{transform:translate(260px,380px)}}@keyframes drift2{to{transform:translate(-240px,-420px)}}
.scene{position:absolute;inset:0;opacity:0;animation:on 1ms linear var(--s) forwards,off 1ms linear var(--e) forwards}
.scene.first{opacity:1;animation:off 1ms linear var(--e) forwards}
.scene.last{animation:on 1ms linear var(--s) forwards}
@keyframes on{to{opacity:1}}@keyframes off{to{opacity:0}}
.punch{position:absolute;inset:0;animation:punch .35s cubic-bezier(.2,.8,.2,1) var(--s) both}
@keyframes punch{from{transform:scale(1.1)}to{transform:none}}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none;z-index:20;animation:flash .3s ease-out var(--s) both}
@keyframes flash{0%{opacity:.45}100%{opacity:0}}
.up{animation:up .45s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
.pop{animation:pop .5s cubic-bezier(.34,1.56,.64,1) var(--d) both}
@keyframes pop{from{transform:scale(0)}to{transform:scale(1)}}
h1,h2{position:absolute;left:50px;right:50px;text-align:center;font-family:"Playfair Display";font-weight:800;color:var(--cream)}
h1{top:250px;font-size:120px;line-height:1.02}
h1 em,h2 em{font-style:normal;color:var(--orange2)}
h2{top:300px;font-size:104px;line-height:1.03}
.sheen{background:linear-gradient(100deg,var(--cream) 40%,#FFD6BF 50%,var(--cream) 60%) 0 0/300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:sheen 1.4s ease var(--d) both}
@keyframes sheen{from{background-position:100% 0}to{background-position:0 0}}
.kick{position:absolute;left:0;right:0;top:220px;text-align:center;font:800 34px Inter;letter-spacing:.16em;text-transform:uppercase;color:var(--orange2)}
.pro{display:inline-block;vertical-align:middle;margin-left:16px;font:800 34px Inter;letter-spacing:.1em;padding:10px 22px;border-radius:999px;background:var(--orange2);color:var(--navy);position:relative;top:-10px}
/* hook: six separate apps */
.app{position:absolute;width:230px;display:flex;flex-direction:column;align-items:center;gap:18px}
.tile{width:230px;height:230px;border-radius:58px;display:grid;place-items:center;font-size:120px;color:#fff;box-shadow:0 24px 50px rgba(0,0,0,.45);position:relative}
.tile .badge{position:absolute;right:-14px;top:-14px;min-width:66px;height:66px;border-radius:33px;background:#EF4444;color:#fff;font:800 36px Inter;display:grid;place-items:center;border:5px solid var(--navy)}
.app span{font:700 36px Inter;color:#D8D3CA;white-space:nowrap}
.jig{animation:jig .32s ease-in-out infinite alternate}
@keyframes jig{from{transform:rotate(-3.5deg)}to{transform:rotate(3.5deg)}}
.sub{position:absolute;left:60px;right:60px;top:1390px;text-align:center;font:700 56px Inter;color:#D8D3CA}
/* merge */
.fly{animation:fly .6s cubic-bezier(.6,0,.4,1) var(--d) both}
@keyframes fly{to{transform:translate(var(--dx),var(--dy)) scale(.15) rotate(200deg);opacity:0}}
.ring{position:absolute;left:540px;top:900px;width:20px;height:20px;margin:-10px;border-radius:50%;border:10px solid var(--orange2);opacity:0;animation:ring .8s ease-out var(--d) both}
@keyframes ring{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(60)}}
.spark{position:absolute;left:540px;top:900px;width:18px;height:18px;margin:-9px;border-radius:50%;background:#FFD6BF;opacity:0;animation:spark .8s ease-out var(--d) both}
@keyframes spark{0%{opacity:1;transform:none}100%{opacity:0;transform:translate(var(--x),var(--y)) scale(.3)}}
.bigicon{position:absolute;left:540px;top:900px;width:300px;height:300px;margin:-150px;border-radius:70px;box-shadow:0 0 120px rgba(255,122,51,.55),0 30px 60px rgba(0,0,0,.5)}
.halo{animation:pop .55s cubic-bezier(.34,1.56,.64,1) var(--d) both,glow 1.2s ease-in-out calc(var(--d) + .55s) infinite alternate}
@keyframes glow{to{box-shadow:0 0 200px rgba(255,122,51,.85),0 30px 60px rgba(0,0,0,.5)}}
/* feature scenes */
.stage{position:absolute;left:0;right:0;top:560px;height:800px;display:flex;justify-content:center;align-items:center}
.swing{animation:swing .6s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes swing{from{transform:translateX(320px) rotateY(48deg) rotateZ(8deg) scale(.85);opacity:0}to{transform:rotateY(-10deg) rotateZ(-2deg)}}
.phone{width:390px;height:780px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);position:relative;overflow:hidden}
.phone>img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:47px;display:block}
.laser{position:absolute;left:14px;right:14px;height:8px;top:20%;border-radius:4px;background:#FF7A33;box-shadow:0 0 30px 10px rgba(255,122,51,.6);animation:laser 1.1s ease-in-out var(--d) infinite alternate}
@keyframes laser{from{top:12%}to{top:86%}}
.hl{position:absolute;height:26px;border-radius:6px;background:rgba(59,130,246,.38);transform-origin:left;animation:hl .35s ease-out var(--d) both}
@keyframes hl{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.toast{position:absolute;left:0;right:0;margin:0 auto;width:max-content;bottom:60px;white-space:nowrap;font:800 40px Inter;background:#22C55E;color:#fff;padding:22px 40px;border-radius:999px;box-shadow:0 20px 40px rgba(0,0,0,.4)}
.corners{position:absolute;left:24%;top:42%;width:52%;height:24%;animation:lock .5s ease-out var(--d) both}
.corners i{position:absolute;width:70px;height:70px;border:10px solid #22C55E}
.corners i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0;border-radius:18px 0 0 0}
.corners i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0;border-radius:0 18px 0 0}
.corners i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0;border-radius:0 0 0 18px}
.corners i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0;border-radius:0 0 18px 0}
@keyframes lock{from{transform:scale(1.5);opacity:0}to{transform:none;opacity:1}}
.card{background:#fff;border-radius:44px;box-shadow:0 50px 90px rgba(0,0,0,.55);position:relative;overflow:hidden}
.bars{position:absolute;left:60px;right:60px;top:70px;height:330px}
.hlaser{position:absolute;top:50px;bottom:150px;width:8px;background:#EF4444;box-shadow:0 0 30px 12px rgba(239,68,68,.55);animation:hlaser .9s ease-in-out var(--d) 2 alternate both}
@keyframes hlaser{from{left:40px}to{left:calc(100% - 48px)}}
.digits{position:absolute;left:0;right:0;bottom:50px;text-align:center;font:800 56px Inter;letter-spacing:.12em;color:#0A1022}
.qr{position:absolute;left:55px;top:55px}
.qr i{position:absolute;width:17px;height:17px;background:#0A1022;animation:pop .3s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.qrurl{position:absolute;left:0;right:0;bottom:36px;text-align:center;font:800 40px Inter;color:#C2410C}
.paper{position:absolute;inset:0;background:url(src/scan-page.png) center/cover}
.stamp{position:absolute;left:50%;top:50%;font:800 66px Inter;letter-spacing:.08em;color:rgba(194,65,12,.55);white-space:nowrap;animation:stamp .45s cubic-bezier(.3,1.6,.6,1) var(--d) both}
@keyframes stamp{from{transform:translate(-50%,-50%) rotate(-32deg) scale(2.4);opacity:0}to{transform:translate(-50%,-50%) rotate(-32deg) scale(1);opacity:1}}
.sig{position:absolute;left:40px;right:40px;bottom:150px;height:200px}
.sig path{fill:none;stroke:#1D4ED8;stroke-width:9;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1400;stroke-dashoffset:1400;animation:draw 1s ease-in-out var(--d) both}
@keyframes draw{to{stroke-dashoffset:0}}
/* tool tray */
.tray{position:absolute;left:90px;right:150px;top:1420px;display:flex;justify-content:space-between}
.chip{width:100px;height:100px;border-radius:30px;display:grid;place-items:center;font-size:52px;color:#fff;background:rgba(250,246,239,.07);border:3px solid rgba(250,246,239,.12);opacity:.35;position:relative}
.chip.done{opacity:1;background:var(--orange);border-color:var(--orange)}
.chip.now{opacity:1;background:var(--orange);border-color:#FFD6BF;animation:pop .45s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.chip.done::after,.chip.now::after{content:"✓";position:absolute;right:-12px;top:-12px;width:40px;height:40px;border-radius:50%;background:#22C55E;color:#fff;font:800 24px Inter;display:grid;place-items:center}
/* recap + end */
.orbit{position:absolute;left:540px;top:900px}
.orbit .chip{position:absolute;margin:-60px;width:120px;height:120px;font-size:62px;opacity:1;background:var(--orange);border-color:var(--orange);animation:out .55s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.orbit .chip::after{content:"✓";position:absolute;right:-12px;top:-12px;width:44px;height:44px;border-radius:50%;background:#22C55E;color:#fff;font:800 26px Inter;display:grid;place-items:center}
@keyframes out{from{transform:translate(0,0) scale(.2)}to{transform:translate(var(--x),var(--y))}}
.endicon{position:absolute;left:540px;top:640px;width:260px;height:260px;margin-left:-130px;border-radius:62px}
.endname{position:absolute;left:0;right:0;top:960px;text-align:center;font:800 130px "Playfair Display";color:var(--cream)}
.pill{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1160px;white-space:nowrap;font:800 50px Inter;padding:30px 56px;border-radius:999px;background:var(--cream);color:var(--navy)}
/* official badge, unaltered; its transparent margin is Google's required clear space */
.gpbadge{position:absolute;left:0;right:0;margin:0 auto;top:1110px;width:620px}
.tm{position:absolute;left:60px;right:60px;top:1500px;text-align:center;font:600 24px Inter;color:rgba(138,145,165,.8)}
.fine{position:absolute;left:60px;right:60px;top:1370px;text-align:center;font:600 34px/1.4 Inter;color:var(--muted)}
.bar{position:absolute;left:60px;right:60px;top:120px;height:12px;border-radius:6px;background:rgba(250,246,239,.15);overflow:hidden;z-index:30}
.bar i{display:block;height:100%;background:var(--orange);transform-origin:left;animation:barg linear both}
@keyframes barg{from{transform:scaleX(0)}to{transform:scaleX(1)}}
</style></head><body>
<div class="orb o1"></div><div class="orb o2"></div>
"""

rnd = random.Random(7)


def scene(i, body, cls=""):
    s, e = ST[i], (ST[i + 1] if i + 1 < len(ST) else None)
    style = f"--s:{s}s" + (f";--e:{e}s" if e is not None else "")
    flash = '' if i == 0 else '<div class="flash"></div>'
    return f'<section class="scene {cls}" style="{style}"><div class="punch">{body}</div>{flash}</section>'


def tray(cur, s):
    out = []
    for j, t in enumerate(TOOLS):
        c = "done" if j < cur else ("now" if j == cur else "")
        out.append(f'<div class="chip {c}" style="--d:{s + .25:.2f}s">{t[0]}</div>')
    return '<div class="tray">' + "".join(out) + '</div>'


def app_tiles(jiggle, s=0.0):
    out = []
    for k, ((g, lab, grad), (x, y)) in enumerate(zip(APPS, APP_POS)):
        dx, dy = 540 - (x + 115), 900 - (y + 115)
        anim = f'class="app jig" style="left:{x}px;top:{y}px;animation-delay:{-k * .11:.2f}s"' if jiggle else \
               f'class="app fly" style="left:{x}px;top:{y}px;--dx:{dx}px;--dy:{dy}px;--d:{s + k * .05:.2f}s"'
        out.append(f'<div {anim}><div class="tile" style="background:linear-gradient(140deg,{grad})">{g}'
                   f'<div class="badge">{rnd.randint(1, 9)}</div></div><span>{lab}</span></div>')
    return "".join(out)


def visual(k, s):
    d = s + .1
    sw = f'class="swing" style="--d:{d:.2f}s"'
    if k == 0:   # document scanner: laser over the scan screen
        return f'<div {sw}><div class="phone"><img src="{UI}scan.png"><div class="laser" style="--d:{d + .4:.2f}s"></div></div></div>'
    if k == 1:   # OCR: text lines get selected, then "copied"
        hls = "".join(f'<div class="hl" style="left:{a}%;width:{w}%;top:{t}%;--d:{d + .45 + n * .12:.2f}s"></div>'
                      for n, (a, w, t) in enumerate([(14, 72, 31.5), (14, 66, 34.6), (14, 48, 37.7)]))
        return f'<div {sw}><div class="phone"><img src="{UI}ocr.png">{hls}<div class="toast pop" style="--d:{d + 1.0:.2f}s">Text copied ✓</div></div></div>'
    if k == 2:   # QR scanner: green brackets lock on
        return f'<div {sw}><div class="phone"><img src="src/qr-screen.png"><div class="corners" style="--d:{d + .5:.2f}s"><i></i><i></i><i></i><i></i></div></div></div>'
    if k == 3:   # barcode: red laser sweeps, digits appear
        xs, x = [], 0
        while x < 840:
            w = rnd.choice([6, 6, 10, 14, 20]); xs.append(f'<rect x="{x}" y="0" width="{w}" height="330"/>'); x += w + rnd.choice([6, 8, 12])
        bars = f'<svg class="bars" viewBox="0 0 840 330" preserveAspectRatio="none" fill="#0A1022">{"".join(xs)}</svg>'
        return (f'<div {sw}><div class="card" style="width:900px;height:560px">{bars}<div class="hlaser" style="--d:{d + .4:.2f}s"></div>'
                f'<div class="digits up" style="--d:{d + 1.2:.2f}s">8 901234 567890 ✓</div></div></div>')
    if k == 4:   # QR generator: modules pop in, in random order
        m = json.load(open('src/qr-scannera.json')); n = len(m); cell = 17
        cells = [(r, c) for r in range(n) for c in range(n) if m[r][c]]
        rnd.shuffle(cells)
        dots = "".join(f'<i style="left:{c * cell}px;top:{r * cell}px;--d:{d + .3 + q / len(cells) * .9:.2f}s"></i>' for q, (r, c) in enumerate(cells))
        size = n * cell + 110
        return f'<div {sw}><div class="card" style="width:{size}px;height:{size + 70}px"><div class="qr">{dots}</div><div class="qrurl">scannera.in</div></div></div>'
    if k == 5:   # watermark stamps onto a page
        return f'<div {sw}><div class="card" style="width:540px;height:760px;border-radius:24px"><div class="paper"></div><div class="stamp" style="--d:{d + .55:.2f}s">CONFIDENTIAL</div></div></div>'
    if k == 6:   # signature draws itself on the PDF editor screen
        return (f'<div {sw}><div class="phone"><img src="{UI}pdf-edit.png">'
                f'<svg class="sig" viewBox="0 0 320 200" style="--d:{d + .45:.2f}s"><path style="--d:{d + .45:.2f}s" d="M10 140 C 30 40, 60 30, 62 120 C 64 170, 40 170, 70 110 C 95 60, 110 70, 112 120 C 114 150, 130 150, 150 100 C 165 70, 175 80, 178 115 C 181 140, 200 140, 215 100 C 225 75, 240 80, 245 110 L 310 95"/></svg></div></div>')


parts = []
# 0 hook (on screen at frame 0)
parts.append(scene(0, f'<h1 style="font-size:112px">Using 6 different<br>apps to <em>scan?</em> 🤯</h1>{app_tiles(True)}', "first"))
# 1 merge into Scannera
s = ST[1]
sparks = "".join(f'<div class="spark" style="--d:{s + .7:.2f}s;--x:{rnd.randint(-460, 460)}px;--y:{rnd.randint(-520, 520)}px"></div>' for _ in range(26))
parts.append(scene(1, f'''<h1 class="up" style="--d:{s + .85:.2f}s">You only need <em>one.</em></h1>{app_tiles(False, s)}
<div class="ring" style="--d:{s + .65:.2f}s"></div>{sparks}
<img class="bigicon halo" style="--d:{s + .7:.2f}s" src="{ICON}">'''))
# 2..8 the seven tools
for k, (g, short, title, kick, pro) in enumerate(TOOLS):
    i = k + 2; s = ST[i]
    badge = '<span class="pro">PRO</span>' if pro else ''
    parts.append(scene(i, f'''<div class="kick">{k + 1:02d} · {kick}</div>
<h2><span class="sheen" style="--d:{s:.2f}s">{title}</span>{badge}</h2>
<div class="stage">{visual(k, s)}</div>{tray(k, s)}'''))
# 9 recap: all seven around the icon
i = 9; s = ST[i]
import math
orbit = "".join(f'<div class="chip" style="--d:{s + .2 + j * .07:.2f}s;--x:{math.cos(math.radians(-90 + j * 360 / 7)) * 330:.0f}px;--y:{math.sin(math.radians(-90 + j * 360 / 7)) * 330:.0f}px">{t[0]}</div>' for j, t in enumerate(TOOLS))
parts.append(scene(i, f'''<h1 style="top:200px;font-size:110px">7 tools.<br><em>1 app.</em></h1>
<div class="orbit">{orbit}</div><img class="bigicon halo" style="--d:{s:.2f}s;width:240px;height:240px;margin:-120px;border-radius:56px" src="{ICON}">
<div class="sub up" style="--d:{s + .8:.2f}s;top:1330px">No account · Works offline</div>'''))
# 10 end
i = 10; s = ST[i]
parts.append(scene(i, f'''<img class="endicon halo" style="--d:{s:.2f}s" src="{ICON}">
<div class="endname up" style="--d:{s + .2:.2f}s">Scannera</div>
<img class="gpbadge pop" style="--d:{s + .45:.2f}s" src="src/google-play-badge.png" alt="Get it on Google Play">
<div class="fine up" style="--d:{s + .7:.2f}s">Free to use. QR generator, watermark and signing<br>with Pro, a one-time purchase.</div>
<div class="tm">Google Play and the Google Play logo are trademarks of Google LLC.</div>''', "last"))

bar = f'<div class="bar"><i style="animation-duration:{TOTAL}s"></i></div>'
open(f'{NAME}.html', 'w').write(CSS + bar + "\n".join(parts) + "</body></html>")
os.makedirs('vo', exist_ok=True)
f = 'vo/shorts-v2-timeline.json'
tl = json.load(open(f)) if os.path.exists(f) else {}
tl[NAME] = {"vo_starts": [round(x + LEAD, 2) for x in ST], "total": TOTAL}
json.dump(tl, open(f, 'w'))
print(NAME, TOTAL, "s", ST)
