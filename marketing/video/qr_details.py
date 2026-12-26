# "Make a QR code with your details" Short: python3 qr_details.py
# Targets the search "how to create qr code for personal details".
# Accuracy: Scannera's generator makes QR codes for links and text (a Pro feature). Details go in as
# plain text, so the video never promises a contact card that saves into the phone's contacts.
# All details shown are placeholders; the QR code is real and decodes to exactly that text.
import json, random
from shortkit import scene, end_card, timeline, write

NAME = "short-qr-details"
ST, TOTAL = timeline(NAME, [3.0, 2.8, 3.0, 3.2, 3.4, 3.2])
M = json.load(open('src/qr-details.json'))
N = len(M)
LINES = ["Your Name", "Phone: +91 00000 00000", "example.com"]  # in the QR as "Your Name / Phone: ... / example.com"
rnd = random.Random(5)


def qr(cell, d=None, spread=1.0):
    """QR modules as divs; with d set, they pop in one by one in random order."""
    cells = [(r, c) for r in range(N) for c in range(N) if M[r][c]]
    if d is not None: rnd.shuffle(cells)
    out = []
    for q, (r, c) in enumerate(cells):
        anim = f';animation:pop .3s cubic-bezier(.34,1.56,.64,1) {d + q / len(cells) * spread:.2f}s both' if d is not None else ''
        out.append(f'<i style="left:{c * cell}px;top:{r * cell}px;width:{cell}px;height:{cell}px{anim}"></i>')
    return f'<div class="qr" style="width:{N * cell}px;height:{N * cell}px">{"".join(out)}</div>'


CSS = """

/* real screenshots (1080x2104 after cropping the status and navigation bars) */
.shot1{position:absolute;left:90px;top:560px;width:900px;height:600px;border-radius:40px;overflow:hidden;box-shadow:0 50px 90px rgba(0,0,0,.55);background:#F1E9DE}
.shot1 img{width:900px;display:block}
.cover{position:absolute;background:#F1E9DE;transform-origin:right;animation:typecov .8s steps(var(--n),end) var(--d) both}
.cover::before{content:"";position:absolute;left:0;top:10%;width:5px;height:80%;background:#E8500F}
@keyframes typecov{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.ph2,.ph3{position:absolute;left:320px;top:520px;width:440px;height:857px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.ph3{left:470px;top:540px}
.ph2 img,.ph3 img{width:412px;height:803px;border-radius:46px;display:block}
.qrcover{position:absolute;left:38px;top:360px;width:364px;height:363px;background:#F1E9DE;animation:unveil .8s cubic-bezier(.6,0,.4,1) var(--d) both}
.qrcover::after{content:"";position:absolute;left:-10px;right:-10px;bottom:-6px;height:8px;border-radius:4px;background:#FF7A33;box-shadow:0 0 24px 8px rgba(255,122,51,.6)}
@keyframes unveil{from{clip-path:inset(0 0 0 0)}to{clip-path:inset(100% 0 0 0)}}
.tap{position:absolute;left:220px;top:240px;width:20px;height:20px;margin:-10px;border-radius:50%;border:8px solid #FF7A33;opacity:0;animation:ring .6s ease-out var(--d) forwards}
@keyframes ring{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(6)}}
.glowbox{position:absolute;left:22px;right:22px;top:590px;height:66px;border:6px solid #FF7A33;border-radius:20px;box-shadow:0 0 30px rgba(255,122,51,.6);animation:lockb .45s ease-out var(--d) both}
@keyframes lockb{from{opacity:0;transform:scale(1.15)}to{opacity:1;transform:none}}
.qr{position:relative}.qr i{position:absolute;background:#0A1022}
.pro{display:inline-block;vertical-align:middle;margin-left:16px;font:800 34px Inter;letter-spacing:.1em;padding:10px 22px;border-radius:999px;background:var(--orange2);color:var(--navy);position:relative;top:-10px}
/* business card */
.bcard{position:absolute;left:110px;top:620px;width:820px;height:500px;border-radius:36px;background:linear-gradient(150deg,#FAF6EF,#EDE3D3);box-shadow:0 50px 90px rgba(0,0,0,.55);transform:rotate(-4deg);display:flex;align-items:center;gap:44px;padding:0 54px;animation:float 2.4s ease-in-out infinite alternate}
@keyframes float{to{transform:rotate(-2deg) translateY(-14px)}}
.bcard .who{flex:1}
.bcard .nm{font:800 60px "Playfair Display";color:#0A1022}
.bcard .ln{font:700 30px Inter;color:#3A4359;margin-top:14px}
.bcard .acc{width:90px;height:10px;border-radius:5px;background:#E8500F;margin:22px 0}
.bcard .qrw{background:#fff;padding:22px;border-radius:20px;box-shadow:0 10px 24px rgba(0,0,0,.12)}
/* typing box */
.inbox{position:absolute;left:110px;top:580px;width:820px;border-radius:40px;background:#F6EEE3;box-shadow:0 50px 90px rgba(0,0,0,.55);padding:50px 56px}
.inbox .k{font:800 28px Inter;letter-spacing:.12em;color:#C2410C}
.field{margin-top:24px;border:4px solid #E8500F;border-radius:26px;padding:30px 34px;background:#fff;min-height:300px}
.tl{font:700 46px/1.5 Inter;color:#0A1022;white-space:nowrap;overflow:hidden;width:0;animation:type .55s steps(22,end) var(--d) forwards}
@keyframes type{to{width:100%}}
.caret{display:inline-block;width:5px;height:50px;background:#E8500F;vertical-align:middle;animation:blink .5s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.tabs{display:flex;gap:16px;margin-top:26px}
.tabs span{font:800 32px Inter;padding:16px 32px;border-radius:999px;border:3px solid #E7DDD1;color:#6B7184}
.tabs span.on{background:#0A1022;border-color:#0A1022;color:#fff}
/* generated */
.gen{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:560px;background:#fff;border-radius:44px;padding:56px;box-shadow:0 50px 90px rgba(0,0,0,.55)}
.btn{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1350px;font:800 44px Inter;padding:26px 60px;border-radius:999px;background:var(--orange);color:#fff;animation:press .5s ease var(--d) both}
@keyframes press{0%{transform:scale(1)}40%{transform:scale(.9)}100%{transform:scale(1)}}
.ripple{position:absolute;left:540px;top:1395px;width:20px;height:20px;margin:-10px;border-radius:50%;border:8px solid #FF7A33;opacity:0;animation:ring .7s ease-out var(--d) both}
@keyframes ring{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(30)}}
/* scan it */
.mini{position:absolute;left:120px;top:640px;width:420px;height:420px;background:#fff;border-radius:30px;padding:30px;transform:rotate(-6deg);box-shadow:0 30px 60px rgba(0,0,0,.5)}
.scanph{position:absolute;left:500px;top:560px;width:420px;height:820px;background:#0A1022;border-radius:62px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.scanph .scr{position:absolute;inset:14px;border-radius:48px;background:radial-gradient(circle at 50% 30%,#3a3f52,#11141f 70%);overflow:hidden}
.scanph .lab{position:absolute;left:0;right:0;top:50px;text-align:center;font:700 28px Inter;color:#fff}
.res{position:absolute;left:0;right:0;bottom:0;background:#F6EEE3;border-radius:36px 36px 0 0;padding:34px 34px 40px;animation:sheet .45s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes sheet{from{transform:translateY(100%)}to{transform:none}}
.res .k{font:800 22px Inter;letter-spacing:.12em;color:#C2410C}
.res .v{font:700 30px/1.45 Inter;color:#0A1022;margin-top:10px}
.beam{position:absolute;left:470px;top:820px;width:120px;height:8px;border-radius:4px;background:#22C55E;box-shadow:0 0 30px 10px rgba(34,197,94,.55);transform:rotate(-8deg);animation:beam .6s ease-out var(--d) 2 alternate both}
@keyframes beam{from{opacity:0;width:0}to{opacity:1;width:160px}}
/* link vs text */
.two{position:absolute;left:90px;right:130px;top:560px;display:flex;flex-direction:column;gap:34px}
.opt{display:flex;align-items:center;gap:34px;background:#F6EEE3;border-radius:36px;padding:40px 44px;box-shadow:0 24px 50px rgba(0,0,0,.4);animation:rowin .45s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes rowin{from{transform:translateX(-120%)}to{transform:none}}
.opt .ic{width:130px;height:130px;border-radius:32px;background:#0A1022;display:grid;place-items:center;font-size:70px;flex:none}
.opt .k{font:800 48px Inter;color:#0A1022}
.opt .v{font:700 32px/1.4 Inter;color:#5A6175;margin-top:8px}
.note{position:absolute;left:90px;right:130px;top:1250px;text-align:center;font:700 36px/1.4 Inter;color:#D8D3CA}
"""

parts = []
# 0 hook (frame 0): a business card with your QR code
parts.append(scene(ST, 0, f'''<h1 style="font-size:92px">Put your details<br>in a <em>QR code</em> 📇</h1>
<div class="bcard"><div class="who"><div class="nm">{LINES[0]}</div><div class="acc"></div>
<div class="ln">{LINES[1].replace("Phone: ", "")}</div><div class="ln">{LINES[2]}</div></div><div class="qrw">{qr(9)}</div></div>''', "first"))
# 1 type your details: the real generator screen (top part), text revealed as if typed
s = ST[1]
parts.append(scene(ST, 1, f'''<div class="kick">Step 1</div><h2>Type your <em>details</em></h2>
<div class="shot1"><img src="src/real/qr-generator.png">
<div class="cover" style="left:75px;top:255px;width:770px;height:80px;--d:{s + .3:.2f}s;--n:30"></div>
<div class="cover" style="left:75px;top:324px;width:330px;height:72px;--d:{s + 1.2:.2f}s;--n:12"></div></div>'''))
# 2 tap Enter: the real screen in a phone; the QR code wipes in
s = ST[2]
parts.append(scene(ST, 2, f'''<div class="kick">Step 2</div><h2>Tap Enter<span class="pro">PRO</span></h2>
<div class="ph2 swing" style="--d:{s:.2f}s"><img src="src/real/qr-generator.png">
<div class="qrcover" style="--d:{s + .6:.2f}s"></div><div class="tap" style="--d:{s + .35:.2f}s"></div></div>'''))
# 3 anyone can scan it: the real scan result
s = ST[3]
parts.append(scene(ST, 3, f'''<div class="kick">Step 3</div><h2>Anyone can <em>scan it</em></h2>
<div class="mini">{qr(10)}</div><div class="beam" style="--d:{s + .3:.2f}s"></div>
<div class="ph3 swing" style="--d:{s + .05:.2f}s"><img src="src/real/qr-scan-result.png"><div class="glowbox" style="--d:{s + 1.0:.2f}s"></div></div>'''))
# 4 link or text
s = ST[4]
parts.append(scene(ST, 4, f'''<h2>Link <em>or</em> text</h2>
<div class="two"><div class="opt" style="--d:{s + .15:.2f}s"><div class="ic">🔗</div><div><div class="k">Link</div><div class="v">Opens your website<br>or profile</div></div></div>
<div class="opt" style="--d:{s + .45:.2f}s"><div class="ic">📝</div><div><div class="k">Text</div><div class="v">Shows your name,<br>number and more</div></div></div></div>
<div class="note up" style="--d:{s + 1.0:.2f}s">Print it on cards, flyers or your shop counter</div>'''))
# 5 end
parts.append(scene(ST, 5, end_card(ST[5], "Free to use · QR generator is a Pro feature"), "last"))

write(NAME, CSS, parts, ST, TOTAL)
