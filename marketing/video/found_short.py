# "If found, scan me" Short / Reel: python3 found_short.py
# A QR tag with "If found, please call" + a number, for bags, keys, school bags and pet collars.
# Made with Scannera's QR generator (a Pro feature) on the phone, offline. Whoever finds the item scans
# it with their phone camera and sees the text. Claims: text QR (not a contact card), made offline,
# never uploaded, the details live inside the code so it never expires. The QR codes on screen are
# real and decode to the dummy text in src/qr-found.json. The generator and result screens are the
# app's real screens with the dummy text swapped in (found_screens.py).
import json
from shortkit import scene, end_card, timeline, write

NAME = "short-if-found"
ST, TOTAL = timeline(NAME, [2.6, 2.6, 4.6, 3.6, 3.4, 3.2, 3.0])
Q = json.load(open('src/qr-found.json'))['m']


def qr(px):
    n = len(Q); c = px / n
    r = "".join(f'<rect x="{x*c:.2f}" y="{y*c:.2f}" width="{c+.5:.2f}" height="{c+.5:.2f}"/>' for y, row in enumerate(Q) for x, v in enumerate(row) if v)
    return f'<svg width="{px}" height="{px}" viewBox="0 0 {px} {px}" fill="#0A1022">{r}</svg>'


CSS = """
.meme{position:absolute;left:60px;right:120px;top:230px;text-align:center;font:800 70px/1.12 Inter;color:#fff;
 text-shadow:0 0 1px #000,4px 4px 0 #000,-4px 4px 0 #000,4px -4px 0 #000,-4px -4px 0 #000,0 6px 0 #000,0 -6px 0 #000,6px 0 0 #000,-6px 0 0 #000}
.meme em{font-style:normal;color:#FFD23F}
/* lost bag on a belt */
.belt{position:absolute;left:-40px;right:-40px;top:1250px;height:70px;background:repeating-linear-gradient(90deg,#2A3146 0 60px,#353D56 60px 120px);border-top:6px solid #4B5470;
 animation:beltmove 1s linear infinite}
@keyframes beltmove{to{background-position:120px 0}}
.bag{position:absolute;left:250px;top:720px;width:520px;height:530px}
.bag .body{position:absolute;left:0;top:90px;width:520px;height:440px;border-radius:44px;background:linear-gradient(160deg,#C2410C,#7C2D12);box-shadow:0 40px 70px rgba(0,0,0,.55)}
.bag .body::before,.bag .body::after{content:"";position:absolute;top:40px;bottom:40px;width:16px;border-radius:8px;background:rgba(0,0,0,.18)}
.bag .body::before{left:120px}.bag .body::after{right:120px}
.bag .handle{position:absolute;left:180px;top:20px;width:160px;height:110px;border:22px solid #431407;border-bottom:0;border-radius:40px 40px 0 0}
.lone{animation:lonely 2.4s ease-in-out infinite alternate}
@keyframes lonely{to{transform:translateX(30px)}}
.qmark{position:absolute;left:640px;top:640px;font:900 150px Inter;color:#FF5A4E;animation:bob .6s ease-in-out infinite alternate}
@keyframes bob{to{transform:translateY(-20px) rotate(10deg)}}
.hint{position:absolute;left:0;right:0;top:1360px;text-align:center;font:800 44px Inter;color:#FCA5A5}
/* hook extras */
.sub2{position:absolute;left:0;right:0;top:430px;text-align:center;font:800 46px Inter;color:#FCA5A5}
.tag.glowt{box-shadow:0 0 0 8px #FF7A33,0 0 90px rgba(255,122,51,.75),0 40px 70px rgba(0,0,0,.6)}
.arrow{position:absolute;left:40px;top:700px;font:900 240px Inter;color:#FFD23F;text-shadow:0 0 40px rgba(255,210,63,.6);transform:rotate(-15deg);animation:poke2 .5s ease-in-out infinite alternate}
@keyframes poke2{to{transform:rotate(-15deg) translateX(30px)}}
/* tag */
.tag{position:absolute;left:300px;top:470px;width:480px;padding:30px 30px 26px;border-radius:30px;background:#FBF8F2;box-shadow:0 40px 70px rgba(0,0,0,.6);text-align:center;transform-origin:50% -60px;
 animation:swingtag 1.6s ease-in-out var(--d) infinite alternate}
@keyframes swingtag{from{transform:rotate(-7deg)}to{transform:rotate(7deg)}}
.tag::before{content:"";position:absolute;left:50%;top:-80px;width:6px;height:84px;margin-left:-3px;background:#431407}
.tag .hole{position:absolute;left:50%;top:14px;width:26px;height:26px;margin-left:-13px;border-radius:50%;background:#0A1022}
.tag .lbl{font:900 40px Inter;color:#E8500F;letter-spacing:.04em;white-space:nowrap;margin:20px 0 14px}
.tag .q{background:#fff;padding:16px;display:inline-block;border-radius:14px}
.tagwrap{position:absolute;inset:0;animation:pop .5s cubic-bezier(.34,1.56,.64,1) var(--d) both}
/* phone with real generator */
.ph2,.ph3{position:absolute;left:320px;top:560px;width:440px;height:857px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.ph2 img,.ph3 img{width:412px;height:803px;border-radius:46px;display:block}
.cover{position:absolute;background:#F1E9DE;transform-origin:right;animation:typecov .8s steps(var(--n),end) var(--d) both}
.cover::before{content:"";position:absolute;left:0;top:10%;width:4px;height:80%;background:#E8500F}
@keyframes typecov{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.qrcover{position:absolute;left:38px;top:360px;width:364px;height:363px;background:#F1E9DE;animation:unveil .8s cubic-bezier(.6,0,.4,1) var(--d) both}
.qrcover::after{content:"";position:absolute;left:-10px;right:-10px;bottom:-6px;height:8px;border-radius:4px;background:#FF7A33;box-shadow:0 0 24px 8px rgba(255,122,51,.6)}
@keyframes unveil{from{clip-path:inset(0 0 0 0)}to{clip-path:inset(100% 0 0 0)}}
.tap{position:absolute;left:220px;top:240px;width:20px;height:20px;margin:-10px;border-radius:50%;border:8px solid #FF7A33;opacity:0;animation:ring .6s ease-out var(--d) forwards}
@keyframes ring{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(6)}}
.air{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:440px;display:flex;align-items:center;gap:16px;font:800 38px Inter;color:#fff;background:#1D2642;border:3px solid #3B4A7A;border-radius:999px;padding:14px 30px}
.air .sw{width:88px;height:50px;border-radius:999px;background:#FF7A33;position:relative}
.air .sw::after{content:"";position:absolute;right:6px;top:6px;width:38px;height:38px;border-radius:50%;background:#fff}
/* stick it everywhere */
.grid{position:absolute;left:90px;right:130px;top:520px;display:grid;grid-template-columns:1fr 1fr;gap:34px}
.it{position:relative;height:400px;border-radius:40px;background:#141C33;border:2px solid #26304F;display:grid;place-items:center;animation:pop .45s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.it .e{font-size:190px;line-height:1}
.it .st{position:absolute;right:30px;bottom:66px;background:#fff;padding:8px;border-radius:10px;transform:rotate(8deg);box-shadow:0 10px 20px rgba(0,0,0,.45)}
.it .n{position:absolute;left:0;right:0;bottom:16px;text-align:center;font:800 34px Inter;color:var(--cream)}
/* finder scans */
.ph3{left:470px;top:560px}
.glowbox{position:absolute;left:22px;right:22px;top:590px;height:66px;border:6px solid #FF7A33;border-radius:20px;box-shadow:0 0 30px rgba(255,122,51,.6);animation:lockb .45s ease-out var(--d) both}
@keyframes lockb{from{opacity:0;transform:scale(1.15)}to{opacity:1;transform:none}}
.mini{position:absolute;left:110px;top:700px;padding:24px;background:#fff;border-radius:26px;transform:rotate(-7deg);box-shadow:0 30px 60px rgba(0,0,0,.5)}
.call{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1460px;font:800 46px Inter;padding:20px 38px;border-radius:999px;background:#22C55E;color:#06210F}
/* trust */
.chips{position:absolute;left:0;right:0;top:560px;display:flex;flex-direction:column;align-items:center;gap:30px}
.chip{font:800 54px Inter;padding:26px 48px;border-radius:999px;background:#10301E;color:#6EE7A0;white-space:nowrap}
"""

parts = []
# 0 hook at frame 0: the payoff up front, the tag on the bag with an arrow
parts.append(scene(ST, 0, f'''<div class="meme" style="font-size:84px;top:210px">Put <em>THIS</em> on<br>your bag 🎒</div>
<div class="sub2">before you ever lose it…</div>
<div class="bag" style="top:900px"><div class="handle"></div><div class="body"></div></div>
<div class="tagwrap"><div class="tag glowt" style="top:560px;--d:0s"><div class="hole"></div><div class="lbl">IF FOUND, SCAN ME</div><div class="q">{qr(300)}</div></div></div>
<div class="arrow">➜</div>''', "first"))
# 1 why: a lost bag cannot call you back
parts.append(scene(ST, 1, f'''<div class="meme">A lost bag can&rsquo;t<br><em>call you back</em> 😟</div>
<div class="bag lone"><div class="handle"></div><div class="body"></div></div><div class="qmark">?</div><div class="belt"></div>
<div class="hint">no name · no number · no way home</div>'''))
# 2 make it: real generator, typing, Enter, QR wipes in, airplane mode on
s = ST[2]
parts.append(scene(ST, 2, f'''<div class="meme">Make it in <em>10 seconds</em></div>
<div class="air up" style="--d:{s + .1:.2f}s">✈️ Airplane mode<span class="sw"></span></div>
<div class="ph2 swing" style="--d:{s + .05:.2f}s"><img src="src/real/found-generator.png">
<div class="cover" style="left:57px;top:131px;width:192px;height:27px;--d:{s + .5:.2f}s;--n:22"></div>
<div class="cover" style="left:57px;top:157px;width:168px;height:27px;--d:{s + 1.35:.2f}s;--n:15"></div>
<div class="tap" style="--d:{s + 2.3:.2f}s"></div><div class="qrcover" style="--d:{s + 2.55:.2f}s"></div></div>'''))
# 3 stick it everywhere
s = ST[3]
items = [("🎒", "School bag"), ("🔑", "Keys"), ("🐶", "Pet collar"), ("🧳", "Luggage")]
grid = "".join(f'<div class="it" style="--d:{s + .1 + j * .22:.2f}s"><div class="e">{e}</div><div class="st">{qr(90)}</div><div class="n">{n}</div></div>' for j, (e, n) in enumerate(items))
parts.append(scene(ST, 3, f'''<div class="meme">Stick it <em>everywhere</em></div><div class="grid">{grid}</div>'''))
# 4 the finder scans it (real result screen)
s = ST[4]
parts.append(scene(ST, 4, f'''<div class="meme">The finder <em>scans it</em> 📱</div>
<div class="mini">{qr(300)}</div>
<div class="ph3 swing" style="--d:{s + .05:.2f}s"><img src="src/real/found-result.png"><div class="glowbox" style="--d:{s + .9:.2f}s"></div></div>
<div class="call pop" style="--d:{s + 1.5:.2f}s">📞 …and calls you</div>'''))
# 5 trust
s = ST[5]
parts.append(scene(ST, 5, f'''<div class="meme">And it&rsquo;s <em>private</em> 🔒</div>
<div class="chips">{"".join(f'<div class="chip up" style="--d:{s + .2 + j * .35:.2f}s">{c}</div>' for j, c in enumerate(["✈️ Made offline", "☁️ Never uploaded", "♾️ Never expires"]))}</div>'''))
# 6 end
parts.append(scene(ST, 6, end_card(ST[6], "QR generator is a Pro feature · one-time purchase"), "last"))

write(NAME, CSS, parts, ST, TOTAL)
