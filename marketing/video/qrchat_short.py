# "No internet? We texted with QR codes" Short / Reel: python3 qrchat_short.py
# Two phones in airplane mode trade messages as QR codes: phone A makes a code with Scannera's QR
# generator (Pro), phone B scans it with Scannera's scanner, then replies the same way. Shows both the
# scanner and the generator working offline. Claims: reads QR codes and barcodes, makes text QR codes,
# no internet needed, nothing uploaded, every scan saved in history. Screens are the app's real
# generator / Scan result screens with the messages swapped in (chat_screens.py); every QR decodes.
import json
from shortkit import scene, end_card, timeline, write

NAME = "short-qr-chat"
ST, TOTAL = timeline(NAME, [3.0, 2.2, 3.8, 3.2, 4.6, 4.0, 3.0])
C = json.load(open('src/qr-chat.json'))
PLANE = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="currentColor" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>'


def qr(key, px):
    M = C[key]["m"]; n = len(M); c = px / n
    r = "".join(f'<rect x="{x*c:.2f}" y="{y*c:.2f}" width="{c+.5:.2f}" height="{c+.5:.2f}"/>' for y, row in enumerate(M) for x, v in enumerate(row) if v)
    return f'<svg width="{px}" height="{px}" viewBox="0 0 {px} {px}" fill="#0A1022">{r}</svg>'


CSS = """
.meme{position:absolute;left:60px;right:120px;top:230px;text-align:center;font:800 70px/1.12 Inter;color:#fff;
 text-shadow:0 0 1px #000,4px 4px 0 #000,-4px 4px 0 #000,4px -4px 0 #000,-4px -4px 0 #000,0 6px 0 #000,0 -6px 0 #000,6px 0 0 #000,-6px 0 0 #000}
.meme em{font-style:normal;color:#FFD23F}
/* two small phones */
.sp{position:absolute;top:560px;width:380px;height:718px;background:#0A1022;border-radius:54px;padding:12px;box-shadow:0 40px 80px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.sp img{width:356px;height:694px;border-radius:42px;display:block}
.sp.a{left:70px;transform:rotate(-5deg)}.sp.b{left:560px;transform:rotate(5deg)}
.who{position:absolute;top:1300px;width:380px;text-align:center;font:800 36px Inter;color:var(--cream)}
.apill{position:absolute;top:480px;width:380px;display:flex;justify-content:center}
.apill span{display:flex;align-items:center;gap:10px;font:800 28px Inter;color:#fff;background:#1D2642;border:3px solid #FF7A33;border-radius:999px;padding:10px 22px}
.apill b{color:#FF7A33;display:grid}
.fly{position:absolute;left:380px;top:760px;padding:12px;background:#fff;border-radius:16px;box-shadow:0 20px 40px rgba(0,0,0,.5);z-index:5;animation:fly 1.4s cubic-bezier(.5,0,.5,1) var(--d) infinite}
@keyframes fly{0%{transform:translate(-150px,60px) rotate(-20deg) scale(.7);opacity:0}15%{opacity:1}50%{transform:translate(0,-120px) rotate(0) scale(1)}85%{opacity:1}100%{transform:translate(150px,60px) rotate(20deg) scale(.7);opacity:0}}
.bigair{position:absolute;top:780px;width:380px;display:flex;justify-content:center;color:#FF7A33;filter:drop-shadow(0 0 30px rgba(255,122,51,.7));animation:pop .45s cubic-bezier(.34,1.56,.64,1) var(--d) both;z-index:3}
.dim{opacity:.4}
/* one big phone with a real screen */
.ph{position:absolute;left:320px;top:540px;width:440px;height:857px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.ph img{width:412px;height:803px;border-radius:46px;display:block}
.ph.r{left:480px}
.sw2{position:absolute;left:14px;top:14px;opacity:0;animation:on 1ms linear var(--d) forwards}
.cover{position:absolute;background:#F1E9DE;transform-origin:right;animation:typecov .7s steps(var(--n),end) var(--d) both}
.cover::before{content:"";position:absolute;left:0;top:10%;width:4px;height:80%;background:#E8500F}
@keyframes typecov{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.qrcover{position:absolute;left:38px;top:360px;width:364px;height:363px;background:#F1E9DE;animation:unveil .7s cubic-bezier(.6,0,.4,1) var(--d) both}
.qrcover::after{content:"";position:absolute;left:-10px;right:-10px;bottom:-6px;height:8px;border-radius:4px;background:#FF7A33;box-shadow:0 0 24px 8px rgba(255,122,51,.6)}
@keyframes unveil{from{clip-path:inset(0 0 0 0)}to{clip-path:inset(100% 0 0 0)}}
.tap{position:absolute;left:220px;top:240px;width:20px;height:20px;margin:-10px;border-radius:50%;border:8px solid #FF7A33;opacity:0;animation:ring .6s ease-out var(--d) forwards}
@keyframes ring{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(6)}}
.glowbox{position:absolute;left:22px;right:22px;top:590px;height:44px;border:6px solid #FF7A33;border-radius:16px;box-shadow:0 0 30px rgba(255,122,51,.6);animation:lockb .45s ease-out var(--d) both}
@keyframes lockb{from{opacity:0;transform:scale(1.15)}to{opacity:1;transform:none}}
.mini{position:absolute;left:100px;top:720px;padding:22px;background:#fff;border-radius:24px;transform:rotate(-7deg);box-shadow:0 30px 60px rgba(0,0,0,.5)}
.beam{position:absolute;left:96px;top:870px;width:340px;height:8px;border-radius:4px;background:#22C55E;box-shadow:0 0 30px 10px rgba(34,197,94,.55);transform:rotate(-7deg);animation:scan .7s ease-in-out var(--d) 2 alternate both}
@keyframes scan{from{transform:translateY(-120px) rotate(-7deg)}to{transform:translateY(150px) rotate(-7deg)}}
/* chat bubbles */
.bub{position:absolute;top:1420px;font:700 40px Inter;padding:18px 30px;border-radius:30px;white-space:nowrap;animation:pop .4s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.bub.l{left:90px;background:#F1E9DE;color:#0A1022;border-bottom-left-radius:8px}
.bub.r{right:130px;background:#E8500F;color:#fff;border-bottom-right-radius:8px}
.got{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1420px;font:800 44px Inter;padding:18px 36px;border-radius:999px;background:#22C55E;color:#06210F;animation:pop .4s cubic-bezier(.34,1.56,.64,1) var(--d) both}
/* why */
.chips{position:absolute;left:0;right:0;top:540px;display:flex;flex-direction:column;align-items:center;gap:26px}
.chip{font:800 50px Inter;padding:24px 44px;border-radius:999px;background:#141C33;border:3px solid #26304F;color:var(--cream);white-space:nowrap}
.chip.g{background:#10301E;border-color:#166534;color:#6EE7A0}
"""

APILL = f'<span><b>{PLANE.format(s=30)}</b>Airplane</span>'
parts = []
# 0 hook at frame 0: two phones, a QR code flying between them
parts.append(scene(ST, 0, f'''<div class="meme" style="font-size:64px">No internet? 📵<br>We <em>texted with QR&nbsp;codes</em>&nbsp;😂</div>
<div class="apill" style="left:70px">{APILL}</div><div class="apill" style="left:560px">{APILL}</div>
<div class="sp a"><img src="src/real/chat1-generator.png"></div><div class="sp b"><img src="src/real/chat1-result.png"></div>
<div class="fly" style="--d:0s">{qr("chat1", 150)}</div>''', "first"))
# 1 both in airplane mode
s = ST[1]
parts.append(scene(ST, 1, f'''<div class="meme">Both phones in<br><em>airplane mode</em> ✈️</div>
<div class="sp a dim"><img src="src/real/qr-generator.png"></div><div class="sp b dim"><img src="src/real/qr-scan-result.png"></div>
<div class="bigair" style="left:70px;--d:{s + .2:.2f}s">{PLANE.format(s=240)}</div><div class="bigair" style="left:560px;--d:{s + .5:.2f}s">{PLANE.format(s=240)}</div>
<div class="who" style="left:70px">Me</div><div class="who" style="left:560px">My friend</div>'''))
# 2 I type the message, the QR code appears
s = ST[2]
w1 = round(len(C["chat1"]["text"]) * 25 * 412 / 1080 + 12)
parts.append(scene(ST, 2, f'''<div class="meme">I typed a <em>message</em> 💬</div>
<div class="ph swing" style="--d:{s + .05:.2f}s"><img src="src/real/chat1-generator.png">
<div class="cover" style="left:57px;top:131px;width:{w1}px;height:27px;--d:{s + .5:.2f}s;--n:14"></div>
<div class="tap" style="--d:{s + 1.4:.2f}s"></div><div class="qrcover" style="--d:{s + 1.6:.2f}s"></div></div>
<div class="bub l" style="--d:{s + 1.3:.2f}s">Lunch at 1? 🍕</div>'''))
# 3 my friend scans it
s = ST[3]
parts.append(scene(ST, 3, f'''<div class="meme">My friend <em>scanned it</em> 📱</div>
<div class="mini">{qr("chat1", 300)}</div><div class="beam" style="--d:{s + .1:.2f}s"></div>
<div class="ph r swing" style="--d:{s + .05:.2f}s"><img src="src/real/chat1-result.png"><div class="glowbox" style="--d:{s + 1.1:.2f}s"></div></div>
<div class="got" style="--d:{s + 1.5:.2f}s">✓ Message received</div>'''))
# 4 the reply, the same way: generator on their phone, then the result on mine
s = ST[4]
w2 = round(len(C["chat2"]["text"]) * 25 * 412 / 1080 + 12)
parts.append(scene(ST, 4, f'''<div class="meme">They <em>replied</em> 💬</div>
<div class="ph"><img src="src/real/chat2-generator.png">
<div class="cover" style="left:57px;top:131px;width:{w2}px;height:27px;--d:{s + .2:.2f}s;--n:18"></div>
<div class="tap" style="--d:{s + 1.0:.2f}s"></div><div class="qrcover" style="--d:{s + 1.15:.2f}s"></div>
<div class="sw2" style="--d:{s + 2.5:.2f}s"><img src="src/real/chat2-result.png"><div class="glowbox" style="--d:{s + 2.8:.2f}s;left:8px;right:8px;top:576px"></div></div></div>
<div class="bub r" style="--d:{s + 2.9:.2f}s">Yes! Gate 2 at 1 👍</div>'''))
# 5 why it works
s = ST[5]
chips = [("", "🔳 Scans QR codes &amp; barcodes"), ("", "✏️ Makes QR codes"), ("g", "📴 No internet needed"), ("g", "🕘 Every scan saved")]
parts.append(scene(ST, 5, f'''<div class="meme">One app, <em>both ways</em></div>
<div class="chips">{"".join(f'<div class="chip {c} up" style="--d:{s + .15 + j * .3:.2f}s">{t}</div>' for j, (c, t) in enumerate(chips))}</div>'''))
# 6 end
parts.append(scene(ST, 6, end_card(ST[6], "Free to use · QR generator is Pro, one-time purchase"), "last"))

write(NAME, CSS, parts, ST, TOTAL)
