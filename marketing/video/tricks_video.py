# Long-form 16:9 YouTube video: "10 phone scanning tricks" -> video-10-scan-tricks.html (1920x1080)
# python3 tricks_video.py, then render.js at 1920x1080. A listicle built for search and retention: a hook
# with before/after in the first seconds, a "TRICK n/10" counter, one visual per trick, and an outro with
# room on the right for YouTube end-screen elements. Claims follow scannera.in and the main video: edge
# finding and straightening, five filters, multi-page PDF with reorder/retake/crop, on-device OCR (English,
# Hindi, Marathi, Chinese, Japanese, Korean), search inside scans, ID/passport/business-card modes, signing
# (Pro), offline, no account, App Lock, Pro is a one-time purchase.
import json, os

NAME = "video-10-scan-tricks"
LEAD, TAIL = 0.35, 0.75
BASE = [6.5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 15]
dur = json.load(open('vo/durations.json'))[NAME]
L = [round(max(b, LEAD + x + TAIL), 2) for b, x in zip(BASE, dur)]
ST = [0.0]
for x in L[:-1]: ST.append(round(ST[-1] + x, 2))
TOTAL = round(ST[-1] + L[-1], 2)
PAGE = "src/scan-page.png"

CSS = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800&family=Playfair+Display:wght@800&family=Noto+Sans+Devanagari:wght@700&family=Caveat:wght@700&display=block" rel="stylesheet">
<link rel="stylesheet" href="common.css"><style>
:root{--w:1920px;--h:1080px}
body{width:1920px;height:1080px;overflow:hidden;background:var(--navy)}
.orb{position:absolute;border-radius:50%;filter:blur(140px);opacity:.5}
.o1{width:1100px;height:1100px;left:-400px;top:-500px;background:#1E3A8A;animation:d1 14s ease-in-out infinite alternate}
.o2{width:1000px;height:1000px;right:-380px;bottom:-460px;background:#9A3412;animation:d2 12s ease-in-out infinite alternate}
@keyframes d1{to{transform:translate(380px,260px)}}@keyframes d2{to{transform:translate(-320px,-240px)}}
.scene{position:absolute;inset:0;opacity:0;animation:on 1ms linear var(--s) forwards,off 1ms linear var(--e) forwards}
.scene.first{opacity:1;animation:off 1ms linear var(--e) forwards}
.scene.last{animation:on 1ms linear var(--s) forwards}
@keyframes on{to{opacity:1}}@keyframes off{to{opacity:0}}
.punch{position:absolute;inset:0;animation:punch .4s cubic-bezier(.2,.8,.2,1) var(--s) both}
@keyframes punch{from{transform:scale(1.06)}to{transform:none}}
.flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:20;animation:flash .3s ease-out var(--s) both}
@keyframes flash{0%{opacity:.35}100%{opacity:0}}
.up{animation:up .5s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes up{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
.pop{animation:pop .5s cubic-bezier(.34,1.56,.64,1) var(--d) both}
@keyframes pop{from{transform:scale(0)}to{transform:scale(1)}}
.fadein{animation:fadein .4s ease var(--d) both}@keyframes fadein{from{opacity:0}}
.fadeout{animation:fadeout .4s ease var(--d) both}@keyframes fadeout{to{opacity:0}}
@keyframes lock{from{opacity:0;transform:scale(1.2)}to{opacity:1;transform:none}}
@keyframes hl{from{transform:scaleX(0)}to{transform:scaleX(1)}}
/* counter */
.count{position:absolute;left:120px;top:70px;display:flex;align-items:center;gap:22px;z-index:30}
.count b{font:800 30px Inter;letter-spacing:.14em;color:var(--orange2)}
.segs{display:flex;gap:8px}.segs i{width:46px;height:10px;border-radius:5px;background:rgba(250,246,239,.16)}.segs i.on{background:var(--orange)}
/* left column */
.num{position:absolute;left:120px;top:170px;font:800 260px/1 "Playfair Display";color:var(--orange2);text-shadow:0 0 80px rgba(255,122,51,.35)}
.ttl{position:absolute;left:120px;top:470px;width:760px;font:800 84px/1.05 "Playfair Display";color:var(--cream)}
.ttl em{font-style:normal;color:var(--orange2)}
.sub{position:absolute;left:124px;top:720px;width:720px;font:600 38px/1.4 Inter;color:#B9BFD0}
.pro{display:inline-block;vertical-align:middle;font:800 32px Inter;letter-spacing:.08em;color:#0A1022;background:var(--orange2);border-radius:14px;padding:6px 16px;margin-left:14px;transform:translateY(-8px)}
/* right stage */
.stage{position:absolute;left:1000px;top:150px;width:800px;height:800px;border-radius:44px;background:#141C33;border:2px solid #26304F;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.45)}
.pg{position:absolute;left:225px;top:100px;width:350px;height:492px;border-radius:8px;box-shadow:0 30px 60px rgba(0,0,0,.55);display:block}
.lab{position:absolute;left:0;right:0;margin:0 auto;width:max-content;bottom:70px;font:800 38px Inter;padding:16px 32px;border-radius:999px;white-space:nowrap}
.lab.bad{background:#3B1416;color:#FF8A80}.lab.good{background:#10301E;color:#6EE7A0}
.corners{position:absolute;animation:lock .4s ease-out var(--d) both}
.corners i{position:absolute;width:64px;height:64px;border:10px solid #22C55E;filter:drop-shadow(0 0 14px rgba(34,197,94,.8))}
.corners i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0;border-radius:18px 0 0 0}.corners i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0;border-radius:0 18px 0 0}
.corners i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0;border-radius:0 0 0 18px}.corners i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0;border-radius:0 0 18px 0}
.corners.hunt i{border-color:#8A91A5;filter:none;animation:blink .5s steps(2) infinite}
@keyframes blink{50%{opacity:.25}}
/* 0 hook */
.hook{position:absolute;left:0;right:0;top:100px;text-align:center;font:800 104px/1.02 "Playfair Display";color:var(--cream)}
.hook em{font-style:normal;color:#FF5A4E}
.ba{position:absolute;top:330px;width:560px;height:620px;border-radius:36px;overflow:hidden;background:#141C33;border:2px solid #26304F}
.ba img{position:absolute;left:105px;top:40px;width:350px;height:492px;border-radius:8px}
.ba.b{left:330px}.ba.a{left:1030px}
.ba.b img{transform:rotate(-10deg) skewX(6deg) scale(.9);filter:brightness(.6) sepia(.6) contrast(.7) blur(1px)}
.ba .lab{bottom:26px}
.arrow{position:absolute;left:910px;top:560px;font:800 110px Inter;color:var(--orange2);animation:nudge .6s ease-in-out infinite alternate}
@keyframes nudge{to{transform:translateX(24px)}}
/* 1 glare */
.glare{position:absolute;left:250px;top:120px;width:320px;height:320px;border-radius:50%;background:radial-gradient(circle,#fff 0,#fff 25%,rgba(255,255,255,.75) 45%,rgba(255,255,255,0) 70%)}
/* 2 surface */
.table{position:absolute;inset:0;background:#E7E2D8;animation:dark .5s ease var(--d) both}
@keyframes dark{to{background:#1A1F2C}}
/* 3 angle */
.tilt{animation:straight .6s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes straight{from{transform:rotate(-14deg) skewX(9deg) scale(.82) translate(-30px,30px);filter:brightness(.8)}to{transform:none;filter:none}}
/* 4 filters */
.fpg{animation:filt 2.5s steps(1,end) var(--d) both}
@keyframes filt{0%{filter:brightness(.72) sepia(.55) contrast(.75)}20%{filter:grayscale(1) contrast(1.1)}40%{filter:grayscale(1) contrast(1.9) brightness(1.1)}60%{filter:brightness(1.15) contrast(1.15)}80%,100%{filter:contrast(1.2) saturate(1.2)}}
.sw{position:absolute;left:115px;top:640px;display:flex;gap:20px}
.sw img{width:98px;height:120px;object-fit:cover;object-position:top;border-radius:10px;border:5px solid transparent}
.ring{position:absolute;left:115px;top:640px;width:108px;height:130px;border:6px solid var(--orange2);border-radius:14px;animation:ring 2.5s steps(1,end) var(--d) both}
@keyframes ring{0%{transform:translateX(0)}20%{transform:translateX(118px)}40%{transform:translateX(236px)}60%{transform:translateX(354px)}80%,100%{transform:translateX(472px)}}
/* 5 multi-page */
.mp{position:absolute;left:260px;top:150px;width:280px;height:394px;border-radius:8px;box-shadow:0 20px 40px rgba(0,0,0,.5);animation:stack .6s cubic-bezier(.6,0,.3,1) var(--d) both}
@keyframes stack{from{transform:translate(var(--x),var(--y)) rotate(var(--r))}to{transform:translate(var(--sx),var(--sy))}}
.pdf{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:600px;display:flex;align-items:center;gap:18px;font:800 42px Inter;color:var(--cream);background:#E8500F;border-radius:22px;padding:20px 34px}
/* 6 copy text */
.doc{position:absolute;left:60px;right:60px;top:110px;border-radius:26px;background:var(--cream);padding:40px 44px;color:#0A1022}
.ln{position:relative;z-index:0;font:600 42px/1.25 Inter;margin:12px 0;padding:6px 12px;border-radius:12px;white-space:nowrap}
.ln.hi{font-family:"Noto Sans Devanagari",Inter;font-weight:700}
.ln::before{content:"";position:absolute;inset:0;border-radius:12px;background:rgba(255,122,51,.35);transform-origin:left;animation:hl .35s ease-out var(--d) both;z-index:-1}
.toast{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:560px;font:800 42px Inter;padding:20px 38px;border-radius:999px;background:#22C55E;color:#06210F}
.langs{position:absolute;left:30px;right:30px;top:680px;display:flex;justify-content:center;gap:10px}
.langs span{font:700 25px Inter;color:#B9BFD0;border:2px solid #3A4359;border-radius:999px;padding:8px 14px;white-space:nowrap}
/* 7 search */
.sbar{position:absolute;left:60px;right:60px;top:90px;height:110px;border-radius:999px;background:var(--cream);display:flex;align-items:center;padding:0 40px;gap:24px;font:600 46px Inter;color:#0A1022}
.typed{position:relative;white-space:nowrap}
.typed .cv{position:absolute;inset:-4px -6px;background:var(--cream);transform-origin:right;animation:type .8s steps(7) var(--d) both}
@keyframes type{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.res{position:absolute;left:60px;right:60px;display:flex;align-items:center;gap:26px;background:#1D2642;border-radius:26px;padding:24px 30px;font:700 38px Inter;color:var(--cream)}
.res i{font-style:normal;width:72px;height:92px;border-radius:8px;background:#FAF6EF;flex:none}
.res mark{background:rgba(255,122,51,.45);color:inherit;border-radius:8px;padding:0 6px}
.res.hit{border:5px solid var(--orange2);box-shadow:0 0 30px rgba(255,122,51,.45)}
.res small{display:block;font:600 26px Inter;color:#8A91A5;margin-top:6px}
/* 8 ID modes */
.idc{position:absolute;left:130px;top:150px;width:540px;height:340px;border-radius:26px;background:linear-gradient(135deg,#F7E7D3,#E9CDAE);box-shadow:0 30px 60px rgba(0,0,0,.5);padding:34px}
.idc .ph{position:absolute;left:34px;top:96px;width:140px;height:170px;border-radius:14px;background:#C9A27E}
.idc .t{font:800 34px Inter;letter-spacing:.14em;color:#7A4A1E}
.idc .l{position:absolute;left:200px;height:20px;border-radius:10px;background:rgba(122,74,30,.35)}
.modes{position:absolute;left:0;right:0;top:610px;display:flex;justify-content:center;gap:16px}
.modes span{font:800 32px Inter;padding:16px 26px;border-radius:999px;border:3px solid #3A4359;color:#B9BFD0;white-space:nowrap}
.modes span.on{background:#E8500F;border-color:#E8500F;color:#fff}
/* 9 sign */
.sheet{position:absolute;left:110px;top:90px;width:580px;height:600px;border-radius:24px;background:var(--cream);padding:50px}
.gl{height:20px;border-radius:10px;background:#D9D1C5;margin:0 0 26px}
.signl{position:absolute;left:50px;right:50px;top:470px;border-top:5px solid #0A1022}
.signl span{position:absolute;left:0;top:14px;font:700 28px Inter;color:#6B7184}
.sig{position:absolute;left:70px;top:330px;font:700 130px Caveat;color:#1D3A8A;white-space:nowrap;clip-path:inset(0 100% 0 0);animation:draw 1.2s ease-in-out var(--d) forwards}
@keyframes draw{to{clip-path:inset(0 -5% 0 0)}}
/* 10 private */
.lockic{position:absolute;left:0;right:0;margin:0 auto;top:110px;width:260px;height:300px}
.shack{transform-origin:200px 120px;animation:shut .45s cubic-bezier(.3,1.5,.6,1) var(--d) both}
@keyframes shut{from{transform:translateY(-50px)}to{transform:none}}
.chips{position:absolute;left:0;right:0;top:480px;display:flex;flex-direction:column;align-items:center;gap:18px}
.chip{font:800 38px Inter;padding:18px 34px;border-radius:999px;background:#10301E;color:#6EE7A0;white-space:nowrap}
/* outro */
.qq{position:absolute;left:120px;top:110px;width:900px;font:800 96px/1.04 "Playfair Display";color:var(--cream)}
.qq em{font-style:normal;color:var(--orange2)}
.cbub{position:absolute;left:120px;top:440px;display:flex;gap:16px}
.cbub span{font:800 44px Inter;width:84px;height:84px;border-radius:22px;background:#1D2642;color:var(--cream);display:grid;place-items:center}
.ename{position:absolute;left:120px;top:640px;display:flex;align-items:center;gap:30px;font:800 100px "Playfair Display";color:var(--cream)}
.ename img{width:130px;height:130px;border-radius:32px;box-shadow:0 0 80px rgba(255,122,51,.5)}
.gpb{position:absolute;left:96px;top:800px;width:480px}
.fine{position:absolute;left:600px;top:840px;font:600 32px/1.4 Inter;color:var(--muted)}
.tm{position:absolute;left:120px;top:1000px;font:600 22px Inter;color:rgba(138,145,165,.8)}
</style></head><body>
<div class="orb o1"></div><div class="orb o2"></div>
"""


def scene(i, body, cls=""):
    s, e = ST[i], (ST[i + 1] if i + 1 < len(ST) else None)
    style = f"--s:{s}s" + (f";--e:{e}s" if e is not None else "")
    fl = '' if i == 0 else '<div class="flash"></div>'
    return f'<section class="scene {cls}" style="{style}"><div class="punch">{body}</div>{fl}</section>'


def trick(i, title, sub, stage):
    s = ST[i]
    segs = "".join(f'<i class="{"on" if k < i else ""}"></i>' for k in range(10))
    return scene(i, f'''<div class="count"><b>TRICK {i}/10</b><div class="segs">{segs}</div></div>
<div class="num up" style="--d:{s:.2f}s">{i:02d}</div>
<div class="ttl up" style="--d:{s + .15:.2f}s">{title}</div>
<div class="sub up" style="--d:{s + .35:.2f}s">{sub}</div>
<div class="stage up" style="--d:{s + .1:.2f}s">{stage}</div>''')


def corners(x, y, w, h, d, hunt=False):
    return f'<div class="corners{" hunt" if hunt else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;--d:{d:.2f}s"><i></i><i></i><i></i><i></i></div>'


P = []
# 0 hook: before / after, on screen at frame 0
P.append(scene(0, f'''<div class="hook">You&rsquo;re scanning documents <em>wrong</em></div>
<div class="ba b"><img src="{PAGE}"><div class="lab bad">Your scan</div></div>
<div class="arrow">→</div>
<div class="ba a"><img src="{PAGE}"><div class="lab good">With 10 tricks</div></div>''', "first"))

s = ST[1]
P.append(trick(1, "Daylight,<br><em>not flash</em>", "Flash glare hides your text. Stand near a window instead.",
    f'''<img class="pg" src="{PAGE}"><div class="glare fadeout" style="--d:{s + 2.6:.2f}s"></div>
<div class="lab bad fadeout" style="--d:{s + 2.6:.2f}s">⚡ Flash glare</div><div class="lab good fadein" style="--d:{s + 2.8:.2f}s">☀️ Even daylight</div>'''))
s = ST[2]
P.append(trick(2, "Use a <em>dark</em><br>surface", "Contrast helps the app find the page edges instantly.",
    f'''<div class="table" style="--d:{s + 2.2:.2f}s"></div><img class="pg" src="{PAGE}">
<div class="fadeout" style="--d:{s + 2.2:.2f}s">{corners(195, 70, 410, 552, s + .4, True)}</div>{corners(195, 70, 410, 552, s + 2.5)}
<div class="lab good fadein" style="--d:{s + 2.8:.2f}s">✓ Edges found</div>'''))
s = ST[3]
P.append(trick(3, "Any <em>angle</em><br>works", "Scannera finds the corners and straightens the page.",
    f'''<img class="pg tilt" style="--d:{s + 1.8:.2f}s" src="{PAGE}">{corners(195, 70, 410, 552, s + 1.2)}
<div class="lab good fadein" style="--d:{s + 2.5:.2f}s">✓ Straightened</div>'''))
s = ST[4]
sw = "".join(f'<img src="{PAGE}" style="filter:{f}">' for f in ["brightness(.72) sepia(.55) contrast(.75)", "grayscale(1) contrast(1.1)", "grayscale(1) contrast(1.9) brightness(1.1)", "brightness(1.15) contrast(1.15)", "contrast(1.2) saturate(1.2)"])
P.append(trick(4, "Pick the right<br><em>filter</em>", "Five filters turn faded, grey pages crisp and clean.",
    f'''<img class="pg fpg" style="top:70px;--d:{s + 1.2:.2f}s" src="{PAGE}"><div class="sw">{sw}</div><div class="ring" style="--d:{s + 1.2:.2f}s"></div>'''))
s = ST[5]
pages = "".join(f'<img class="mp" src="{PAGE}" style="--d:{s + 1.3 + k * .3:.2f}s;--x:{x}px;--y:{y}px;--r:{r}deg;--sx:{k * 14}px;--sy:{k * 14}px">'
                for k, (x, y, r) in enumerate([(-200, 40, -14), (0, -30, 4), (200, 40, 13)]))
P.append(trick(5, "All pages,<br><em>one PDF</em>", "Scan a long document in one go. Reorder, retake or crop any page.",
    f'''{pages}<div class="pdf pop" style="--d:{s + 2.5:.2f}s">📄 1 PDF · 3 pages</div>'''))
s = ST[6]
lines = [("Invoice No. 1024", ""), ("Total: 2,450.00", ""), ("नमस्ते, आपका स्वागत है", "hi")]
doc = "".join(f'<div class="ln {c}" style="--d:{s + 1.2 + j * .35:.2f}s">{t}</div>' for j, (t, c) in enumerate(lines))
langs = "".join(f'<span class="pop" style="--d:{s + 3.5 + j * .15:.2f}s">{l}</span>' for j, l in enumerate(["English", "हिंदी", "मराठी", "中文", "日本語", "한국어"]))
P.append(trick(6, "Copy the<br><em>text</em>", "Scannera reads the words right on your phone.",
    f'''<div class="doc">{doc}</div><div class="toast pop" style="top:470px;--d:{s + 2.5:.2f}s">📋 Copied</div><div class="langs" style="top:620px">{langs}</div>'''))
s = ST[7]
res = [("<mark>Invoice</mark> – March", "Scanned 12 Mar · 2 pages", True), ("Rent agreement", "Scanned 3 Feb · 5 pages", False), ("Medical report", "Scanned 28 Jan · 1 page", False)]
rows = "".join(f'<div class="res up{" hit" if h else ""}" style="top:{250 + j * 170}px;--d:{s + 1.8 + j * .15:.2f}s"><i></i><div>{t}<small>{m}</small></div></div>' for j, (t, m, h) in enumerate(res))
P.append(trick(7, "Search <em>inside</em><br>your scans", "Type a word, find the document that contains it.",
    f'''<div class="sbar">🔍<span class="typed">invoice<span class="cv" style="--d:{s + 1.0:.2f}s"></span></span></div>{rows}'''))
s = ST[8]
P.append(trick(8, "Special <em>card</em><br>modes", "For ID cards, passports and business cards.",
    f'''<div class="idc"><div class="t">ID CARD</div><div class="ph"></div>
<div class="l" style="top:110px;width:260px"></div><div class="l" style="top:150px;width:200px"></div><div class="l" style="top:190px;width:240px"></div><div class="l" style="top:230px;width:150px"></div></div>
{corners(110, 130, 580, 380, s + 1.0)}
<div class="modes">{"".join(f'<span class="{"on " if j == 0 else ""}pop" style="--d:{s + 1.5 + j * .15:.2f}s">{m}</span>' for j, m in enumerate(["ID card", "Passport", "Business card"]))}</div>'''))
s = ST[9]
gl = "".join(f'<div class="gl" style="width:{w}%"></div>' for w in (100, 92, 97, 70, 88, 60))
P.append(trick(9, 'Sign <em>without</em><br>printing<span class="pro">PRO</span>', "Draw, type or photograph your signature.",
    f'''<div class="sheet">{gl}<div class="signl"><span>Signature</span></div><div class="sig" style="--d:{s + 1.3:.2f}s">Your Name</div></div>'''))
s = ST[10]
LOCK = f'''<svg class="lockic pop" style="--d:{s + .8:.2f}s" viewBox="0 0 260 300"><g class="shack" style="--d:{s + 1.4:.2f}s"><path d="M70 140 V95 a60 60 0 0 1 120 0 V140" fill="none" stroke="#FF7A33" stroke-width="26" stroke-linecap="round"/></g>
<rect x="30" y="130" width="200" height="160" rx="34" fill="#E8500F"/><circle cx="130" cy="200" r="22" fill="#0A1022"/><rect x="121" y="205" width="18" height="44" rx="9" fill="#0A1022"/></svg>'''
P.append(trick(10, "Keep it<br><em>private</em>", "Works offline, no account. App Lock guards your scans.",
    f'''{LOCK}<div class="chips">{"".join(f'<div class="chip up" style="--d:{s + 2.0 + j * .3:.2f}s">{c}</div>' for j, c in enumerate(["📴 Works offline", "🙅 No account", "🔒 App Lock"]))}</div>'''))
s = ST[11]
P.append(scene(11, f'''<div class="qq up" style="--d:{s:.2f}s">Which trick was <em>new</em> to you?</div>
<div class="cbub">{"".join(f'<span class="pop" style="--d:{s + .5 + k * .08:.2f}s">{k}</span>' for k in range(1, 11))}</div>
<div class="ename up" style="--d:{s + 3.8:.2f}s"><img src="../../docs/assets/icon.png">Scannera</div>
<img class="gpb pop" style="--d:{s + 4.4:.2f}s" src="src/google-play-badge.png" alt="Get it on Google Play">
<div class="fine up" style="--d:{s + 4.8:.2f}s">Free to use<br>Pro is a one-time purchase</div>
<div class="tm">Google Play and the Google Play logo are trademarks of Google LLC.</div>''', "last"))

open(f'{NAME}.html', 'w').write(CSS + "\n".join(P) + "</body></html>")
f = 'vo/shorts-v2-timeline.json'
tl = json.load(open(f)) if os.path.exists(f) else {}
tl[NAME] = {"vo_starts": [round(x + LEAD, 2) for x in ST], "total": TOTAL}
json.dump(tl, open(f, 'w'))
print(NAME, TOTAL, "s")
print("chapters:", [(i, f"{int(t // 60)}:{int(t % 60):02d}") for i, t in enumerate(ST)])
