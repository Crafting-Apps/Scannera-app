# Shared pieces for the v2-style Shorts (1080x1920): base CSS, timing, scene wrapper, end card.
# Rules (see shorts_v2.py): hook on screen at frame 0, hard cuts with a short flash, brand only at the
# end, content inside y 200..1450 and clear of the right-hand Shorts buttons (x < 960 below y 900).
import json, os

ICON = "../../docs/assets/icon.png"
LEAD, TAIL = 0.2, 0.4


def timeline(name, base):
    """Scene start times: each scene lasts at least its base length, or its voice line plus padding."""
    dur = json.load(open('vo/durations.json')).get(name, []) if os.path.exists('vo/durations.json') else []
    L = [round(max(b, LEAD + x + TAIL), 2) for b, x in zip(base, dur or [0] * len(base))]
    st = [0.0]
    for x in L[:-1]: st.append(round(st[-1] + x, 2))
    return st, round(st[-1] + L[-1], 2)


BASE_CSS = """<!DOCTYPE html><html><head><meta charset="utf-8">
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
.swing{animation:swing .6s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes swing{from{transform:translateX(320px) rotateY(48deg) rotateZ(8deg) scale(.85);opacity:0}to{transform:rotateY(-10deg) rotateZ(-2deg)}}
h1,h2{position:absolute;left:50px;right:50px;text-align:center;font-family:"Playfair Display";font-weight:800;color:var(--cream)}
h1{top:240px;font-size:100px;line-height:1.03}
h2{top:250px;font-size:96px;line-height:1.03}
h1 em,h2 em{font-style:normal;color:var(--orange2)}
.kick{position:absolute;left:0;right:0;top:190px;text-align:center;font:800 34px Inter;letter-spacing:.16em;text-transform:uppercase;color:var(--orange2)}
.phone{width:390px;height:780px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden;position:relative}
.phone>img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:47px;display:block}
.xmark,.vmark{position:absolute;width:150px;height:150px;border-radius:50%;color:#fff;display:grid;place-items:center;font:800 96px Inter;box-shadow:0 20px 40px rgba(0,0,0,.45);z-index:3}
.xmark{background:#EF4444}.vmark{background:#22C55E}
.endicon{position:absolute;left:540px;top:640px;width:260px;height:260px;margin-left:-130px;border-radius:62px;box-shadow:0 0 120px rgba(255,122,51,.55),0 30px 60px rgba(0,0,0,.5)}
.endname{position:absolute;left:0;right:0;top:960px;text-align:center;font:800 130px "Playfair Display";color:var(--cream)}
/* official badge, unaltered; its transparent margin is Google's required clear space */
.gpbadge{position:absolute;left:0;right:0;margin:0 auto;top:1110px;width:620px}
.fine{position:absolute;left:60px;right:60px;top:1370px;text-align:center;font:600 34px/1.4 Inter;color:var(--muted)}
.tm{position:absolute;left:60px;right:60px;top:1460px;text-align:center;font:600 24px Inter;color:rgba(138,145,165,.8)}
.bar{position:absolute;left:60px;right:60px;top:120px;height:12px;border-radius:6px;background:rgba(250,246,239,.15);overflow:hidden;z-index:30}
.bar i{display:block;height:100%;background:var(--orange);transform-origin:left;animation:barg linear both}
@keyframes barg{from{transform:scaleX(0)}to{transform:scaleX(1)}}
"""


def scene(st, i, body, cls=""):
    s, e = st[i], (st[i + 1] if i + 1 < len(st) else None)
    style = f"--s:{s}s" + (f";--e:{e}s" if e is not None else "")
    flash = '' if i == 0 else '<div class="flash"></div>'
    return f'<section class="scene {cls}" style="{style}"><div class="punch">{body}</div>{flash}</section>'


def end_card(s, fine):
    return f'''<img class="endicon pop" style="--d:{s:.2f}s" src="{ICON}">
<div class="endname up" style="--d:{s + .2:.2f}s">Scannera</div>
<img class="gpbadge pop" style="--d:{s + .45:.2f}s" src="src/google-play-badge.png" alt="Get it on Google Play">
<div class="fine up" style="--d:{s + .7:.2f}s">{fine}</div>
<div class="tm">Google Play and the Google Play logo are trademarks of Google LLC.</div>'''


def write(name, css, parts, st, total):
    bar = f'<div class="bar"><i style="animation-duration:{total}s"></i></div>'
    html = BASE_CSS + css + '</style></head><body>\n<div class="orb o1"></div><div class="orb o2"></div>\n'
    open(f'{name}.html', 'w').write(html + bar + "\n".join(parts) + "</body></html>")
    f = 'vo/shorts-v2-timeline.json'
    tl = json.load(open(f)) if os.path.exists(f) else {}
    tl[name] = {"vo_starts": [round(x + LEAD, 2) for x in st], "total": total}
    os.makedirs('vo', exist_ok=True)
    json.dump(tl, open(f, 'w'))
    print(name, total, "s", st)
