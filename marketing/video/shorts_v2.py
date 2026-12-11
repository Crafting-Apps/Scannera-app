# Shorts, format v2: python3 shorts_v2.py
# Lessons from the first Shorts' analytics (96% swiped away, big drop at 0:04):
#  - frame 0 must already show the hook: no fade-in, no logo intro
#  - open on the problem, as a picture (before / after), with big text
#  - about 2 s per step, hard cuts, whole Short under 20 s; brand only at the end
#  - the last scene leads back into the first, so the Short loops
#  - keep text inside y 200..1450 and x < 960: the Shorts UI covers the bottom and right edge
import json, os

SHORTS = {
 "short-3-sharp-scan-tips-v2": dict(
   hook='<em>Blurry</em> scans? 😩', hook_sub="5 quick fixes",
   items=[("☀️", "Daylight", "No flash: it causes glare"),
          ("🟫", "Dark surface", "Clean edges on white paper"),
          ("📐", "Hold it flat", "Phone parallel to the page"),
          ("🧽", "Wipe the lens", "Smudges blur everything"),
          ("txt:B&amp;W", "Black &amp; white", "Sharper text, smaller file")],
   shot="3_en-US_auto_crop", tip="Scannera straightens it for you ✨",
   end="Sharp. Every time.", pill="Scannera · Free on Google Play"),
}

DUR = json.load(open('vo/durations.json')) if os.path.exists('vo/durations.json') else {}
LEAD, TAIL = 0.15, 0.45
PAGE = "src/scan-page.png"

CSS = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;700;800&family=Playfair+Display:wght@800&display=block" rel="stylesheet">
<link rel="stylesheet" href="common.css"><style>
:root{--w:1080px;--h:1920px}
body{background:radial-gradient(900px 900px at 80% 10%,#1B2550,transparent 60%),var(--navy)}
/* hard cuts: a scene is fully on from --s to --e; the first scene is on at frame 0 */
.scene{position:absolute;inset:0;opacity:0;animation:on 1ms linear var(--s) forwards,off 1ms linear var(--e) forwards}
.scene.first{opacity:1;animation:off 1ms linear var(--e) forwards}
.scene.last{animation:on 1ms linear var(--s) forwards}
@keyframes on{to{opacity:1}}@keyframes off{to{opacity:0}}
.pop{animation:pop .35s cubic-bezier(.34,1.56,.64,1) var(--d,0s) both}
@keyframes pop{from{transform:scale(.8)}to{transform:scale(1)}}
h1{position:absolute;left:40px;right:40px;top:250px;text-align:center;white-space:nowrap;font:800 122px/1.02 "Playfair Display"}
h1 em,h2 em{font-style:normal;color:var(--orange2)}
.pages{position:absolute;left:60px;right:120px;top:540px;display:flex;justify-content:space-between}
.pg{width:400px;display:flex;flex-direction:column;align-items:center;gap:64px}
.paper{width:400px;height:563px;background:url(%PAGE%) center/cover;border-radius:10px;position:relative;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.bad .paper{filter:blur(3.2px) sepia(.45) brightness(.82) contrast(.75);transform:perspective(900px) rotateX(16deg) rotate(-8deg);animation:shake 1.6s ease-in-out infinite}
.bad .paper::after{content:"";position:absolute;inset:0;border-radius:10px;background:radial-gradient(circle at 62% 34%,rgba(255,255,255,.95),rgba(255,255,255,.55) 16%,transparent 38%),linear-gradient(135deg,transparent 55%,rgba(20,12,4,.55))}
@keyframes shake{0%,100%{translate:0 0}25%{translate:6px -4px}50%{translate:-5px 3px}75%{translate:3px 5px}}
.label{font:800 54px Inter;padding:18px 40px;border-radius:999px}
.bad .label{background:#3A1414;color:#FF8A8A}.good .label{background:#10301E;color:#6EE7A0}
.hooksub{position:absolute;left:60px;right:120px;top:1330px;text-align:center;font:700 58px Inter;color:#D8D3CA}
.num{position:absolute;left:0;right:0;top:300px;text-align:center;font:800 84px Inter;color:var(--orange2)}.num small{font-size:48px;color:var(--muted)}
.ic{position:absolute;left:50%;top:470px;margin-left:-210px;width:420px;height:420px;border-radius:50%;background:rgba(250,246,239,.08);border:5px solid rgba(232,80,15,.7);display:grid;place-items:center;font-size:220px;font-weight:800;color:var(--cream)}
h2{position:absolute;left:60px;right:60px;top:980px;text-align:center;font:800 132px/1.05 "Playfair Display"}
.tipsub{position:absolute;left:60px;right:60px;top:1150px;text-align:center;font:700 58px/1.3 Inter;color:#D8D3CA}
.shot{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:kb 4s ease-out var(--s) both}
@keyframes kb{from{transform:scale(1.1)}to{transform:scale(1)}}
.tipbox{position:absolute;left:60px;right:120px;top:1180px;text-align:center;font:800 70px/1.2 "Playfair Display";background:var(--orange);color:#fff;padding:56px 50px;border-radius:44px;box-shadow:0 30px 80px rgba(232,80,15,.35)}
.endpaper{position:absolute;left:50%;top:330px;margin-left:-240px;width:480px;height:676px}
.check{position:absolute;right:-40px;top:-40px;width:150px;height:150px;border-radius:50%;background:#22C55E;display:grid;place-items:center;font:800 90px Inter;color:#fff;box-shadow:0 20px 40px rgba(0,0,0,.4)}
.endh{position:absolute;left:60px;right:60px;top:1080px;text-align:center;font:800 112px/1.05 "Playfair Display"}
.pill{position:absolute;left:50%;top:1260px;transform:translateX(-50%);white-space:nowrap;font:800 44px Inter;padding:26px 46px;border-radius:999px;background:var(--cream);color:var(--navy);display:flex;align-items:center;gap:22px}
.pill img{width:64px;height:64px;border-radius:16px}
.bar{position:absolute;left:60px;right:60px;top:120px;height:12px;border-radius:6px;background:rgba(250,246,239,.15);overflow:hidden;z-index:5}
.bar i{display:block;height:100%;background:var(--orange);transform-origin:left;animation:barg linear both}
@keyframes barg{from{transform:scaleX(0)}to{transform:scaleX(1)}}
</style></head><body>
""".replace("%PAGE%", PAGE)

TL = json.load(open('vo/shorts-v2-timeline.json')) if os.path.exists('vo/shorts-v2-timeline.json') else {}
for name, d in SHORTS.items():
    n = len(d["items"])
    base = [2.4] + [2.0] * n + [3.0, 2.2]
    narr = DUR.get(name, [0] * len(base))
    L = [round(max(b, LEAD + x + TAIL), 2) for b, x in zip(base, narr)]
    st = [0.0]
    for x in L[:-1]: st.append(round(st[-1] + x, 2))
    total = round(st[-1] + L[-1], 2)
    TL[name] = {"vo_starts": [round(x + LEAD, 2) for x in st], "total": total}
    e = lambda i: st[i + 1]
    parts = [f'''<section class="scene first" style="--e:{e(0)}s">
<h1>{d["hook"]}</h1>
<div class="pages"><div class="pg bad"><div class="paper"></div><div class="label">✗ Before</div></div>
<div class="pg good"><div class="paper"></div><div class="label">✓ After</div></div></div>
<div class="hooksub">{d["hook_sub"]} 👇</div></section>''']
    for i, (ic, h, p) in enumerate(d["items"]):
        s = st[i + 1]
        txt = ic.startswith("txt:")
        parts.append(f'''<section class="scene" style="--s:{s}s;--e:{e(i + 1)}s">
<div class="num">{i + 1}<small>/{n}</small></div>
<div class="ic pop" style="--d:{s}s;{"font-size:130px" if txt else ""}">{ic.removeprefix("txt:")}</div>
<h2>{h}</h2><div class="tipsub">{p}</div></section>''')
    s = st[-2]
    parts.append(f'''<section class="scene" style="--s:{s}s;--e:{st[-1]}s">
<img class="shot" style="--s:{s}s" src="../../docs/assets/screenshots/{d["shot"]}.png" alt="">
<div class="tipbox pop" style="--d:{s}s">{d["tip"]}</div></section>''')
    s = st[-1]
    parts.append(f'''<section class="scene last" style="--s:{s}s">
<div class="endpaper pop" style="--d:{s}s"><div class="paper" style="width:100%;height:100%"></div><div class="check">✓</div></div>
<div class="endh">{d["end"]}</div>
<div class="pill"><img src="../../docs/assets/icon.png" alt="">{d["pill"]}</div></section>''')
    bar = f'<div class="bar"><i style="animation-duration:{total}s"></i></div>'
    open(f'{name}.html', 'w').write(CSS + bar + "\n".join(parts) + "</body></html>")
    print(name, total, "s")
os.makedirs('vo', exist_ok=True)
json.dump(TL, open('vo/shorts-v2-timeline.json', 'w'))
