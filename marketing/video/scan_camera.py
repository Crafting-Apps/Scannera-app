# "How to scan documents from mobile camera" Short (1080x1920): python3 scan_camera.py
# Targets the YouTube searches "how to scan documents from mobile camera" / "how to scan on android phone".
# Follows the Shorts v2 rules in shorts_v2.py: hook on screen at frame 0, hard cuts, brand at the end,
# content inside y 200..1450 and clear of the right-hand Shorts buttons.
import json, os

NAME = "short-scan-from-camera"
DUR = json.load(open('vo/durations.json')).get(NAME, []) if os.path.exists('vo/durations.json') else []
LEAD, TAIL = 0.2, 0.4
BASE = [3.2, 3.0, 2.6, 2.8, 2.8, 2.8, 2.6, 3.2]
L = [round(max(b, LEAD + x + TAIL), 2) for b, x in zip(BASE, DUR or [0] * len(BASE))]
ST = [0.0]
for x in L[:-1]: ST.append(round(ST[-1] + x, 2))
TOTAL = round(ST[-1] + L[-1], 2)
ICON = "../../docs/assets/icon.png"
PAGE = "src/scan-page.png"

CSS = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;700;800&family=Playfair+Display:wght@800&display=block" rel="stylesheet">
<link rel="stylesheet" href="common.css"><style>
:root{--w:1080px;--h:1920px}
body{background:var(--navy);perspective:1600px}
.orb{position:absolute;border-radius:50%;filter:blur(120px);opacity:.55}
.o1{width:900px;height:900px;left:-300px;top:-200px;background:#1E3A8A;animation:drift1 12s ease-in-out infinite alternate}
.o2{width:800px;height:800px;right:-320px;bottom:120px;background:#9A3412;animation:drift2 10s ease-in-out infinite alternate}
@keyframes drift1{to{transform:translate(260px,380px)}}@keyframes drift2{to{transform:translate(-240px,-420px)}}
.scene{position:absolute;inset:0;opacity:0;animation:on 1ms linear var(--s) forwards,off 1ms linear var(--e) forwards}
.scene.first{opacity:1;animation:off 1ms linear var(--e) forwards}
.scene.last{animation:on 1ms linear var(--s) forwards}
@keyframes on{to{opacity:1}}@keyframes off{to{opacity:0}}
.punch{position:absolute;inset:0;animation:punch .35s cubic-bezier(.2,.8,.2,1) var(--s) both}
@keyframes punch{from{transform:scale(1.1)}to{transform:none}}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none;z-index:20;animation:flash .3s ease-out var(--s) both}
@keyframes flash{0%{opacity:.45}100%{opacity:0}}
.up{animation:up .45s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
.pop{animation:pop .5s cubic-bezier(.34,1.56,.64,1) var(--d) both}
@keyframes pop{from{transform:scale(0)}to{transform:scale(1)}}
h1,h2{position:absolute;left:50px;right:50px;text-align:center;font-family:"Playfair Display";font-weight:800;color:var(--cream)}
h1{top:220px;font-size:108px;line-height:1.03}
h2{top:270px;font-size:100px;line-height:1.03}
h1 em,h2 em{font-style:normal;color:var(--orange2)}
.kick{position:absolute;left:0;right:0;top:200px;text-align:center;font:800 34px Inter;letter-spacing:.16em;text-transform:uppercase;color:var(--orange2)}
/* the table, and the page lying on it */
.table{position:absolute;left:90px;top:540px;width:860px;height:860px;border-radius:44px;overflow:hidden;
  background:repeating-linear-gradient(94deg,#6B4426 0 26px,#5E3B20 26px 60px,#74492A 60px 80px);box-shadow:0 40px 80px rgba(0,0,0,.5)}
.table::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 30% 20%,rgba(255,220,170,.18),transparent 60%)}
.page{position:absolute;left:200px;top:110px;width:460px;height:648px;background:url(%PAGE%) center/cover;border-radius:6px;box-shadow:0 24px 40px rgba(0,0,0,.45)}
.tilt{transform:perspective(1000px) rotateX(20deg) rotate(-9deg) translateY(10px)}
.bad{filter:sepia(.5) brightness(.8) contrast(.75) blur(1.2px)}
.bad::after{content:"";position:absolute;inset:0;border-radius:6px;background:radial-gradient(circle at 64% 30%,rgba(255,255,255,.9),rgba(255,255,255,.45) 14%,transparent 34%),linear-gradient(130deg,transparent 52%,rgba(25,14,4,.6))}
/* camera viewfinder over the table */
.vf{position:absolute;left:90px;top:540px;width:860px;height:860px;border-radius:44px;pointer-events:none}
.vf i{position:absolute;width:90px;height:90px;border:8px solid rgba(255,255,255,.85)}
.vf i:nth-child(1){left:36px;top:36px;border-right:0;border-bottom:0}.vf i:nth-child(2){right:36px;top:36px;border-left:0;border-bottom:0}
.vf i:nth-child(3){left:36px;bottom:36px;border-right:0;border-top:0}.vf i:nth-child(4){right:36px;bottom:36px;border-left:0;border-top:0}
.shutter{position:absolute;left:50%;bottom:-62px;margin-left:-62px;width:124px;height:124px;border-radius:50%;background:#fff;border:12px solid rgba(255,255,255,.4);background-clip:padding-box}
.xmark{position:absolute;right:60px;top:60px;width:150px;height:150px;border-radius:50%;background:#EF4444;color:#fff;display:grid;place-items:center;font:800 96px Inter;box-shadow:0 20px 40px rgba(0,0,0,.45);z-index:3}
.vmark{position:absolute;right:-40px;top:-40px;width:150px;height:150px;border-radius:50%;background:#22C55E;color:#fff;display:grid;place-items:center;font:800 90px Inter;box-shadow:0 20px 40px rgba(0,0,0,.45);z-index:3}
/* step 1: laser + corner lock, drawn inside the tilted page so they follow it */
.laser{position:absolute;left:-10px;right:-10px;height:8px;border-radius:4px;background:#FF7A33;box-shadow:0 0 30px 10px rgba(255,122,51,.65);animation:laser .9s ease-in-out var(--d) 2 alternate both}
@keyframes laser{from{top:2%}to{top:96%}}
.lock{position:absolute;inset:-14px;border:6px solid #22C55E;border-radius:10px;box-shadow:0 0 40px rgba(34,197,94,.6);animation:lock .45s ease-out var(--d) both}
.lock b{position:absolute;width:26px;height:26px;border-radius:50%;background:#22C55E;border:5px solid #fff}
.lock b:nth-child(1){left:-18px;top:-18px}.lock b:nth-child(2){right:-18px;top:-18px}.lock b:nth-child(3){left:-18px;bottom:-18px}.lock b:nth-child(4){right:-18px;bottom:-18px}
@keyframes lock{from{opacity:0;transform:scale(1.25)}to{opacity:1;transform:none}}
/* step 2: the page lifts off the table and lies flat */
.flatten{animation:flatten .9s cubic-bezier(.6,0,.2,1) var(--d) both}
@keyframes flatten{from{transform:perspective(1000px) rotateX(20deg) rotate(-9deg) translateY(10px)}to{transform:scale(1.22)}}
.tablefade{animation:tfade .6s ease var(--d) both}
@keyframes tfade{to{opacity:0}}
/* step 3: filter wipe */
.wipe{position:absolute;inset:0;border-radius:6px;background:url(%PAGE%) center/cover;filter:contrast(1.15) brightness(1.06);clip-path:inset(0 100% 0 0);animation:wipe .9s cubic-bezier(.6,0,.2,1) var(--d) both}
@keyframes wipe{to{clip-path:inset(0 0 0 0)}}
.wline{position:absolute;top:-20px;bottom:-20px;width:10px;border-radius:5px;background:#FF7A33;box-shadow:0 0 30px 8px rgba(255,122,51,.6);left:0;animation:wline .9s cubic-bezier(.6,0,.2,1) var(--d) both}
@keyframes wline{from{left:0;opacity:1}95%{opacity:1}to{left:100%;opacity:0}}
.chips{position:absolute;left:90px;right:130px;top:1430px;display:flex;justify-content:center;gap:18px}
.chip{font:800 34px Inter;padding:20px 30px;border-radius:999px;background:rgba(250,246,239,.1);color:#D8D3CA;white-space:nowrap}
.chip.on{background:var(--orange);color:#fff;animation:pop .45s cubic-bezier(.34,1.56,.64,1) var(--d) both}
/* PDF */
.pdf{position:absolute;left:340px;top:640px;width:400px;height:520px}
.pdf .doc{position:absolute;inset:0;background:#141C33;border-radius:24px;border:4px solid #26304F;box-shadow:0 40px 80px rgba(0,0,0,.5)}
.pdf .doc::before{content:"";position:absolute;right:-4px;top:-4px;width:120px;height:120px;background:linear-gradient(225deg,var(--navy) 50%,#26304F 50%);border-radius:0 24px 0 0}
.pdf .t{position:absolute;left:0;right:0;top:170px;text-align:center;font:800 120px Inter;color:#fff}
.pdf .n{position:absolute;left:0;right:0;top:330px;text-align:center;font:800 42px Inter;color:var(--orange2)}
.thumb{position:absolute;left:390px;top:700px;width:300px;height:422px;background:url(%PAGE%) center/cover;border-radius:8px;box-shadow:0 20px 40px rgba(0,0,0,.5);animation:into .6s cubic-bezier(.6,0,.4,1) var(--d) both}
@keyframes into{from{transform:translate(var(--x),var(--y)) rotate(var(--r))}to{transform:scale(.3);opacity:0}}
/* phone */
.phone{position:absolute;left:345px;top:560px;width:390px;height:780px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden;animation:swing .6s cubic-bezier(.2,.8,.2,1) var(--d) both}
.phone img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:47px;display:block}
@keyframes swing{from{transform:translateX(320px) rotateY(48deg) rotateZ(8deg) scale(.85);opacity:0}to{transform:rotateY(-10deg) rotateZ(-2deg)}}
.facts{position:absolute;left:90px;right:130px;top:1400px;display:flex;justify-content:center;gap:20px}
.fact{font:800 36px Inter;padding:20px 32px;border-radius:999px;background:#10301E;color:#6EE7A0;white-space:nowrap}
/* compare */
.half{position:absolute;top:560px;width:430px;height:740px;border-radius:32px;overflow:hidden}
.half.l{left:80px;background:repeating-linear-gradient(94deg,#6B4426 0 26px,#5E3B20 26px 60px,#74492A 60px 80px)}
.half.r{left:540px;background:#1B2547}
.half .page{left:55px;top:110px;width:320px;height:450px}
.lab{position:absolute;left:0;right:0;bottom:40px;text-align:center}
.lab span{font:800 46px Inter;padding:16px 34px;border-radius:999px}
.half.l .lab span{background:#3A1414;color:#FF8A8A}.half.r .lab span{background:#10301E;color:#6EE7A0}
/* end */
.endicon{position:absolute;left:540px;top:640px;width:260px;height:260px;margin-left:-130px;border-radius:62px;box-shadow:0 0 120px rgba(255,122,51,.55),0 30px 60px rgba(0,0,0,.5)}
.endname{position:absolute;left:0;right:0;top:960px;text-align:center;font:800 130px "Playfair Display";color:var(--cream)}
/* official badge, unaltered; its transparent margin is Google's required clear space */
.gpbadge{position:absolute;left:0;right:0;margin:0 auto;top:1110px;width:620px}
.fine{position:absolute;left:60px;right:60px;top:1370px;text-align:center;font:600 34px/1.4 Inter;color:var(--muted)}
.tm{position:absolute;left:60px;right:60px;top:1460px;text-align:center;font:600 24px Inter;color:rgba(138,145,165,.8)}
.bar{position:absolute;left:60px;right:60px;top:120px;height:12px;border-radius:6px;background:rgba(250,246,239,.15);overflow:hidden;z-index:30}
.bar i{display:block;height:100%;background:var(--orange);transform-origin:left;animation:barg linear both}
@keyframes barg{from{transform:scaleX(0)}to{transform:scaleX(1)}}
</style></head><body>
<div class="orb o1"></div><div class="orb o2"></div>
""".replace("%PAGE%", PAGE)


def scene(i, body, cls=""):
    s, e = ST[i], (ST[i + 1] if i + 1 < len(ST) else None)
    style = f"--s:{s}s" + (f";--e:{e}s" if e is not None else "")
    flash = '' if i == 0 else '<div class="flash"></div>'
    return f'<section class="scene {cls}" style="{style}"><div class="punch">{body}</div>{flash}</section>'


VF = '<div class="vf"><i></i><i></i><i></i><i></i><div class="shutter"></div></div>'
parts = []
# 0 hook: a plain photo of a document, crossed out (on screen at frame 0)
parts.append(scene(0, f'''<h1 style="font-size:90px;white-space:nowrap;top:250px">Stop <em>photographing</em><br>documents 📸</h1>
<div class="table"><div class="page tilt bad"></div></div>{VF}<div class="xmark" style="left:820px;top:500px;right:auto">✗</div>''', "first"))
# 1 point the camera: laser sweeps, edges lock on
s = ST[1]
parts.append(scene(1, f'''<div class="kick">Step 1 of 3</div><h2>Point the camera</h2>
<div class="table"><div class="page tilt bad" style="filter:none"><div class="laser" style="--d:{s + .15:.2f}s"></div>
<div class="lock" style="--d:{s + 1.5:.2f}s"><b></b><b></b><b></b><b></b></div></div></div>{VF}'''))
# 2 cropped and straightened
s = ST[2]
parts.append(scene(2, f'''<div class="kick">Step 2 of 3</div><h2>It straightens itself</h2>
<div class="table tablefade" style="--d:{s + .2:.2f}s"></div>
<div style="position:absolute;left:90px;top:540px;width:860px;height:860px"><div class="page flatten" style="--d:{s + .15:.2f}s;filter:sepia(.55) brightness(.8) contrast(.75)"></div></div>'''))
# 3 filter wipe: yellowed photo -> clean scan
s = ST[3]
parts.append(scene(3, f'''<div class="kick">Step 3 of 3</div><h2>Pick a filter</h2>
<div style="position:absolute;left:90px;top:540px;width:860px;height:860px"><div class="page" style="transform:scale(1.22)">
<div style="position:absolute;inset:0;border-radius:6px;background:inherit;filter:sepia(.55) brightness(.8) contrast(.75)"></div>
<div class="wipe" style="--d:{s + .35:.2f}s"></div><div class="wline" style="--d:{s + .35:.2f}s"></div></div></div>
<div class="chips"><div class="chip">Original</div><div class="chip on" style="--d:{s + 1.2:.2f}s">Magic Color</div><div class="chip">B&amp;W</div></div>'''))
# 4 save as one PDF: pages fly into the file
s = ST[4]
thumbs = "".join(f'<div class="thumb" style="--d:{s + .2 + j * .25:.2f}s;--x:{x}px;--y:{y}px;--r:{r}deg"></div>'
                 for j, (x, y, r) in enumerate([(-260, -180, -12), (280, -120, 10), (-200, 300, 8)]))
parts.append(scene(4, f'''<h2 style="top:240px">Save as <em>one PDF</em></h2>
<div class="pdf pop" style="--d:{s:.2f}s"><div class="doc"></div><div class="t">PDF</div><div class="n up" style="--d:{s + 1.0:.2f}s">3 pages · 1 file ✓</div></div>{thumbs}'''))
# 5 on your phone
s = ST[5]
parts.append(scene(5, f'''<h2 style="top:240px">All on <em>your phone</em></h2>
<div class="phone" style="--d:{s + .05:.2f}s"><img src="../../docs/assets/ui/privacy.png"></div>
<div class="facts"><div class="fact up" style="--d:{s + .6:.2f}s">No account</div><div class="fact up" style="--d:{s + .8:.2f}s">Works offline</div></div>'''))
# 6 photo vs scan
s = ST[6]
parts.append(scene(6, f'''<h2 style="top:240px">Photo <em>vs.</em> scan</h2>
<div class="half l"><div class="page tilt bad"></div><div class="lab"><span>✗ Photo</span></div></div>
<div class="half r pop" style="--d:{s + .3:.2f}s"><div class="page"></div><div class="lab"><span>✓ Scan</span></div></div>'''))
# 7 end
s = ST[7]
parts.append(scene(7, f'''<img class="endicon pop" style="--d:{s:.2f}s" src="{ICON}">
<div class="endname up" style="--d:{s + .2:.2f}s">Scannera</div>
<img class="gpbadge pop" style="--d:{s + .45:.2f}s" src="src/google-play-badge.png" alt="Get it on Google Play">
<div class="fine up" style="--d:{s + .7:.2f}s">Free to use · No account · Works offline</div>
<div class="tm">Google Play and the Google Play logo are trademarks of Google LLC.</div>''', "last"))

bar = f'<div class="bar"><i style="animation-duration:{TOTAL}s"></i></div>'
open(f'{NAME}.html', 'w').write(CSS + bar + "\n".join(parts) + "</body></html>")
f = 'vo/shorts-v2-timeline.json'
tl = json.load(open(f)) if os.path.exists(f) else {}
tl[NAME] = {"vo_starts": [round(x + LEAD, 2) for x in ST], "total": TOTAL}
json.dump(tl, open(f, 'w'))
print(NAME, TOTAL, "s", ST)
