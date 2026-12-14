# Builds short-8-messy-paper.html (1080x1920, 25 s): messy paper -> scan -> clean page -> text copied. python3 gen.py
import json
Q = json.load(open('quad.json')); L = json.load(open('lines.json'))
PX, PY = 90, 330  # where the clean page sits on screen (900x1240, scale 1)
pts = " ".join(f"{x},{y}" for x, y in Q)
dots = "".join(f'<circle class="dot" cx="{x}" cy="{y}" r="22" style="--d:{3.5+i*.12:.2f}s;transform-origin:{x}px {y}px"/>' for i, (x, y) in enumerate(Q))
hl = ""
for i, (x, y, w, h) in enumerate(L):
    cls = "hl hi" if i == 7 else "hl"
    hl += f'<div class="{cls}" style="left:{PX+x-10}px;top:{PY+y+2}px;width:{w+20}px;height:{h-4}px;--d:{12.7+i*.16:.2f}s"></div>'
page = f'<img class="page" src="after.png" style="left:{PX}px;top:{PY}px" alt="">'
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Playfair+Display:wght@700;800&family=Noto+Sans+Devanagari:wght@600;700&display=block" rel="stylesheet">
<link rel="stylesheet" href="../common.css"><style>
:root{{--w:1080px;--h:1920px}}
.scene.first{{opacity:1;animation:sOut .4s var(--e) forwards}}
.cap{{position:absolute;left:60px;right:60px;top:110px;text-align:center;font:800 84px/1.08 "Playfair Display";text-shadow:0 6px 30px rgba(0,0,0,.7),0 2px 4px rgba(0,0,0,.8)}}
.cap em{{font-style:normal;color:var(--orange2)}}
.cap.sm{{font-size:72px}}
.full{{position:absolute;inset:0;width:100%;height:100%}}
.kb{{animation:kb 3s ease-out both}}@keyframes kb{{from{{transform:scale(1.08) rotate(-1deg)}}to{{transform:scale(1)}}}}
.page{{position:absolute;width:900px;height:1240px;box-shadow:0 30px 80px rgba(0,0,0,.55);border-radius:6px}}
.navybg{{position:absolute;inset:0;background:radial-gradient(900px 900px at 80% 10%,#1B2550,transparent 60%),radial-gradient(800px 800px at 0% 100%,#2A1A1A,transparent 60%),var(--navy)}}
/* viewfinder */
.vf-top,.vf-bot{{position:absolute;left:0;right:0;background:rgba(5,7,15,.82)}}.vf-top{{top:0;height:90px}}.vf-bot{{bottom:0;height:300px}}
.shutter{{position:absolute;left:50%;bottom:80px;width:150px;height:150px;margin-left:-75px;border-radius:50%;border:10px solid #fff;background:rgba(255,255,255,.25)}}
.shutter i{{position:absolute;inset:12px;border-radius:50%;background:#fff;animation:press .3s ease 4.55s both}}
@keyframes press{{50%{{transform:scale(.8)}}}}
.mode{{position:absolute;bottom:250px;left:0;right:0;text-align:center;font:700 30px Inter;letter-spacing:3px;color:var(--orange2)}}
svg.q{{position:absolute;inset:0}}
.poly{{fill:rgba(232,80,15,.14);stroke:var(--orange);stroke-width:8;stroke-dasharray:4400;stroke-dashoffset:4400;animation:draw .9s ease-out 3.0s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.dot{{fill:#fff;stroke:var(--orange);stroke-width:8;animation:pop .5s cubic-bezier(.34,1.56,.64,1) var(--d) both}}
.flash{{position:absolute;inset:0;background:#fff;opacity:0;animation:fl2 .5s ease 4.65s both}}
@keyframes fl2{{0%{{opacity:0}}20%{{opacity:1}}100%{{opacity:0}}}}
/* clean page arrives */
.arrive{{animation:arr 1s cubic-bezier(.22,.61,.36,1) 5.0s both}}
@keyframes arr{{from{{transform:perspective(1600px) rotateX(18deg) rotateZ(5deg) scale(.82);filter:brightness(.6) sepia(.5)}}to{{transform:none;filter:none}}}}
.chips{{position:absolute;left:0;right:0;top:1500px;display:flex;flex-direction:column;align-items:center;gap:18px}}
.chip{{font-size:40px;background:rgba(10,16,34,.92);border-color:rgba(255,122,51,.6)}}
/* wipe */
.after-layer{{position:absolute;inset:0;animation:wipe 2.6s cubic-bezier(.65,0,.35,1) 8.9s both}}
@keyframes wipe{{0%{{clip-path:inset(0 0 0 100%)}}55%{{clip-path:inset(0 0 0 0%)}}100%{{clip-path:inset(0 0 0 50%)}}}}
.divider{{position:absolute;top:0;bottom:0;width:8px;margin-left:-4px;background:#fff;box-shadow:0 0 30px rgba(255,255,255,.8);animation:divm 2.6s cubic-bezier(.65,0,.35,1) 8.9s both}}
@keyframes divm{{0%{{left:100%}}55%{{left:0%}}100%{{left:50%}}}}
.tag{{position:absolute;top:1560px;font:800 44px Inter;padding:14px 30px;border-radius:999px}}
.tag.b{{left:70px;background:rgba(0,0,0,.7)}}.tag.a{{right:70px;background:var(--orange)}}
.note{{position:absolute;bottom:40px;left:0;right:0;text-align:center;font:600 26px Inter;color:rgba(250,246,239,.75)}}
/* OCR */
.sweep{{position:absolute;left:{PX-30}px;width:960px;height:10px;border-radius:5px;background:#FFE3C2;box-shadow:0 0 30px 10px rgba(255,122,51,.8);animation:sw 1.3s ease-in-out 11.5s both}}
@keyframes sw{{from{{top:{PY}px;opacity:1}}90%{{opacity:1}}to{{top:{PY+1000}px;opacity:0}}}}
.hl{{position:absolute;border-radius:8px;background:rgba(232,80,15,.28);outline:3px solid rgba(232,80,15,.7);animation:hlin .35s ease var(--d) both}}
.hl.hi{{background:rgba(255,122,51,.45);outline-color:var(--orange2)}}
@keyframes hlin{{from{{opacity:0;transform:scaleX(.3);transform-origin:left}}to{{opacity:1;transform:none}}}}
.badge{{position:absolute;left:640px;top:{PY+L[7][1]+2}px;font:700 38px "Noto Sans Devanagari",Inter;background:var(--orange);padding:6px 24px;border-radius:999px;box-shadow:0 10px 30px rgba(0,0,0,.4)}}
/* copy + paste */
.copy{{position:absolute;left:390px;top:{PY+L[6][1]-110}px;font:700 44px Inter;color:var(--navy);background:#fff;padding:18px 40px;border-radius:20px;box-shadow:0 14px 40px rgba(0,0,0,.45)}}
.ripple{{position:absolute;left:470px;top:{PY+L[6][1]-90}px;width:80px;height:80px;border-radius:50%;background:rgba(232,80,15,.5);opacity:0;animation:rip .6s ease-out 16.3s forwards}}
@keyframes rip{{from{{transform:scale(.2);opacity:1}}to{{transform:scale(2.4);opacity:0}}}}
.sheet{{position:absolute;left:0;right:0;bottom:0;height:1000px;background:#ECE7DE;border-radius:50px 50px 0 0;box-shadow:0 -20px 60px rgba(0,0,0,.5);animation:up .7s cubic-bezier(.22,.61,.36,1) 16.8s both;padding:60px 60px}}
@keyframes up{{from{{transform:translateY(100%)}}to{{transform:none}}}}
.sheet .hd{{font:700 34px Inter;color:#5B6172;margin-bottom:34px}}
.bubble{{background:#fff;color:#141820;border-radius:34px 34px 8px 34px;padding:36px 42px;font:500 42px/1.45 Inter;margin-left:110px;box-shadow:0 6px 20px rgba(0,0,0,.08)}}
.bubble .dv{{font-weight:700}}
.toast{{position:absolute;left:50%;top:830px;transform:translateX(-50%);font:700 40px Inter;background:#141820;padding:18px 40px;border-radius:999px;white-space:nowrap}}
/* privacy */
.rows{{position:absolute;left:110px;right:110px;top:560px;display:flex;flex-direction:column;gap:56px}}
.row{{display:flex;align-items:center;gap:40px;font:800 70px "Playfair Display"}}
.row .ic{{width:150px;height:150px;border-radius:50%;background:rgba(250,246,239,.07);border:3px solid rgba(232,80,15,.6);display:grid;place-items:center;font-size:76px;flex:none}}
/* end */
.end{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;text-align:center;padding-bottom:200px}}
.end img{{width:280px;height:280px;border-radius:64px;box-shadow:0 30px 80px rgba(0,0,0,.5)}}
.end h1{{font:800 120px "Playfair Display"}}.end p{{font:600 52px/1.3 Inter;color:#D8D3CA}}
.pill{{font:800 56px Inter;padding:30px 60px;border-radius:999px;background:var(--orange);color:#fff}}
.pill2{{font:700 40px Inter;color:var(--cream);opacity:.85}}
</style></head><body>
<section class="scene first" style="--e:2.4s"><img class="full kb" src="messy.png" alt="">
<div class="cap">Can your phone<br>read <em>this</em>?</div></section>

<section class="scene" style="--s:2.4s;--e:4.9s"><img class="full" src="messy.png" alt="">
<svg class="q" viewBox="0 0 1080 1920"><polygon class="poly" points="{pts}"/>{dots}</svg>
<div class="vf-top"></div><div class="vf-bot"><div class="mode">DOCUMENT · AUTO</div><div class="shutter"><i></i></div></div>
<div class="cap sm fu" style="--d:2.7s">Edges found<br><em>automatically</em></div><div class="flash"></div></section>

<section class="scene" style="--s:4.9s;--e:8.8s"><div class="navybg"></div><div class="arrive">{page}</div>
<div class="cap sm fu" style="--d:5.4s;top:120px">Flat. Clean.<br><em>Readable.</em></div>
<div class="chips"><span class="chip pop" style="--d:6.2s">✓ Straightened</span><span class="chip pop" style="--d:6.6s">✓ Shadow removed</span><span class="chip pop" style="--d:7.0s">✓ Auto Enhance</span></div></section>

<section class="scene" style="--s:8.7s;--e:11.3s"><img class="full" src="messy.png" alt="">
<div class="after-layer"><div class="navybg"></div>{page}</div><div class="divider"></div>
<div class="tag b fade" style="--d:9s">Before</div><div class="tag a fade" style="--d:9s">After</div>
<div class="note">Illustration. Results depend on your photo.</div></section>

<section class="scene" style="--s:11.2s;--e:18.5s"><div class="navybg"></div>{page}<div class="sweep"></div>{hl}
<div class="badge pop" style="--d:14.4s">हिंदी ✓</div>
<div class="cap sm fu" style="--d:11.5s;top:100px">Text recognised.<br><em>Even Hindi.</em></div>
<div class="copy pop" style="--d:15.6s">Copy</div><div class="ripple"></div>
<div class="sheet"><div class="hd">Paste anywhere: chat, notes, email</div>
<div class="bubble">RENT RECEIPT · 05 Nov 2026<br>Received from Rohan Mehta<br>November 2026 · ₹ 12,500<br><span class="dv">किराया प्राप्त हुआ। धन्यवाद!</span></div></div>
<div class="toast pop" style="--d:16.5s">✓ Copied</div></section>

<section class="scene" style="--s:18.4s;--e:21.4s"><div class="navybg"></div>
<div class="cap sm fu" style="--d:18.6s;top:240px">All on <em>your phone</em></div>
<div class="rows"><div class="row fl" style="--d:19.0s"><span class="ic">✈️</span>Works offline</div>
<div class="row fl" style="--d:19.5s"><span class="ic">🔒</span>Nothing uploaded</div>
<div class="row fl" style="--d:20.0s"><span class="ic">👤</span>No account</div></div></section>

<section class="scene last" style="--s:21.3s"><div class="navybg"></div><div class="end">
<img class="pop" style="--d:21.5s" src="../../../docs/assets/icon.png" alt=""><h1 class="fu" style="--d:21.9s">Scannera</h1>
<p class="fu" style="--d:22.2s">Messy paper in.<br>Clean PDF and text out.</p>
<div class="pill pop" style="--d:22.6s">Free on Google Play</div><div class="pill2 fade" style="--d:23.0s">Search “Scannera”</div></div></section>
</body></html>'''
open('short-8-messy-paper.html', 'w').write(html); print('ok')
