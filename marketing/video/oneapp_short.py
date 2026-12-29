# "Why use 3 apps when one app does it all?" 40 s ad (Shorts / Reels / Facebook Reels): python3 oneapp_short.py
# Slogan: SCANNERA — ONE APP. EVERYTHING SCANNED.
# The three "other apps" are generic, unbranded illustrations (doc scanner, QR/barcode scanner, QR maker). Every Scannera feature is shown on the
# app's real screens (src/real, private details already blurred): crop, pages, scanned page, QR scan
# result, recent scans, QR generator. The barcode scan is an illustration (no barcode screenshot yet).
# Claims: document scan, crop, enhance, multi-page PDF, QR + barcode scanning, scan history, QR
# generator, works offline on the device. Pricing: "Free to start", Pro is a one-time purchase.
import random
from shortkit import scene, end_card, timeline, write, ICON

NAME = "short-one-app"
ST, TOTAL = timeline(NAME, [5.0, 5.4, 5.0, 6.0, 7.0, 6.0, 5.4])
rnd = random.Random(7)
PLANE = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="currentColor" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>'


def bars(w=440, h=170):
    xs, x = [], 0
    while x < w - 8:
        bw = rnd.choice([4, 4, 6, 9, 12]); xs.append(f'<rect x="{x}" y="0" width="{bw}" height="{h}"/>'); x += bw + rnd.choice([4, 5, 8])
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="#0A1022">{"".join(xs)}</svg>'


CSS = """
/* big bold animated captions, swapped in place */
.cap{position:absolute;left:50px;right:110px;top:220px;text-align:center;font:900 82px/1.05 Inter;letter-spacing:-.01em;text-transform:uppercase;color:#fff;
 text-shadow:0 8px 0 rgba(0,0,0,.45);opacity:0;animation:capin .35s cubic-bezier(.3,1.5,.6,1) var(--a) forwards,off 1ms linear var(--b) forwards}
.cap em{font-style:normal;color:var(--orange2)}
.cap.keep{animation:capin .35s cubic-bezier(.3,1.5,.6,1) var(--a) forwards}
.cap.f0{opacity:1;animation:off 1ms linear var(--b) forwards}
@keyframes capin{from{opacity:0;transform:scale(1.6)}to{opacity:1;transform:none}}
.small{font-size:58px}
/* phone */
.ph{position:absolute;left:320px;top:540px;width:440px;height:857px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.ph>img{width:412px;height:803px;object-fit:cover;object-position:top;border-radius:46px;display:block}
.sw{position:absolute;left:14px;top:14px;width:412px;height:803px;border-radius:46px;overflow:hidden;opacity:0;animation:on 1ms linear var(--d) forwards}
.sw img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.sw img.fit{object-fit:contain;background:#F1E9DE}
/* generic other apps */
.gen{position:absolute;inset:14px;border-radius:46px;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;font:800 34px Inter;color:#fff}
.gen i{font-style:normal;font-size:150px}
.g1{background:linear-gradient(160deg,#2563EB,#1E3A8A)}.g2{background:linear-gradient(160deg,#7C3AED,#3B0764)}.g3{background:linear-gradient(160deg,#059669,#064E3B)}
.cyc{opacity:0;animation:cyc 1.5s steps(1,end) var(--d) infinite}
@keyframes cyc{0%{opacity:1}33.33%,100%{opacity:0}}
.loading{position:absolute;left:0;right:0;bottom:120px;text-align:center;font:700 26px Inter;color:rgba(255,255,255,.8)}
.tile{position:absolute;width:190px;height:190px;border-radius:46px;display:grid;place-items:center;font-size:96px;box-shadow:0 24px 50px rgba(0,0,0,.5);z-index:4}
.tile b{position:absolute;right:-14px;top:-14px;width:64px;height:64px;border-radius:50%;background:#EF4444;color:#fff;font:900 36px/64px Inter;text-align:center}
.tile small{position:absolute;left:-20px;right:-20px;bottom:-54px;text-align:center;font:800 26px Inter;color:var(--cream)}
.bob{animation:bob 1.1s ease-in-out var(--d) infinite alternate}
@keyframes bob{to{transform:translateY(-22px) rotate(4deg)}}
.shake{animation:shake .4s linear var(--d) infinite}
@keyframes shake{0%,100%{transform:none}25%{transform:translate(-8px,4px) rotate(-1deg)}50%{transform:translate(6px,-6px) rotate(1deg)}75%{transform:translate(-4px,6px)}}
/* app switcher */
.rec{position:absolute;top:620px;left:0;width:2400px;display:flex;gap:40px;animation:slide 1.6s linear var(--d) infinite}
@keyframes slide{from{transform:translateX(0)}to{transform:translateX(-1020px)}}
.rcard{width:300px;height:560px;border-radius:40px;flex:none;box-shadow:0 30px 60px rgba(0,0,0,.5);display:grid;place-items:center;font-size:120px;transform:rotate(-3deg)}
.suck{animation:suck .6s cubic-bezier(.6,0,.4,1) var(--d) both}
@keyframes suck{to{transform:scale(.05);opacity:0;filter:brightness(3)}}
.burst{position:absolute;left:540px;top:1000px;width:40px;height:40px;margin:-20px;border-radius:50%;background:#fff;box-shadow:0 0 120px 60px #fff,0 0 300px 160px rgba(255,190,140,.8);opacity:0;animation:burst .7s ease-out var(--d) both}
@keyframes burst{0%{opacity:0;transform:scale(.2)}30%{opacity:1;transform:scale(1.4)}100%{opacity:0;transform:scale(5)}}
/* reveal */
.rays{position:absolute;left:540px;top:900px;width:1600px;height:1600px;margin:-800px;background:conic-gradient(from 0deg,rgba(255,122,51,.0),rgba(255,122,51,.18),rgba(255,122,51,0) 20%,rgba(96,165,250,.14) 35%,rgba(255,122,51,0) 50%,rgba(255,122,51,.18) 70%,rgba(255,122,51,0) 85%);animation:spin 8s linear infinite;border-radius:50%}
@keyframes spin{to{transform:rotate(360deg)}}
.bigicon{position:absolute;left:0;right:0;margin:0 auto;top:640px;width:400px;height:400px;border-radius:96px;box-shadow:0 0 160px rgba(255,122,51,.6),0 40px 80px rgba(0,0,0,.5);animation:rev .7s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes rev{from{transform:scale(.3) rotate(-20deg);opacity:0;filter:brightness(3)}to{transform:none;opacity:1;filter:none}}
.wordmark{position:absolute;left:0;right:0;top:1110px;text-align:center;font:800 150px "Playfair Display";color:var(--cream);animation:up .5s cubic-bezier(.2,.8,.2,1) var(--d) both}
/* feature tags under the phone */
.ftag{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1430px;font:800 42px Inter;padding:18px 34px;border-radius:999px;background:var(--orange);color:#fff;white-space:nowrap;opacity:0;animation:on 1ms linear var(--d) forwards,off 1ms linear var(--o) forwards}
.ftag.g{background:#10301E;color:#6EE7A0}
.tap{position:absolute;width:20px;height:20px;margin:-10px;border-radius:50%;border:8px solid #FF7A33;opacity:0;animation:ring .6s ease-out var(--d) forwards}
@keyframes ring{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(6)}}
.glowbox{position:absolute;left:22px;right:22px;border:6px solid #FF7A33;border-radius:18px;box-shadow:0 0 30px rgba(255,122,51,.6);opacity:0;animation:lockb .45s ease-out var(--d) forwards}
@keyframes lockb{from{opacity:0;transform:scale(1.15)}to{opacity:1;transform:none}}
.cover{position:absolute;background:#F1E9DE;transform-origin:right;animation:typecov .8s steps(var(--n),end) var(--d) both}
.cover::before{content:"";position:absolute;left:0;top:10%;width:4px;height:80%;background:#E8500F}
@keyframes typecov{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.qrcover{position:absolute;left:38px;top:360px;width:364px;height:363px;background:#F1E9DE;animation:unveil .7s cubic-bezier(.6,0,.4,1) var(--d) both}
.qrcover::after{content:"";position:absolute;left:-10px;right:-10px;bottom:-6px;height:8px;border-radius:4px;background:#FF7A33;box-shadow:0 0 24px 8px rgba(255,122,51,.6)}
@keyframes unveil{from{clip-path:inset(0 0 0 0)}to{clip-path:inset(100% 0 0 0)}}
/* barcode illustration */
.bview{position:absolute;inset:14px;border-radius:46px;overflow:hidden;background:radial-gradient(circle at 40% 30%,#4b5063,#161925 75%);opacity:0;animation:on 1ms linear var(--d) forwards,off 1ms linear var(--o) forwards}
.carton{position:absolute;left:30px;top:150px;width:352px;height:380px;border-radius:14px;background:linear-gradient(160deg,#D9A066,#B97B42);transform:rotate(-4deg)}
.sticker{position:absolute;left:28px;top:110px;width:296px;height:190px;background:#fff;border-radius:10px;padding:18px 14px 0;text-align:center}
.sticker svg{width:268px;height:110px}
.sticker .num{font:800 22px Inter;letter-spacing:.12em;color:#0A1022;margin-top:4px}
.rlaser{position:absolute;top:122px;height:120px;width:6px;border-radius:3px;background:#EF4444;box-shadow:0 0 24px 10px rgba(239,68,68,.55);animation:rl .5s ease-in-out var(--d) 2 alternate both}
@keyframes rl{from{left:40px}to{left:310px}}
.bres{position:absolute;left:0;right:0;bottom:0;background:#F1E9DE;border-radius:34px 34px 0 0;padding:28px 30px 36px;font-family:Inter;color:#0A1022;animation:sheet .4s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes sheet{from{transform:translateY(100%)}to{transform:none}}
.bres .h{display:flex;justify-content:space-between;font:500 26px Inter}.bres .v{font:500 34px Inter;letter-spacing:.04em;margin-top:14px}
.air{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:440px;display:flex;align-items:center;gap:14px;font:800 36px Inter;color:#fff;background:#1D2642;border:3px solid #FF7A33;border-radius:999px;padding:12px 28px;opacity:0;animation:pop .45s cubic-bezier(.34,1.56,.64,1) var(--d) forwards}
.air b{color:#FF7A33;display:grid}
/* hook: three small phones, lit one by one */
.mp{position:absolute;top:560px;width:282px;height:548px;opacity:.4;animation:hl .35s cubic-bezier(.3,1.5,.6,1) var(--d) forwards}
.mp .ph.mini{left:0;top:0;transform:scale(.64);transform-origin:0 0}
@keyframes hl{to{opacity:1;transform:translateY(-14px) scale(1.04);filter:drop-shadow(0 0 28px rgba(255,122,51,.55))}}
.mnum{position:absolute;top:486px;width:282px;text-align:center;font:900 34px Inter;color:#fff;opacity:.4;animation:hl2 .3s ease var(--d) forwards}
.mlab{position:absolute;top:1130px;width:282px;text-align:center;font:800 36px/1.15 Inter;color:var(--cream);opacity:.35;animation:hl2 .3s ease var(--d) forwards}
@keyframes hl2{to{opacity:1;color:#FFD23F}}
.cnt{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1290px;font:900 56px Inter;padding:16px 44px;border-radius:999px;background:#1D2642;color:#fff;opacity:0;animation:capin .3s cubic-bezier(.3,1.5,.6,1) var(--d) forwards,off 1ms linear var(--o) forwards}
.cnt.red{background:#EF4444}
.shake2{animation:shake .35s linear var(--d) infinite}
/* generic app screens */
.scr{position:absolute;inset:14px;border-radius:46px;overflow:hidden;font-family:Inter;background:#0d0f17}
.hdr{position:absolute;left:0;right:0;top:0;height:130px;padding:62px 30px 0;font:800 32px Inter;color:#fff;box-sizing:border-box}
.camv{position:absolute;left:0;right:0;top:130px;bottom:0;background:radial-gradient(circle at 50% 40%,#454b60,#0d0f17 80%)}
.paper{position:absolute;left:76px;top:70px;width:260px;height:350px;background:#fff;border-radius:6px;padding:34px 26px;box-sizing:border-box;transform:rotate(-6deg)}
.ln{height:12px;border-radius:6px;background:#C9CCD6;margin-bottom:22px}
.edge{position:absolute;left:66px;top:60px;width:280px;height:370px;border:6px solid #60A5FA;border-radius:8px;transform:rotate(-6deg);box-shadow:0 0 24px rgba(96,165,250,.8);box-sizing:border-box}
.hint{position:absolute;left:0;right:0;top:470px;text-align:center;font:700 24px Inter;color:#fff}
.shut{position:absolute;left:50%;bottom:50px;width:100px;height:100px;margin-left:-50px;border-radius:50%;background:#fff;box-shadow:0 0 0 10px rgba(255,255,255,.3)}
.qrbox{position:absolute;left:86px;top:80px;padding:10px;background:#fff;border-radius:8px;line-height:0}
.edge2{position:absolute;left:66px;top:60px;width:280px;height:280px;border:6px solid #A78BFA;border-radius:22px;box-sizing:border-box}
.qline{position:absolute;left:76px;width:260px;height:6px;top:80px;border-radius:3px;background:#22C55E;box-shadow:0 0 20px 6px rgba(34,197,94,.6);animation:ql 1s ease-in-out infinite alternate}
@keyframes ql{to{transform:translateY(230px)}}
.bc{position:absolute;left:86px;top:380px;padding:14px 10px;background:#fff;border-radius:8px;line-height:0}
.bc svg{width:220px;height:60px}
.lite{position:absolute;left:0;right:0;top:130px;bottom:0;background:#F3F4F6}
.inp{position:absolute;left:28px;right:28px;top:40px;height:74px;border:3px solid #059669;border-radius:14px;font:500 25px/68px Inter;color:#6B7280;padding:0 20px;background:#fff}
.btn{position:absolute;left:28px;right:28px;top:136px;height:68px;border-radius:14px;background:#059669;color:#fff;font:800 28px/68px Inter;text-align:center}
.card{position:absolute;left:66px;top:250px;padding:20px;background:#fff;border-radius:18px;box-shadow:0 8px 24px rgba(0,0,0,.12);line-height:0}
/* generic home screen */
.home{position:absolute;inset:14px;border-radius:46px;overflow:hidden;background:linear-gradient(170deg,#475569,#0F172A)}
.clk{position:absolute;left:0;right:0;top:90px;text-align:center;font:800 84px Inter;color:#fff}
.dt{position:absolute;left:0;right:0;top:190px;text-align:center;font:600 26px Inter;color:rgba(255,255,255,.75)}
.hic{position:absolute;width:76px;height:76px;border-radius:22px;display:grid;place-items:center;font-size:40px;box-shadow:0 6px 14px rgba(0,0,0,.35)}
.hic.dull{background:rgba(255,255,255,.16);box-shadow:none}
.hic span{position:absolute;top:84px;left:-14px;right:-14px;text-align:center;font:700 17px Inter;color:#fff;white-space:nowrap}
@property --p{syntax:'<percentage>';inherits:false;initial-value:0%}
.prog{position:absolute;inset:0;border-radius:22px;background:conic-gradient(transparent var(--p),rgba(10,16,34,.72) 0);animation:prog .9s linear var(--d) both}
@keyframes prog{from{--p:0%}to{--p:100%}}
.win{position:absolute;left:0;top:0;width:440px;height:857px;opacity:0;animation:on 1ms linear var(--d) forwards,off 1ms linear var(--o) forwards}
.win.cyc{animation:cyc .6s steps(1,end) var(--d) infinite}
.repw{position:absolute;inset:0;opacity:0;animation:on 1ms linear var(--d) forwards}
.ftag.red{background:#EF4444}
/* final */
.feat{position:absolute;width:200px;text-align:center;font:800 26px Inter;color:var(--cream);animation:pop .45s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.feat i{display:grid;place-items:center;width:130px;height:130px;margin:0 auto 12px;border-radius:36px;background:#141C33;border:3px solid #FF7A33;font-style:normal;font-size:66px;box-shadow:0 0 40px rgba(255,122,51,.35)}
.ficon{position:absolute;left:0;right:0;margin:0 auto;top:590px;width:260px;height:260px;border-radius:56px;box-shadow:0 0 120px rgba(255,122,51,.55);animation:pop .5s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.slogan{position:absolute;left:40px;right:100px;top:1090px;text-align:center;font:900 60px/1.1 Inter;color:#fff;animation:up .45s ease var(--d) both}
.slogan em{font-style:normal;color:var(--orange2)}
.gpb{position:absolute;left:0;right:0;margin:0 auto;top:1250px;width:520px;animation:pop .45s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.free{position:absolute;left:0;right:0;top:1180px;text-align:center;font:900 44px Inter;color:#6EE7A0;letter-spacing:.06em;animation:up .45s ease var(--d) both}
.fine2{position:absolute;left:60px;right:60px;top:1420px;text-align:center;font:600 28px Inter;color:var(--muted)}
.tm2{position:absolute;left:60px;right:60px;top:1470px;text-align:center;font:600 22px Inter;color:rgba(138,145,165,.8)}
"""


def cap(text, a, b=None, cls=""):
    st = f"--a:{a:.2f}s" + (f";--b:{b:.2f}s" if b else "")
    return f'<div class="cap {cls}" style="{st}">{text}</div>'


def sw(img, d, extra="", fit=False):
    return f'<div class="sw" style="--d:{d:.2f}s"><img{" class=fit" if fit else ""} src="{img}">{extra}</div>'


GEN = [("#2563EB", "📄", "Doc Scan"), ("#7C3AED", "🔳", "QR Scan"), ("#059669", "✏️", "QR Maker")]


def fakeqr(px, seed, n=25):
    """A decorative, non-decoding QR-like pattern for the generic app illustrations."""
    r = random.Random(seed); c = px / n; out = []
    for x0, y0 in [(0, 0), (n - 7, 0), (0, n - 7)]:
        for y in range(7):
            for x in range(7):
                if x in (0, 6) or y in (0, 6) or (2 <= x <= 4 and 2 <= y <= 4): out.append((x0 + x, y0 + y))
    for y in range(n):
        for x in range(n):
            if (x < 8 and y < 8) or (x >= n - 8 and y < 8) or (x < 8 and y >= n - 8): continue
            if r.random() < .5: out.append((x, y))
    rects = "".join(f'<rect x="{x*c:.1f}" y="{y*c:.1f}" width="{c+.4:.1f}" height="{c+.4:.1f}"/>' for x, y in out)
    return f'<svg width="{px}" height="{px}" viewBox="0 0 {px} {px}" fill="#0A1022">{rects}</svg>'


def app_screen(k):
    """Generic, unbranded single-purpose app (412x803 screen inside a phone)."""
    col, ic, name = GEN[k]
    hdr = f'<div class="hdr" style="background:{col}">{ic} {name}</div>'
    if k == 0:
        lines = "".join(f'<div class="ln" style="width:{w}%"></div>' for w in [60, 95, 90, 98, 70, 92, 85, 50])
        body = f'<div class="camv"><div class="paper">{lines}</div><div class="edge"></div><div class="hint">Scan a document</div><div class="shut"></div></div>'
    elif k == 1:
        body = (f'<div class="camv"><div class="qrbox">{fakeqr(220, 3)}</div><div class="edge2"></div><div class="qline"></div>'
                f'<div class="bc">{bars(220, 60)}</div><div class="hint" style="top:500px">Point at a QR code or barcode</div></div>')
    else:
        body = f'<div class="lite"><div class="inp">Type text or a link</div><div class="btn">Create QR</div><div class="card">{fakeqr(240, 9)}</div></div>'
    return f'<div class="scr">{hdr}{body}</div>'


def home_screen():
    icons = []
    for row, y in enumerate([300, 430, 560]):
        for c in range(4):
            x = 26 + c * 96
            if row == 1 and c < 3:
                col, ic, name = GEN[c]
                icons.append(f'<div class="hic" style="left:{x}px;top:{y}px;background:{col}">{ic}<div class="prog" style="--d:{ST[1] + .2 + c * .3:.2f}s"></div><span>{name}</span></div>')
            else:
                icons.append(f'<div class="hic dull" style="left:{x}px;top:{y}px"></div>')
    return f'<div class="home"><div class="clk">10:30</div><div class="dt">Monday</div>{"".join(icons)}</div>'


# Matching line icons for the end card (cream strokes, orange accents), 80x80
_FIND = lambda x, y: f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="none" stroke="#F5EFE6" stroke-width="4"/><rect x="{x+5}" y="{y+5}" width="6" height="6" fill="#F5EFE6"/>'
_MINIQR = lambda ox, oy: (_FIND(ox, oy) + _FIND(ox + 30, oy) + _FIND(ox, oy + 30)
    + "".join(f'<rect x="{ox+a}" y="{oy+b}" width="6" height="6" fill="#F5EFE6"/>' for a, b in [(32, 32), (40, 32), (32, 40), (24, 0), (24, 10), (0, 24), (10, 24), (24, 24), (40, 22)]))
_CORNERS = '<path d="M6 22V10a4 4 0 0 1 4-4h12M58 6h12a4 4 0 0 1 4 4v12M74 58v12a4 4 0 0 1-4 4H58M22 74H10a4 4 0 0 1-4-4V58" fill="none" stroke="#FF7A33" stroke-width="5" stroke-linecap="round"/>'
ICONS = {
 "doc": '<svg viewBox="0 0 80 80" width="80" height="80"><path d="M20 8h28l16 16v46a4 4 0 0 1-4 4H20a4 4 0 0 1-4-4V12a4 4 0 0 1 4-4z" fill="none" stroke="#F5EFE6" stroke-width="5" stroke-linejoin="round"/><path d="M48 8v16h16" fill="none" stroke="#F5EFE6" stroke-width="5" stroke-linejoin="round"/><path d="M26 40h28M26 50h28M26 60h18" stroke="#FF7A33" stroke-width="5" stroke-linecap="round"/></svg>',
 "qrscan": f'<svg viewBox="0 0 80 80" width="80" height="80">{_CORNERS}{_MINIQR(17, 17)}</svg>',
 "barcode": '<svg viewBox="0 0 80 80" width="80" height="80">' + _CORNERS + "".join(f'<rect x="{x}" y="22" width="{w}" height="36" fill="#F5EFE6"/>' for x, w in [(18, 4), (25, 2), (30, 5), (38, 2), (43, 4), (50, 2), (55, 5), (62, 2)]) + '<path d="M12 40h56" stroke="#EF4444" stroke-width="3" stroke-linecap="round"/></svg>',
 "qrgen": f'<svg viewBox="0 0 80 80" width="80" height="80">{_MINIQR(8, 8)}<circle cx="60" cy="60" r="17" fill="#FF7A33"/><path d="M60 51v18M51 60h18" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>',
}


parts = []

# 1 HOOK: three phones, three apps, each lit as the voice names it; frame 0 fully visible
s, e = ST[0], ST[1]
v = e - s - .6
d2, d3 = s + .2 + .36 * v, s + .2 + .62 * v
LAB = ["Scan<br>documents", "Scan QR &amp;<br>barcodes", "Make<br>QR codes"]
phones = ""
for k, (x, d) in enumerate(zip([40, 350, 660], [s, d2, d3])):
    phones += (f'<div class="mnum" style="left:{x}px;--d:{d:.2f}s{";animation-duration:1ms" if k == 0 else ""}">APP {k + 1}</div>'
               f'<div class="mp" style="left:{x}px;--d:{d:.2f}s{";animation-duration:1ms" if k == 0 else ""}"><div class="ph mini">{app_screen(k)}</div></div>'
               f'<div class="mlab" style="left:{x}px;--d:{d:.2f}s{";animation-duration:1ms" if k == 0 else ""}">{LAB[k]}</div>')
cnt = (f'<div class="cnt" style="--d:{s:.2f}s;--o:{d2:.2f}s;animation-duration:1ms,1ms">1 app…</div><div class="cnt" style="--d:{d2:.2f}s;--o:{d3:.2f}s">2 apps…</div>'
       f'<div class="cnt red" style="--d:{d3:.2f}s;--o:99s">3 apps 😩</div>')
parts.append(scene(ST, 0, cap('<em>3 different apps</em><br>just to scan? 🤯', s, None, "f0")
                   + f'<div class="shake2" style="position:absolute;inset:0;--d:{d3 + .5:.2f}s">{phones}</div>{cnt}', "first"))

# 2 PROBLEM: install 3 apps, open one, back, open the next... then it all collapses into one light
s, e = ST[1], ST[2]
t1, t2 = s + 1.5, s + 3.5
seq, tapz, t = "", "", t1
for k in range(3):
    x = 26 + k * 96 + 38 + 14
    tapz += f'<div class="tap" style="left:{x}px;top:{430 + 38 + 14}px;--d:{t - .15:.2f}s"></div>'
    seq += f'<div class="win" style="--d:{t:.2f}s;--o:{t + .5:.2f}s">{app_screen(k)}</div>'
    t += .68
rep = "".join(f'<div class="win cyc" style="--d:{t2 + k * .2 - .6:.2f}s">{app_screen(k)}</div>' for k in range(3))
body = (cap('Download.', s + .1, t1) + cap('Switch.', t1, t2) + cap('Repeat. 🔁', t2, None, "keep")
        + f'<div class="suck" style="position:absolute;inset:0;transform-origin:540px 970px;--d:{e - 1.0:.2f}s">'
        + f'<div class="shake2" style="position:absolute;inset:0;--d:{t2:.2f}s"><div class="ph">{home_screen()}{tapz}{seq}'
        + f'<div class="repw" style="--d:{t2:.2f}s">{rep}</div></div></div>'
        + f'<div class="ftag" style="--d:{s + .2:.2f}s;--o:{t1:.2f}s">⬇️ Install 3 apps</div>'
        + f'<div class="ftag" style="--d:{t1:.2f}s;--o:{t2:.2f}s">Open · close · open the next…</div>'
        + f'<div class="ftag red" style="--d:{t2:.2f}s;--o:99s">⏳ Time wasted</div></div>'
        + f'<div class="burst" style="top:970px;--d:{e - .6:.2f}s"></div>')
parts.append(scene(ST, 1, body))

# 3 REVEAL: meet Scannera
s, e = ST[2], ST[3]
parts.append(scene(ST, 2, f'''<div class="rays"></div>{cap('Meet <em>Scannera</em>', s + .1, s + 2.4)}{cap('Your <em>all-in-one</em><br>scanning app', s + 2.4, None, "keep small")}
<img class="bigicon" style="--d:{s:.2f}s" src="{ICON}"><div class="wordmark" style="--d:{s + .5:.2f}s">Scannera</div>'''))

# 4 DOCUMENT SCANNER: real crop -> pages -> finished scan
s, e = ST[3], ST[4]
t1, t2 = s + 2.0, s + 4.0
parts.append(scene(ST, 3, f'''{cap('Scan <em>documents</em>', s + .05, t1)}{cap('Create <em>PDFs</em>', t1, t2)}{cap('<em>Enhance</em> your pages', t2, None, "keep small")}
<div class="ph swing" style="--d:{s + .05:.2f}s"><img src="src/real/crop.png"><div class="tap" style="left:220px;top:782px;--d:{s + 1.4:.2f}s"></div>
{sw("src/real/pages.png", t1, f'<div class="tap" style="left:300px;top:768px;--d:{t1 + .8:.2f}s"></div>')}{sw("src/real/ocr-copy.png", t2)}</div>
<div class="ftag g" style="--d:{s + .8:.2f}s;--o:{t1:.2f}s">✂️ Edges found &amp; cropped</div>
<div class="ftag" style="--d:{t1 + .3:.2f}s;--o:{t2:.2f}s">📄 Pages → 1 PDF</div>
<div class="ftag g" style="--d:{t2 + .2:.2f}s;--o:{e:.2f}s">✨ Clean, sharp scan</div>'''))

# 5 QR + BARCODE: real QR result, barcode illustration, real history
s, e = ST[4], ST[5]
t1, t2 = s + 2.6, s + 5.0
bview = f'''<div class="bview" style="--d:{t1:.2f}s;--o:{t2:.2f}s"><div class="carton"><div class="sticker">{bars()}<div class="num">8 901234 567890</div>
<div class="rlaser" style="--d:{t1 + .1:.2f}s"></div></div></div>
<div class="bres" style="--d:{t1 + 1.2:.2f}s"><div class="h"><span>Scan result</span><span>✕</span></div><div class="v">8901234567890</div></div></div>'''
parts.append(scene(ST, 4, f'''{cap('Scan <em>QR codes</em>', s + .05, t1)}{cap('Scan <em>barcodes</em>', t1, t2)}{cap('Every scan <em>saved</em>', t2, None, "keep small")}
<div class="ph swing" style="--d:{s + .05:.2f}s"><img src="src/real/qr-scan-result.png"><div class="glowbox" style="top:590px;height:66px;--d:{s + 1.0:.2f}s"></div>
{bview}{sw("src/real/recent-scans.png", t2, f'<div class="glowbox" style="top:686px;height:84px;left:4px;right:4px;--d:{t2 + .3:.2f}s"></div>')}</div>
<div class="ftag" style="--d:{s + 1.2:.2f}s;--o:{t1:.2f}s">🔳 QR read instantly</div>
<div class="ftag" style="--d:{t1 + 1.3:.2f}s;--o:{t2:.2f}s">▮▮▮ Barcode read</div>
<div class="ftag g" style="--d:{t2 + .3:.2f}s;--o:{e:.2f}s">🕘 Saved in your history</div>'''))

# 6 QR GENERATOR + OFFLINE: real generator, then airplane mode
s, e = ST[5], ST[6]
t1 = s + 3.2
parts.append(scene(ST, 5, f'''{cap('Create your own<br><em>QR codes</em>', s + .05, t1, "small")}{cap('Works <em>offline</em> ✈️', t1, None, "keep")}
<div class="air" style="--d:{t1:.2f}s"><b>{PLANE.format(s=36)}</b>Airplane mode ON</div>
<div class="ph swing" style="--d:{s + .05:.2f}s"><img src="src/real/qr-generator.png">
<div class="cover" style="left:57px;top:131px;width:340px;height:27px;--d:{s + .4:.2f}s;--n:36"></div>
<div class="cover" style="left:57px;top:157px;width:120px;height:28px;--d:{s + 1.25:.2f}s;--n:11"></div>
<div class="tap" style="left:220px;top:240px;--d:{s + 2.1:.2f}s"></div><div class="qrcover" style="--d:{s + 2.3:.2f}s"></div></div>
<div class="ftag g" style="--d:{t1 + .3:.2f}s;--o:{e:.2f}s">📴 On your phone · nothing uploaded</div>'''))

# 7 CTA: four features around the icon, slogan, badge
s = ST[6]
feats = [("doc", "Document<br>Scanner", 70, 470), ("qrscan", "QR<br>Scanner", 770, 470), ("barcode", "Barcode<br>Scanner", 70, 760), ("qrgen", "QR<br>Generator", 770, 760)]
fh = "".join(f'<div class="feat" style="left:{x}px;top:{y}px;--d:{s + .1 + j * .15:.2f}s"><i>{ICONS[ic]}</i>{n}</div>' for j, (ic, n, x, y) in enumerate(feats))
parts.append(scene(ST, 6, f'''{cap('Stop <em>switching</em> apps', s + .05, s + 2.2)}{cap('<em>One app.</em><br>Everything scanned.', s + 2.2, None, "keep small")}
{fh}<img class="ficon" style="--d:{s:.2f}s" src="{ICON}">
<div class="slogan" style="--d:{s + .6:.2f}s">Download <em>Scannera</em> today</div>
<div class="free" style="--d:{s + 1.0:.2f}s;top:1170px">FREE TO START</div>
<img class="gpb" style="--d:{s + 1.3:.2f}s" src="src/google-play-badge.png" alt="Get it on Google Play">
<div class="fine2">Pro unlocks more · one-time purchase</div>
<div class="tm2">Google Play and the Google Play logo are trademarks of Google LLC.</div>''', "last"))

write(NAME, CSS, parts, ST, TOTAL)
