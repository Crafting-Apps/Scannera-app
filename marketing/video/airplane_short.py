# "The airplane mode test" Short / Reel: python3 airplane_short.py
# Airplane mode on (a drawn Android quick-settings panel, not an app screen), then Scannera's real QR
# generator makes a code from text and a second phone scans it. Claims: the code is made on the phone
# with no internet, nothing is uploaded, the details live inside the code so it never expires; text
# QR only (number, Wi-Fi password, address, notes as text). No "100% secure" claim. The generator is
# Pro. Every QR on screen decodes to the text on the real screens (src/qr-details.json).
import json
from shortkit import scene, end_card, timeline, write

NAME = "short-airplane-test"
ST, TOTAL = timeline(NAME, [3.0, 2.8, 4.4, 4.0, 3.8, 3.8, 3.0])
Q = json.load(open('src/qr-details.json'))


def qr(px):
    n = len(Q); c = px / n
    r = "".join(f'<rect x="{x*c:.2f}" y="{y*c:.2f}" width="{c+.5:.2f}" height="{c+.5:.2f}"/>' for y, row in enumerate(Q) for x, v in enumerate(row) if v)
    return f'<svg width="{px}" height="{px}" viewBox="0 0 {px} {px}" fill="#0A1022">{r}</svg>'


PLANE = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="currentColor" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>'

CSS = """
.meme{position:absolute;left:60px;right:120px;top:230px;text-align:center;font:800 70px/1.12 Inter;color:#fff;
 text-shadow:0 0 1px #000,4px 4px 0 #000,-4px 4px 0 #000,4px -4px 0 #000,-4px -4px 0 #000,0 6px 0 #000,0 -6px 0 #000,6px 0 0 #000,-6px 0 0 #000}
.meme em{font-style:normal;color:#FFD23F}
.step{position:absolute;left:0;right:0;top:180px;text-align:center;font:800 32px Inter;letter-spacing:.18em;color:var(--orange2)}
/* hook */
.bigplane{position:absolute;left:0;right:0;margin:0 auto;width:420px;top:520px;color:#FF7A33;filter:drop-shadow(0 0 60px rgba(255,122,51,.6));animation:fly 2.4s ease-in-out infinite alternate}
@keyframes fly{from{transform:translate(-30px,20px) rotate(-8deg)}to{transform:translate(30px,-20px) rotate(8deg)}}
.offs{position:absolute;left:0;right:0;top:1000px;display:flex;justify-content:center;gap:26px}
.off{font:800 40px Inter;color:#FCA5A5;background:#3B1416;border:3px solid #7F1D1D;border-radius:999px;padding:16px 30px;white-space:nowrap}
.off s{text-decoration-thickness:5px}
.stamp{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1170px;font:900 80px Inter;color:#FF5A4E;border:10px solid #FF5A4E;border-radius:22px;padding:6px 36px;transform:rotate(-5deg);background:rgba(10,16,34,.6)}
/* quick settings */
.qs{position:absolute;left:325px;top:540px;width:430px;height:840px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.qs .scr{position:absolute;inset:14px;border-radius:46px;background:#1B1F2A;padding:60px 26px}
.qs .clock{font:600 64px Inter;color:#E5E7EB}
.qs .date{font:600 22px Inter;color:#9CA3AF;margin-bottom:34px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.tile{height:110px;border-radius:30px;background:#2D3343;color:#D1D5DB;display:flex;align-items:center;gap:12px;padding:0 18px;font:700 22px Inter}
.tile i{font-style:normal;font-size:34px}
.tile.air{animation:airon .3s ease var(--d) both}
@keyframes airon{to{background:#FF7A33;color:#1B1F2A}}
.tile.wifi,.tile.data{animation:dim .3s ease var(--d) both}
@keyframes dim{to{opacity:.35}}
.tap{position:absolute;width:20px;height:20px;margin:-10px;border-radius:50%;border:8px solid #FF7A33;opacity:0;animation:ring .6s ease-out var(--d) forwards}
@keyframes ring{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(6)}}
/* offline badge that stays on from here */
.badge{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:420px;display:flex;align-items:center;gap:14px;font:800 36px Inter;color:#fff;background:#1D2642;border:3px solid #FF7A33;border-radius:999px;padding:12px 28px;box-shadow:0 0 30px rgba(255,122,51,.35)}
.badge b{color:#FF7A33;display:grid}
/* real generator */
.ph2,.ph3{position:absolute;left:320px;top:540px;width:440px;height:857px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.ph2 img,.ph3 img{width:412px;height:803px;border-radius:46px;display:block}
.cover{position:absolute;background:#F1E9DE;transform-origin:right;animation:typecov .9s steps(var(--n),end) var(--d) both}
.cover::before{content:"";position:absolute;left:0;top:10%;width:4px;height:80%;background:#E8500F}
@keyframes typecov{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.qrcover{position:absolute;left:38px;top:360px;width:364px;height:363px;background:#F1E9DE;animation:unveil .8s cubic-bezier(.6,0,.4,1) var(--d) both}
.qrcover::after{content:"";position:absolute;left:-10px;right:-10px;bottom:-6px;height:8px;border-radius:4px;background:#FF7A33;box-shadow:0 0 24px 8px rgba(255,122,51,.6)}
@keyframes unveil{from{clip-path:inset(0 0 0 0)}to{clip-path:inset(100% 0 0 0)}}
/* scan */
.ph3{left:480px}
.mini{position:absolute;left:100px;top:700px;padding:24px;background:#fff;border-radius:26px;transform:rotate(-7deg);box-shadow:0 30px 60px rgba(0,0,0,.5)}
.glowbox{position:absolute;left:22px;right:22px;top:590px;height:66px;border:6px solid #FF7A33;border-radius:20px;box-shadow:0 0 30px rgba(255,122,51,.6);animation:lockb .45s ease-out var(--d) both}
@keyframes lockb{from{opacity:0;transform:scale(1.15)}to{opacity:1;transform:none}}
.pass{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1440px;font:900 62px Inter;color:#16A34A;border:9px solid #16A34A;border-radius:20px;padding:6px 30px;background:rgba(240,253,244,.95);transform:rotate(-4deg);
 animation:slam .35s cubic-bezier(.3,1.6,.6,1) var(--d) both}
@keyframes slam{from{opacity:0;transform:scale(2.2) rotate(-4deg)}to{opacity:1;transform:rotate(-4deg)}}
/* online vs on-phone */
.vs{position:absolute;left:80px;right:120px;top:540px;display:flex;flex-direction:column;gap:40px}
.card{border-radius:36px;padding:40px 44px;font-family:Inter;animation:up .5s cubic-bezier(.2,.8,.2,1) var(--d) both}
.card h4{margin:0 0 14px;font:800 30px Inter;letter-spacing:.14em}
.card p{margin:0;font:800 50px/1.25 Inter}
.card.bad{background:#2A1416;border:3px solid #7F1D1D}.card.bad h4{color:#FCA5A5}.card.bad p{color:#FDE2E1}
.card.good{background:#0F2A1B;border:3px solid #166534}.card.good h4{color:#6EE7A0}.card.good p{color:#ECFDF5}
/* uses */
.uses{position:absolute;left:90px;right:130px;top:520px;display:grid;grid-template-columns:1fr 1fr;gap:28px}
.use{height:250px;border-radius:36px;background:#141C33;border:2px solid #26304F;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;font:800 38px Inter;color:var(--cream);animation:pop .45s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.use i{font-style:normal;font-size:100px;line-height:1}
.never{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1120px;font:800 50px Inter;padding:22px 44px;border-radius:999px;background:#10301E;color:#6EE7A0}
"""

BADGE = f'<div class="badge"><b>{PLANE.format(s=40)}</b>Airplane mode ON</div>'
parts = []
# 0 hook at frame 0
parts.append(scene(ST, 0, f'''<div class="meme" style="font-size:66px">I turned on <em>airplane&nbsp;mode</em>…<br>and made a QR code ✈️</div>
<div class="bigplane">{PLANE.format(s=420)}</div>
<div class="offs"><div class="off">📶 <s>Wi-Fi</s></div><div class="off">📡 <s>Mobile data</s></div></div>
<div class="stamp">NO INTERNET</div>''', "first"))
# 1 quick settings: Wi-Fi and data off, airplane on
s = ST[1]
tiles = [("wifi", "📶", "Wi-Fi"), ("data", "📡", "Mobile data"), ("air", PLANE.format(s=34), "Airplane"), ("", "🔦", "Torch")]
tl = "".join(f'<div class="tile {c}" style="--d:{s + 1.0:.2f}s"><i>{e}</i>{n}</div>' for c, e, n in tiles)
parts.append(scene(ST, 1, f'''<div class="step">STEP 1</div><div class="meme">Airplane mode <em>ON</em></div>
<div class="qs swing" style="--d:{s + .05:.2f}s"><div class="scr"><div class="clock">10:39</div><div class="date">Offline test</div><div class="tiles">{tl}</div></div>
<div class="tap" style="left:120px;top:400px;--d:{s + .9:.2f}s"></div></div>'''))
# 2 make the code on the real generator, still offline
s = ST[2]
parts.append(scene(ST, 2, f'''<div class="step">STEP 2</div><div class="meme">Make the <em>QR code</em></div>{BADGE}
<div class="ph2 swing" style="--d:{s + .05:.2f}s"><img src="src/real/qr-generator.png">
<div class="cover" style="left:57px;top:131px;width:340px;height:27px;--d:{s + .5:.2f}s;--n:36"></div>
<div class="cover" style="left:57px;top:157px;width:120px;height:28px;--d:{s + 1.45:.2f}s;--n:11"></div>
<div class="tap" style="left:220px;top:240px;--d:{s + 2.4:.2f}s"></div><div class="qrcover" style="--d:{s + 2.65:.2f}s"></div></div>'''))
# 3 a friend scans it: test passed
s = ST[3]
parts.append(scene(ST, 3, f'''<div class="step">STEP 3</div><div class="meme">A friend <em>scans it</em> 📱</div>{BADGE}
<div class="mini">{qr(300)}</div>
<div class="ph3 swing" style="--d:{s + .05:.2f}s"><img src="src/real/qr-scan-result.png"><div class="glowbox" style="--d:{s + .9:.2f}s"></div></div>
<div class="pass" style="--d:{s + 1.6:.2f}s">TEST PASSED ✅</div>'''))
# 4 why it matters
s = ST[4]
parts.append(scene(ST, 4, f'''<div class="meme">Why it <em>matters</em> 🤔</div>
<div class="vs"><div class="card bad" style="--d:{s + .2:.2f}s"><h4>🌐 ONLINE QR MAKERS</h4><p>Need the internet.<br>You type on a website.</p></div>
<div class="card good" style="--d:{s + 1.2:.2f}s"><h4>📱 SCANNERA</h4><p>Made on your phone.<br>Nothing uploaded.</p></div></div>'''))
# 5 what to put in it
s = ST[5]
uses = [("📞", "Phone number"), ("📶", "Wi-Fi password"), ("📍", "Address"), ("📝", "Notes")]
parts.append(scene(ST, 5, f'''<div class="meme">Use it for</div>
<div class="uses">{"".join(f'<div class="use" style="--d:{s + .1 + j * .2:.2f}s"><i>{e}</i>{n}</div>' for j, (e, n) in enumerate(uses))}</div>
<div class="never up" style="--d:{s + 1.2:.2f}s">♾️ And it never expires</div>'''))
# 6 end
parts.append(scene(ST, 6, end_card(ST[6], "QR generator is a Pro feature · one-time purchase"), "last"))

write(NAME, CSS, parts, ST, TOTAL)
