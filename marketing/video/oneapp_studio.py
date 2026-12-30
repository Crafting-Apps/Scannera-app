# "One app. Everything scanned." Studio cut of the one-app ad (premium, minimal): python3 oneapp_studio.py
# Same message as oneapp_short.py, directed like a flagship product film: black stage, one idea per shot,
# one large real screen per feature, sentence-case type with a blur-in reveal, slow push-ins and
# cross-fades instead of flashes and shakes, no emojis, no fake UI. All app screens are real (src/real).
# Claims: scan documents to PDF, read QR codes and barcodes, make QR codes, every scan saved, works
# offline on the phone. Pricing: free to start, Pro is a one-time purchase.
import json, os
from shortkit import timeline, ICON

NAME = "short-one-app-studio"
ST, TOTAL = timeline(NAME, [3.6, 5.0, 2.8, 3.6, 5.6, 5.0, 5.4, 4.2, 4.6, 5.4])
SC = 592 / 1080                       # real screenshot -> phone screen scale
X = lambda v: round(14 + v * SC)      # full-res screenshot coordinate -> phone coordinate

ICO = {
 "doc": '<path d="M20 8h28l16 16v46a4 4 0 0 1-4 4H20a4 4 0 0 1-4-4V12a4 4 0 0 1 4-4z"/><path d="M48 8v16h16"/><path d="M26 42h28M26 52h28M26 62h18"/>',
 "qr": '<path d="M6 22V10a4 4 0 0 1 4-4h12M58 6h12a4 4 0 0 1 4 4v12M74 58v12a4 4 0 0 1-4 4H58M22 74H10a4 4 0 0 1-4-4V58"/><rect x="20" y="20" width="15" height="15" rx="2"/><rect x="45" y="20" width="15" height="15" rx="2"/><rect x="20" y="45" width="15" height="15" rx="2"/><path d="M46 46h6v6h-6zM54 54h6v6h-6z"/>',
 "make": '<rect x="10" y="10" width="15" height="15" rx="2"/><rect x="35" y="10" width="15" height="15" rx="2"/><rect x="10" y="35" width="15" height="15" rx="2"/><path d="M36 36h5v5h-5z"/><circle cx="58" cy="58" r="15"/><path d="M58 50v16M50 58h16"/>',
}
svg = lambda k, px: f'<svg viewBox="0 0 80 80" width="{px}" height="{px}" fill="none" stroke="#F5F5F7" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">{ICO[k]}</svg>'
PLANE = '<svg viewBox="0 0 24 24" width="230" height="230" fill="none" stroke="#F5F5F7" stroke-width=".9" stroke-linejoin="round"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>'

CSS = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700&display=block" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Inter;color:#F5F5F7;-webkit-font-smoothing:antialiased}
.scene{position:absolute;inset:0;opacity:0;animation:fin .5s ease var(--s) both,fout .5s ease var(--e) forwards}
.scene.first{opacity:1;animation:fout .5s ease var(--e) forwards}.scene.last{animation:fin .5s ease var(--s) both}
@keyframes fin{from{opacity:0}to{opacity:1}}@keyframes fout{to{opacity:0}}
@keyframes on{to{opacity:1}}@keyframes off{to{opacity:0}}
.t{position:absolute;left:60px;right:120px;text-align:center;opacity:0;animation:blurin .9s cubic-bezier(.2,.8,.2,1) var(--d) forwards}
.t.now{opacity:1;animation:none}
@keyframes blurin{from{opacity:0;filter:blur(18px);transform:translateY(24px)}to{opacity:1;filter:none;transform:none}}
.h{top:220px;font:700 132px/1.02 Inter;letter-spacing:-.045em}
.h2{top:540px;font:700 132px/1.02 Inter;letter-spacing:-.045em;color:#86868B}
.sub{top:368px;font:600 46px/1.25 Inter;letter-spacing:-.015em;color:#86868B}
.grad{background:linear-gradient(90deg,#FFB27A,#FF7A33 55%,#E8500F);-webkit-background-clip:text;background-clip:text;color:transparent}
/* the three tiles */
.tiles{position:absolute;left:60px;right:120px;top:820px;display:flex;justify-content:center;gap:44px}
.tl{width:236px;text-align:center;font:600 34px Inter;color:#86868B;animation:merge 1s cubic-bezier(.6,0,.3,1) var(--m) forwards}
.tl i{display:grid;place-items:center;width:236px;height:236px;margin-bottom:26px;border-radius:58px;background:linear-gradient(160deg,#2C2C2E,#1C1C1E);box-shadow:inset 0 1px 0 rgba(255,255,255,.08)}
@keyframes merge{to{transform:translateX(var(--x)) scale(.4);opacity:0;filter:blur(8px)}}
.glow{position:absolute;left:540px;top:900px;width:900px;height:900px;margin:-450px 0 0 -510px;border-radius:50%;background:radial-gradient(circle,rgba(255,122,51,.35),rgba(255,122,51,0) 62%);opacity:0;animation:fin 1.4s ease var(--d) forwards}
.icon{position:absolute;left:0;right:60px;margin:0 auto;top:700px;width:360px;height:360px;border-radius:84px;opacity:0;animation:iconin 1.1s cubic-bezier(.2,.8,.2,1) var(--d) forwards}
@keyframes iconin{from{opacity:0;transform:scale(.7);filter:blur(14px)}to{opacity:1;transform:none;filter:none}}
/* hero phone */
.ph{position:absolute;left:200px;top:470px;width:620px;height:1181px;border-radius:84px;padding:14px;background:#1C1C1E;
 box-shadow:0 0 0 2px #3A3A3C,0 60px 120px rgba(0,0,0,.8),0 0 160px rgba(255,122,51,.10);overflow:hidden;
 animation:rise 1s cubic-bezier(.2,.8,.2,1) var(--d) both,push var(--p) linear var(--d) both;transform-origin:50% 35%}
@keyframes rise{from{opacity:0;translate:0 90px}to{opacity:1;translate:0 0}}
@keyframes push{from{scale:1}to{scale:1.05}}
.ph img,.ph .sc{position:absolute;left:14px;top:14px;width:592px;height:1153px;border-radius:70px;object-fit:cover;object-position:top}
.sc{overflow:hidden;opacity:0;animation:fin .45s ease var(--d) forwards}
.sc img{left:0;top:0}
.ring{position:absolute;border:4px solid #FF7A33;border-radius:22px;opacity:0;animation:ringin .6s cubic-bezier(.2,.8,.2,1) var(--d) forwards}
@keyframes ringin{from{opacity:0;transform:scale(1.06)}to{opacity:1;transform:none}}
.cover{position:absolute;background:#F1E9DE;transform-origin:right;animation:typecov .9s steps(var(--n),end) var(--d) both}
@keyframes typecov{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.qrcover{position:absolute;background:#F1E9DE;animation:unveil .9s cubic-bezier(.6,0,.3,1) var(--d) both}
@keyframes unveil{from{clip-path:inset(0 0 0 0)}to{clip-path:inset(100% 0 0 0)}}
.dot{position:absolute;width:34px;height:34px;margin:-17px;border-radius:50%;background:rgba(255,255,255,.85);box-shadow:0 0 0 10px rgba(255,255,255,.25);opacity:0;animation:tapd .5s ease var(--d) forwards}
@keyframes tapd{0%{opacity:0;transform:scale(1.4)}30%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.9)}}
.plane{position:absolute;left:0;right:60px;margin:0 auto;top:760px;width:230px;opacity:0;animation:iconin 1.1s cubic-bezier(.2,.8,.2,1) var(--d) forwards}
.line{position:absolute;left:220px;right:280px;top:1100px;height:2px;background:linear-gradient(90deg,transparent,#3A3A3C,transparent)}
.badge{position:absolute;left:0;right:60px;margin:0 auto;top:1300px;width:470px;opacity:0;animation:fin .8s ease var(--d) forwards}
.tl2{width:236px;text-align:center;font:600 30px/1.2 Inter;color:#86868B}
.tl2 i{display:grid;place-items:center;width:236px;height:236px;margin-bottom:24px;border-radius:58px;background:linear-gradient(160deg,#2C2C2E,#1C1C1E);box-shadow:inset 0 1px 0 rgba(255,255,255,.08);transition:none}
.tl2.lit{opacity:.35;animation:lit .5s cubic-bezier(.2,.8,.2,1) var(--d) forwards}
@keyframes lit{to{opacity:1;color:#F5F5F7}}
.tl2.lit i{animation:liti .5s cubic-bezier(.2,.8,.2,1) var(--d) forwards}
@keyframes liti{to{box-shadow:inset 0 0 0 3px #FF7A33,0 0 60px rgba(255,122,51,.35);transform:translateY(-10px)}}
.tl2.scat{animation:scat .9s cubic-bezier(.5,0,.75,0) var(--m) forwards}
@keyframes scat{to{transform:translate(var(--x),360px) rotate(var(--r)) scale(.7);opacity:0;filter:blur(10px)}}
.job{top:1230px;font:600 56px Inter;letter-spacing:-.02em;color:#F5F5F7;animation:blurin .6s cubic-bezier(.2,.8,.2,1) var(--d) forwards,off 1ms linear var(--o) forwards}
.small{position:absolute;left:60px;right:120px;text-align:center;font:500 30px Inter;color:#86868B;opacity:0;animation:fin .8s ease var(--d) forwards}
"""

parts = []
def scene(i, body, cls=""):
    s, e = ST[i], (ST[i + 1] if i + 1 < len(ST) else None)
    st = f"--s:{s}s" + (f";--e:{e}s" if e is not None else "")
    parts.append(f'<section class="scene {cls}" style="{st}">{body}</section>')
def t(cls, txt, d, now=False, top=None):
    return f'<div class="t {cls}{" now" if now else ""}" style="--d:{d:.2f}s{f';top:{top}px' if top else ''}">{txt}</div>'
def phone(i, inner):
    s, e = ST[i], ST[i + 1]
    return f'<div class="ph" style="--d:{s + .1:.2f}s;--p:{e - s + .5:.2f}s">{inner}</div>'

# 0-3 intro (~11 s before the reveal): three apps for three jobs -> each job named -> stop -> use one
JOBS = [("doc", "Document<br>scanning", "Scanning documents"), ("qr", "QR &amp; barcode<br>scanning", "Scanning QR codes &amp; barcodes"),
        ("make", "QR code<br>generator", "Making QR codes")]
def tiles(cls="", lit=None, scat=None):
    out = ""
    for j, (k, lab, _) in enumerate(JOBS):
        st = ""
        if lit is not None: st += f"--d:{lit[j]:.2f}s;"
        if scat is not None: st += f"--m:{scat + j * .08:.2f}s;--x:{(j - 1) * 260}px;--r:{(j - 1) * 14}deg;"
        out += f'<div class="tl2 {cls}" style="{st}"><i>{svg(k, 120)}</i>{lab}</div>'
    return f'<div class="tiles">{out}</div>'

# 0 hook (fully on screen at frame 0)
s = ST[0]
scene(0, t("h", "Three apps", s, True, top=330)
      + t("h2", "for three jobs?", s + .9, top=470) + tiles(), "first")

# 1 each job lit as the voice names it
s, e = ST[1], ST[2]; v = e - s - .6
lit = [s + .2, s + .2 + .30 * v, s + .2 + .62 * v]
jobs = "".join(f'<div class="t job" style="--d:{lit[j]:.2f}s;--o:{(lit[j + 1] if j < 2 else 99):.2f}s">{JOBS[j][2]}</div>' for j in range(3))
scene(1, t("h", "Three apps", s, True, top=330)
      + t("h2", "for three jobs?", s, True, top=470)
      + tiles("lit", lit=lit) + jobs)

# 2 stop: the three apps fall away
s = ST[2]
scene(2, tiles("scat", scat=s + 1.1) + t("h", "Stop using", s + .1, top=400)
      + t("h2", "three apps.", s + .4, top=540))

# 3 use one: Scannera
s = ST[3]
scene(3, f'<div class="glow" style="--d:{s + .2:.2f}s"></div><img class="icon" style="--d:{s + .3:.2f}s" src="{ICON}">'
      + t("h", "Use just <span class=grad>one.</span>", s + .1)
      + f'<div class="t" style="top:1130px;font:700 96px Inter;letter-spacing:-.04em;--d:{s + 1.1:.2f}s">Scannera</div>')

# 4 scan: crop -> pages
s = ST[4]
scene(4, t("h", "Scan.", s + .1) + t("sub", "Any document, into a clean PDF.", s + .5)
      + phone(4, f'<img src="src/real/crop.png"><div class="dot" style="left:{X(540)}px;top:{X(2000)}px;--d:{s + 1.9:.2f}s"></div>'
                 f'<div class="sc" style="--d:{s + 2.3:.2f}s"><img src="src/real/pages.png"></div>'))

# 5 read: real QR scan result
s = ST[5]
scene(5, t("h", "Read.", s + .1) + t("sub", "QR codes and barcodes. Instantly.", s + .5)
      + phone(5, f'<img src="src/real/qr-scan-result.png"><div class="ring" style="left:{X(30)}px;top:{X(1510)}px;width:{round(1000 * SC)}px;height:{round(170 * SC)}px;--d:{s + 1.6:.2f}s"></div>'))

# 6 make: real QR generator, text types in, code appears
s = ST[6]
scene(6, t("h", "Make.", s + .1) + t("sub", "Your own QR codes.", s + .5)
      + phone(6, f'<img src="src/real/qr-generator.png">'
                 f'<div class="cover" style="left:{X(105)}px;top:{X(300)}px;width:{X(1000) - X(105)}px;height:{round(76 * SC)}px;--d:{s + 1.0:.2f}s;--n:36"></div>'
                 f'<div class="cover" style="left:{X(105)}px;top:{X(376)}px;width:{round(320 * SC)}px;height:{round(76 * SC)}px;--d:{s + 1.9:.2f}s;--n:11"></div>'
                 f'<div class="dot" style="left:{X(540)}px;top:{X(590)}px;--d:{s + 2.6:.2f}s"></div>'
                 f'<div class="qrcover" style="left:{X(63)}px;top:{X(907)}px;width:{round(954 * SC)}px;height:{round(951 * SC)}px;--d:{s + 2.9:.2f}s"></div>'))

# 7 keep: real recent scans
s = ST[7]
scene(7, t("h", "Keep.", s + .1) + t("sub", "Every scan, saved.", s + .5)
      + phone(7, f'<img src="src/real/recent-scans.png"><div class="ring" style="left:{X(20)}px;top:{X(1750)}px;width:{round(1040 * SC)}px;height:{round(240 * SC)}px;--d:{s + 1.5:.2f}s"></div>'))

# 8 offline
s = ST[8]
scene(8, t("h", "Offline.", s + .1) + t("sub", "No internet needed.<br>It all stays on your phone.", s + .6)
      + f'<div class="plane" style="--d:{s + .3:.2f}s">{PLANE}</div>')

# 9 end
s = ST[9]
scene(9, f'<div class="glow" style="--d:{s:.2f}s;top:820px"></div><img class="icon" style="--d:{s + .1:.2f}s;top:560px;width:300px;height:300px;border-radius:70px" src="{ICON}">'
      + f'<div class="t" style="top:900px;font:700 110px Inter;letter-spacing:-.045em;--d:{s + .4:.2f}s">Scannera</div>'
      + f'<div class="t" style="top:1050px;font:600 54px Inter;letter-spacing:-.02em;color:#86868B;--d:{s + .9:.2f}s">One app. <span class=grad>Everything scanned.</span></div>'
      + f'<div class="small" style="top:1190px;--d:{s + 1.4:.2f}s;color:#F5F5F7;font-weight:600;font-size:36px">Free to start</div>'
      + f'<img class="badge" style="--d:{s + 1.6:.2f}s;top:1245px" src="src/google-play-badge.png" alt="Get it on Google Play">'
      + f'<div class="small" style="top:1420px;--d:{s + 1.8:.2f}s;font-size:26px">Pro is a one-time purchase.<br>Google Play and the Google Play logo are trademarks of Google LLC.</div>', "last")

open(f'{NAME}.html', 'w').write(CSS + '</style></head><body>\n' + "\n".join(parts) + '</body></html>')
f = 'vo/shorts-v2-timeline.json'; tl = json.load(open(f)) if os.path.exists(f) else {}
tl[NAME] = {"vo_starts": [round(x + .2, 2) for x in ST], "total": TOTAL}; json.dump(tl, open(f, 'w'))
print(NAME, TOTAL, ST)
