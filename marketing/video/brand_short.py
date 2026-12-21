# Brand Short for YouTube Shorts + Instagram Reels: python3 brand_short.py
# Hook: three "NO" stamps slam in (no subscription / no account / no internet needed), then fast feature
# cuts (scan -> clean, copy text incl. Hindi, QR, sign) and the one-time Pro line, brand at the end.
# Every claim is from scannera.in: offline, no account, OCR incl. Devanagari (free), QR scan/generate
# (generator is Pro), signing (Pro), Pro is a one-time purchase. Content stays inside y 200..1450 and
# x < 960, which is clear of both the Shorts and the Reels buttons and captions.
from shortkit import scene, end_card, timeline, write

NAME = "short-brand"
ST, TOTAL = timeline(NAME, [3.6, 2.6, 2.4, 2.2, 2.2, 2.6, 3.0])

CSS = """</style><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@600;700&family=Caveat:wght@700&display=block" rel="stylesheet"><style>
/* hook stamps */
.lead{position:absolute;left:0;right:0;top:330px;text-align:center;font:800 70px Inter;color:var(--cream)}
.stamps{position:absolute;left:0;right:0;top:520px;display:flex;flex-direction:column;align-items:center;gap:60px}
.stamp{font:800 82px Inter;letter-spacing:.02em;color:#FF5A4E;border:10px solid #FF5A4E;border-radius:26px;padding:10px 44px;white-space:nowrap;
 text-shadow:0 0 40px rgba(255,90,78,.45);box-shadow:0 0 60px rgba(255,90,78,.25),inset 0 0 40px rgba(255,90,78,.15);background:rgba(10,16,34,.6)}
.stamp small{display:block;font:800 40px Inter;letter-spacing:.2em;color:#FFB4AE;text-align:center;margin-bottom:-6px}
.slam{animation:slam .32s cubic-bezier(.3,1.6,.6,1) var(--d) both}
@keyframes slam{from{opacity:0;transform:scale(2.4) rotate(var(--r))}to{opacity:1;transform:rotate(var(--r))}}
.still{transform:rotate(var(--r))}
.shake{animation:shake .28s linear var(--d) both}
@keyframes shake{0%,100%{transform:none}20%{transform:translate(-14px,8px)}40%{transform:translate(12px,-10px)}60%{transform:translate(-8px,6px)}80%{transform:translate(6px,-4px)}}
.tagline{position:absolute;left:0;right:0;top:1250px;text-align:center;font:800 54px Inter;color:var(--orange2)}
/* scan: messy photo snaps into a clean scan */
.photo{position:absolute;left:250px;top:540px;width:560px;height:787px;border-radius:10px;box-shadow:0 40px 80px rgba(0,0,0,.6);
 animation:clean .55s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes clean{from{transform:rotate(-11deg) skewX(7deg) scale(.86) translate(-40px,30px);filter:brightness(.62) sepia(.55) contrast(.75) blur(1.2px)}
 to{transform:none;filter:none}}
.shade{position:absolute;inset:0;border-radius:10px;background:linear-gradient(120deg,rgba(0,0,0,.55),transparent 55%,rgba(60,30,0,.35));animation:fadeout .55s ease var(--d) both}
@keyframes fadeout{to{opacity:0}}
.frame{position:absolute;left:226px;top:516px;width:608px;height:835px;animation:lock .4s ease-out var(--d) both}
.frame i{position:absolute;width:90px;height:90px;border:12px solid #22C55E;filter:drop-shadow(0 0 18px rgba(34,197,94,.8))}
.frame i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0;border-radius:24px 0 0 0}.frame i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0;border-radius:0 24px 0 0}
.frame i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0;border-radius:0 0 0 24px}.frame i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0;border-radius:0 0 24px 0}
@keyframes lock{from{opacity:0;transform:scale(1.25)}to{opacity:1;transform:none}}
.chip{position:absolute;left:0;right:0;margin:0 auto;width:max-content;font:800 40px Inter;padding:18px 34px;border-radius:999px;background:#10301E;color:#6EE7A0;white-space:nowrap;z-index:4}
/* copy text */
.doc{position:absolute;left:130px;top:560px;width:820px;border-radius:30px;background:var(--cream);padding:50px 54px;box-shadow:0 40px 80px rgba(0,0,0,.5);color:#0A1022}
.ln{position:relative;font:600 46px/1.25 Inter;margin:14px 0;padding:6px 12px;border-radius:12px;white-space:nowrap}
.ln.hi{font-family:"Noto Sans Devanagari",Inter;font-weight:700}
.ln::before{content:"";position:absolute;inset:0;border-radius:12px;background:rgba(255,122,51,.35);transform-origin:left;animation:hl .35s ease-out var(--d) both;z-index:-1}
.ln{z-index:0}
@keyframes hl{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.lang{display:inline-block;font:800 26px Inter;letter-spacing:.12em;color:#fff;background:#E8500F;border-radius:999px;padding:6px 16px;margin-left:14px;vertical-align:middle}
.beam{position:absolute;left:20px;right:20px;height:10px;border-radius:5px;background:#FF7A33;box-shadow:0 0 30px 10px rgba(255,122,51,.55);animation:beam .9s ease-in-out var(--d) both}
@keyframes beam{from{top:30px;opacity:1}90%{opacity:1}to{top:calc(100% - 30px);opacity:0}}
.toast{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1300px;font:800 44px Inter;padding:22px 40px;border-radius:999px;background:#22C55E;color:#06210F;box-shadow:0 20px 40px rgba(0,0,0,.4)}
/* QR */
.phq{position:absolute;left:320px;top:500px;width:440px;height:857px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.phq img{width:412px;height:803px;border-radius:46px;display:block}
.qrcover{position:absolute;left:38px;top:360px;width:364px;height:363px;background:#F1E9DE;transform-origin:bottom;animation:unveil .7s cubic-bezier(.6,0,.4,1) var(--d) both}
@keyframes unveil{to{transform:scaleY(0)}}
.pro{display:inline-block;vertical-align:middle;font:800 34px Inter;letter-spacing:.08em;color:#0A1022;background:var(--orange2);border-radius:14px;padding:6px 16px;margin-left:16px;transform:translateY(-10px)}
/* sign */
.sheet{position:absolute;left:150px;top:560px;width:780px;height:760px;border-radius:30px;background:var(--cream);padding:60px;box-shadow:0 40px 80px rgba(0,0,0,.5)}
.gl{height:22px;border-radius:11px;background:#D9D1C5;margin:0 0 30px}
.signl{position:absolute;left:60px;right:60px;top:560px;border-top:5px solid #0A1022}
.signl span{position:absolute;left:0;top:16px;font:700 32px Inter;color:#6B7184}
.sig{position:absolute;left:90px;top:400px;font:700 150px Caveat;color:#1D3A8A;white-space:nowrap;clip-path:inset(0 100% 0 0);animation:draw 1.1s ease-in-out var(--d) forwards}
@keyframes draw{to{clip-path:inset(0 -5% 0 0)}}
.pen{position:absolute;left:0;top:0;font-size:90px;animation:pen 1.1s ease-in-out var(--d) both}
@keyframes pen{from{transform:translate(70px,420px)}to{transform:translate(620px,420px)}}
/* pay once */
.old{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:600px;font:800 64px Inter;color:#8A91A5;padding:24px 50px;border:4px solid #3A4359;border-radius:999px;white-space:nowrap}
.old::after{content:"";position:absolute;left:-20px;right:-20px;top:50%;height:12px;margin-top:-6px;border-radius:6px;background:#FF5A4E;transform-origin:left;animation:hl .3s ease-out var(--d) both;animation-delay:inherit}
.big{position:absolute;left:0;right:0;top:820px;text-align:center;font:800 150px/1 "Playfair Display";color:var(--cream)}
.big em{font-style:normal;color:var(--orange2)}
.vm{left:0;right:0;margin:0 auto;top:1160px}
"""


parts = []
# 0 hook: first stamp already on screen at frame 0, two more slam in with a shake
s = ST[0]
parts.append(scene(ST, 0, f'''<div class="lead">This scanner app has</div>
<div class="stamps">
<div class="stamp still" style="--r:-4deg"><small>NO</small>SUBSCRIPTION</div>
<div class="stamp slam" style="--r:3deg;--d:{s + .95:.2f}s"><small>NO</small>ACCOUNT</div>
<div class="stamp slam" style="--r:-2deg;--d:{s + 1.75:.2f}s"><small>NO</small>INTERNET NEEDED</div></div>
<div class="shake" style="position:absolute;inset:0;--d:{s + 1.05:.2f}s"></div>
<div class="tagline up" style="--d:{s + 2.5:.2f}s">…and it does everything 👇</div>''', "first"))
# 1 scan: a messy, tilted photo snaps into a clean, flat scan
s = ST[1]
parts.append(scene(ST, 1, f'''<h2 style="top:230px">Snap any <em>document</em></h2>
<div class="photo" style="--d:{s + .9:.2f}s"><img src="src/scan-page.png" style="width:100%;height:100%;border-radius:10px;display:block"><div class="shade" style="--d:{s + .9:.2f}s"></div></div>
<div class="frame" style="--d:{s + .45:.2f}s"><i></i><i></i><i></i><i></i></div>
<div class="chip pop" style="top:1380px;--d:{s + 1.5:.2f}s">✓ Cropped &amp; sharp</div>'''))
# 2 copy text, Hindi included
s = ST[2]
lines = [("Invoice No. 1024", ""), ("Total: 2,450.00", ""), ("नमस्ते, आपका स्वागत है", "hi")]
doc = "".join(f'<div class="ln {c}" style="--d:{s + .35 + j * .28:.2f}s">{t}{"<span class=lang>हिंदी</span>" if c else ""}</div>' for j, (t, c) in enumerate(lines))
parts.append(scene(ST, 2, f'''<h2 style="top:230px">Copy the <em>text</em></h2>
<div class="doc">{doc}<div class="beam" style="--d:{s + .2:.2f}s"></div></div>
<div class="toast pop" style="top:1080px;--d:{s + 1.35:.2f}s">📋 Copied</div>'''))
# 3 QR: real generator screen, the code is revealed
s = ST[3]
parts.append(scene(ST, 3, f'''<h2 style="top:230px">Make <em>QR codes</em></h2>
<div class="phq swing" style="--d:{s + .05:.2f}s"><img src="src/real/qr-generator.png"><div class="qrcover" style="--d:{s + .55:.2f}s"></div></div>'''))
# 4 sign
s = ST[4]
gl = "".join(f'<div class="gl" style="width:{w}%"></div>' for w in (100, 92, 97, 70, 88))
parts.append(scene(ST, 4, f'''<h2 style="top:230px">Sign <em>PDFs</em><span class="pro">PRO</span></h2>
<div class="sheet">{gl}<div class="signl"><span>Signature</span></div>
<div class="sig" style="--d:{s + .3:.2f}s">Your Name</div>
<div class="pen" style="--d:{s + .3:.2f}s">✍️</div></div>'''))
# 5 pay once
s = ST[5]
parts.append(scene(ST, 5, f'''<h2 style="top:230px">No monthly <em>fees</em></h2>
<div class="old" style="--d:{s + .35:.2f}s">Monthly subscription</div>
<div class="big up" style="--d:{s + .75:.2f}s">Pay <em>once.</em><br>Keep it.</div>
<div class="vmark pop vm" style="--d:{s + 1.2:.2f}s">✓</div>'''))
# 6 end
parts.append(scene(ST, 6, end_card(ST[6], "Free to use · Pro is a one-time purchase"), "last"))

write(NAME, CSS, parts, ST, TOTAL)
