# "Turn your phone into a barcode scanner" Short: python3 barcode_short.py
# Targets the searches "bluetooth barcode scanner for mobile" / "how to make barcode scanner at home".
# Claims only what the app does: reads standard barcodes and QR codes on the device, lets you open,
# copy or share the result, keeps every scan in history, works offline. No price lookup, no
# checkout/inventory claims. Free code scans are limited; Pro makes them unlimited.
import random
from shortkit import scene, end_card, timeline, write

NAME = "short-barcode-scanner"
ST, TOTAL = timeline(NAME, [3.0, 2.4, 3.6, 3.9, 2.6, 2.8, 3.2])
rnd = random.Random(11)


def bars(w=440, h=190):
    xs, x = [], 0
    while x < w - 8:
        bw = rnd.choice([4, 4, 6, 9, 12]); xs.append(f'<rect x="{x}" y="0" width="{bw}" height="{h}"/>'); x += bw + rnd.choice([4, 5, 8])
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="#0A1022">{"".join(xs)}</svg>'


CSS = """
.gun{position:absolute;left:190px;top:600px;width:700px;height:640px}
.tag{position:absolute;left:640px;top:600px;transform:rotate(12deg);font:800 40px Inter;color:#0A1022;background:#FFD6BF;padding:22px 34px;border-radius:16px;box-shadow:0 16px 30px rgba(0,0,0,.4)}
.tag::before{content:"";position:absolute;left:-14px;top:50%;margin-top:-14px;width:28px;height:28px;border-radius:50%;background:var(--navy)}
.slideout{animation:slideout .5s cubic-bezier(.6,0,.4,1) var(--d) both}
@keyframes slideout{to{transform:translateX(-900px) rotate(-30deg);opacity:0}}
.stagephone{position:absolute;left:345px;top:540px}
.cam{position:absolute;inset:14px;border-radius:47px;background:radial-gradient(circle at 50% 40%,#3a3f52,#11141f 70%)}
.cam .lab{position:absolute;left:0;right:0;top:60px;text-align:center;font:700 30px Inter;color:#fff}
.cam .box{position:absolute;left:60px;right:60px;top:250px;height:220px}
.cam .box i{position:absolute;width:56px;height:56px;border:7px solid #fff}
.cam .box i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0;border-radius:14px 0 0 0}.cam .box i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0;border-radius:0 14px 0 0}
.cam .box i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0;border-radius:0 0 0 14px}.cam .box i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0;border-radius:0 0 14px 0}
.breath{animation:breath 1s ease-in-out var(--d) infinite alternate}
@keyframes breath{to{transform:scale(1.06)}}
/* camera view of a product */
.view{position:absolute;left:90px;top:520px;width:860px;height:880px;border-radius:44px;overflow:hidden;background:radial-gradient(circle at 40% 30%,#4b5063,#161925 75%);box-shadow:0 40px 80px rgba(0,0,0,.5)}
.carton{position:absolute;left:120px;top:110px;width:620px;height:560px;border-radius:18px;background:linear-gradient(160deg,#D9A066,#B97B42);transform:rotate(-4deg);box-shadow:0 30px 60px rgba(0,0,0,.45)}
.carton .stripe{position:absolute;left:0;right:0;top:40px;height:90px;background:rgba(255,255,255,.18)}
.sticker{position:absolute;left:70px;top:190px;width:480px;height:300px;background:#fff;border-radius:12px;padding:30px 20px 0;text-align:center}
.sticker .num{font:800 34px Inter;letter-spacing:.14em;color:#0A1022;margin-top:8px}
.rlaser{position:absolute;top:210px;height:240px;width:8px;border-radius:4px;background:#EF4444;box-shadow:0 0 30px 12px rgba(239,68,68,.55);animation:rlaser .55s ease-in-out var(--d) 2 alternate both}
@keyframes rlaser{from{left:80px}to{left:540px}}
.hit{position:absolute;left:60px;top:180px;width:500px;height:320px;border:8px solid #22C55E;border-radius:20px;box-shadow:0 0 50px rgba(34,197,94,.7);animation:lock .4s ease-out var(--d) both}
@keyframes lock{from{opacity:0;transform:scale(1.2)}to{opacity:1;transform:none}}
.sheet{position:absolute;left:0;right:0;bottom:0;height:300px;background:#F6EEE3;border-radius:40px 40px 0 0;padding:40px 50px;animation:sheet .45s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes sheet{from{transform:translateY(100%)}to{transform:none}}
.sheet .k{font:800 26px Inter;letter-spacing:.12em;color:#C2410C}
.sheet .v{font:800 58px Inter;letter-spacing:.06em;color:#0A1022;margin-top:8px}
.btns{display:flex;gap:18px;margin-top:28px}
.btns span{font:800 32px Inter;padding:16px 34px;border-radius:999px;border:3px solid #E7DDD1;color:#C2410C}
.btns span.on{background:#E8500F;border-color:#E8500F;color:#fff}
.corners{position:absolute;left:24%;top:42%;width:52%;height:24%;animation:lock .5s ease-out var(--d) both}
.corners i{position:absolute;width:70px;height:70px;border:10px solid #22C55E}
.corners i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0;border-radius:18px 0 0 0}.corners i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0;border-radius:0 18px 0 0}
.corners i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0;border-radius:0 0 0 18px}.corners i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0;border-radius:0 0 18px 0}
.acts{position:absolute;left:90px;right:130px;top:1400px;display:flex;justify-content:center;gap:20px}
.act{font:800 38px Inter;padding:20px 36px;border-radius:999px;background:var(--orange);color:#fff}
/* history */
.hist{position:absolute;left:90px;right:130px;top:560px;display:flex;flex-direction:column;gap:26px}
.row{display:flex;align-items:center;gap:30px;background:#F6EEE3;border-radius:32px;padding:30px 36px;box-shadow:0 20px 40px rgba(0,0,0,.35);animation:rowin .45s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes rowin{from{transform:translateX(-120%)}to{transform:none}}
.row .ic{width:110px;height:110px;border-radius:26px;background:#0A1022;color:#fff;display:grid;place-items:center;font-size:58px;flex:none}
.row .k{font:800 26px Inter;letter-spacing:.1em;color:#C2410C}
.row .v{font:800 42px Inter;color:#0A1022;margin-top:6px}
.row .t{margin-left:auto;font:700 26px Inter;color:#6B7184;white-space:nowrap}
/* offline */
.toggle{position:absolute;left:50%;top:700px;transform:translateX(-50%) scale(1.35);display:flex;align-items:center;gap:34px;background:#141C33;border:2px solid #26304F;border-radius:48px;padding:44px 56px;color:#F7EFE4;white-space:nowrap}
.toggle .pl{width:100px;height:100px;border-radius:50%;background:#FF7A33;color:#0A1022;display:grid;place-items:center}
.toggle .t{font:700 44px Inter}
.sw{width:150px;height:84px;border-radius:999px;background:#3A4359;position:relative;animation:swon .3s ease var(--d) both}
.sw b{position:absolute;left:8px;top:8px;width:68px;height:68px;border-radius:50%;background:#fff;animation:knob .3s ease var(--d) both}
@keyframes swon{to{background:#FF7A33}}@keyframes knob{to{left:74px}}
.facts{position:absolute;left:90px;right:130px;top:1060px;display:flex;justify-content:center;gap:20px}
.fact{font:800 38px Inter;padding:22px 34px;border-radius:999px;background:#10301E;color:#6EE7A0;white-space:nowrap}
"""

PLANE = '<svg viewBox="0 0 24 24" width="46" height="46"><path fill="currentColor" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>'
# A generic handheld barcode gun (no brand): head, red window, grip, trigger.
GUN = '''<svg class="gun" viewBox="0 0 700 640"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A4359"/><stop offset="1" stop-color="#1B2236"/></linearGradient></defs>
<path d="M90 120 Q90 70 140 70 L520 70 Q600 70 610 150 L620 230 Q625 270 585 275 L380 300 L330 580 Q322 620 282 612 L228 600 Q192 592 198 555 L240 300 L140 290 Q90 285 90 235 Z" fill="url(#g)" stroke="#55607A" stroke-width="6"/>
<rect x="560" y="110" width="30" height="130" rx="10" fill="#EF4444"/><rect x="566" y="116" width="18" height="118" rx="6" fill="#FCA5A5" opacity=".7"/>
<path d="M300 330 Q345 345 330 410 L300 405 Z" fill="#FF7A33"/>
<rect x="150" y="120" width="260" height="70" rx="20" fill="#0F1524"/><text x="280" y="167" text-anchor="middle" font-family="Inter" font-weight="800" font-size="34" fill="#6B7184">SCAN</text>
<path d="M620 175 L690 110 M620 175 L690 175 M620 175 L690 240" stroke="#EF4444" stroke-width="5" opacity=".7"/></svg>'''

parts = []
# 0 hook (frame 0): the extra gadget, crossed out
parts.append(scene(ST, 0, f'''<h1 style="font-size:90px">Don&rsquo;t buy a<br><em>barcode scanner</em> 🛑</h1>
{GUN}<div class="tag">+1 more gadget</div><div class="xmark" style="left:770px;top:1130px">✗</div>''', "first"))
# 1 the gun slides away, the phone swings in
s = ST[1]
parts.append(scene(ST, 1, f'''<h2>Your phone<br><em>already is one</em></h2>
<div class="slideout" style="--d:{s:.2f}s">{GUN}</div>
<div class="stagephone"><div class="phone swing" style="--d:{s + .2:.2f}s"><div class="cam"><div class="lab">Scan code</div>
<div class="box breath" style="--d:{s + .8:.2f}s"><i></i><i></i><i></i><i></i></div></div></div></div>'''))
# 2 barcode: laser, lock, result sheet
s = ST[2]
parts.append(scene(ST, 2, f'''<h2 style="top:250px">Any barcode,<br><em>instantly</em></h2>
<div class="view"><div class="carton"><div class="stripe"></div><div class="sticker">{bars()}<div class="num">8 901234 567890</div></div>
<div class="rlaser" style="--d:{s + .2:.2f}s"></div><div class="hit" style="--d:{s + 1.3:.2f}s"></div></div>
<div class="sheet" style="--d:{s + 1.6:.2f}s"><div class="k">BARCODE · EAN-13</div><div class="v">8 901234 567890</div>
<div class="btns"><span>Copy</span><span class="on">Share</span></div></div></div>'''))
# 3 QR codes too (real app screen)
s = ST[3]
parts.append(scene(ST, 3, f'''<h2>QR codes <em>too</em></h2>
<div class="stagephone" style="top:500px"><div class="phone swing" style="--d:{s + .05:.2f}s"><img src="src/qr-screen.png">
<div class="corners" style="--d:{s + .6:.2f}s"><i></i><i></i><i></i><i></i></div></div></div>
<div class="acts">{"".join(f'<div class="act pop" style="--d:{s + 1.1 + j * .15:.2f}s">{a}</div>' for j, a in enumerate(["Open", "Copy", "Share"]))}</div>'''))
# 4 history
s = ST[4]
rows = [("▮▮▮", "BARCODE · EAN-13", "8 901234 567890", "Just now"), ("🔳", "QR CODE", "scannera.in", "2 min ago"), ("▮▮▮", "BARCODE · CODE 128", "ABC-12345", "Yesterday")]
hist = "".join(f'<div class="row" style="--d:{s + .15 + j * .2:.2f}s"><div class="ic" style="{"font-size:40px;letter-spacing:-4px" if ic.startswith("▮") else ""}">{ic}</div>'
               f'<div><div class="k">{k}</div><div class="v">{v}</div></div><div class="t">{t}</div></div>' for j, (ic, k, v, t) in enumerate(rows))
parts.append(scene(ST, 4, f'''<h2>Every scan,<br><em>saved</em></h2><div class="hist" style="top:600px">{hist}</div>'''))
# 5 offline
s = ST[5]
parts.append(scene(ST, 5, f'''<h2>Works <em>offline</em></h2>
<div class="toggle"><div class="pl">{PLANE}</div><div class="t">Airplane mode</div><div class="sw" style="--d:{s + .4:.2f}s"><b style="--d:{s + .4:.2f}s"></b></div></div>
<div class="facts"><div class="fact up" style="--d:{s + .8:.2f}s">On your phone</div><div class="fact up" style="--d:{s + 1.0:.2f}s">No account</div></div>'''))
# 6 end
parts.append(scene(ST, 6, end_card(ST[6], "Free to use · Pro for unlimited scans"), "last"))

write(NAME, CSS, parts, ST, TOTAL)
