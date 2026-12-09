# Generates short-1..3.html (1080x1920) from data. python3 shorts.py
SHORTS = {
 "short-1-photo-to-pdf": dict(
   kicker="Android tip", hook="Turn a photo into a PDF.<br><em>No app needed.</em>",
   items=[("🖼️","Open the photo","In Google Photos or your Gallery app"),
          ("⋮","Find Print","In the ⋮ menu or under Share. No printer needed."),
          ("📄","Choose “Save as PDF”","Pick it from the printer list at the top"),
          ("⬇️","Tap the PDF button","Choose a folder. Done!")],
   tip="Many pages in one PDF? A scanner app does it faster.",
   end="Full guide", url="scannera.in/blog"),
 "short-2-scanner-uploads": dict(
   kicker="Privacy check", hook="Is your scanner app<br><em>uploading your ID?</em>",
   items=[("🛡️","Read “Data safety”","On the app's Play Store page: does it collect or share files?"),
          ("✈️","Try airplane mode","Scan a page offline. If it fails, it likely uses a server."),
          ("📷","Check permissions","A scanner needs the camera. Not your contacts or location."),
          ("👤","Account required?","Forced sign-up can mean your files sync to a cloud.")],
   tip="Scannera works offline, with no account.",
   end="Read the full check", url="scannera.in/blog"),
 "short-3-sharp-scan-tips": dict(
   kicker="5 quick tips", hook="Get a <em>sharp scan</em><br>with your phone",
   items=[("☀️","Use daylight","Skip the flash: it causes glare"),
          ("🟫","Dark surface","White paper on a dark table = clean edges"),
          ("📐","Hold it flat","Phone parallel to the page"),
          ("🧽","Wipe the lens","Pocket smudges blur everything"),
          ("txt:B&amp;W","Black &amp; white","Sharper text and smaller files")],
   tip="Scannera finds the edges and straightens it for you.",
   end="Try it free", url="scannera.in"),
}
HEAD = open('short-head.html').read()
for name, d in SHORTS.items():
    t = 0.0; parts = []
    parts.append(f'''<section class="scene" style="--s:0s;--e:{3.4}s"><div class="wrap">
<div class="brandrow fade" style="--d:.1s"><img src="../../docs/assets/icon.png" width="72" height="72" alt="">Scannera</div>
<div class="kicker fu" style="--d:.3s">{d["kicker"]}</div><h1 class="fu" style="--d:.5s">{d["hook"]}</h1></div></section>''')
    t = 3.6; n = len(d["items"]); step = 3.2 if n == 4 else 2.8
    for i, (ic, h, p) in enumerate(d["items"]):
        s, e = t, t + step - .2
        parts.append(f'''<section class="scene" style="--s:{s-.2:.1f}s;--e:{e:.1f}s"><div class="wrap">
<div class="num pop" style="--d:{s:.1f}s">{i+1}<small>/{n}</small></div>
<div class="ic pop" style="--d:{s+.2:.1f}s;{"font-size:100px" if ic.startswith("txt:") else ""}">{ic.removeprefix("txt:")}</div>
<h2 class="fu" style="--d:{s+.4:.1f}s">{h}</h2><p class="fu" style="--d:{s+.7:.1f}s">{p}</p></div></section>''')
        t += step
    s = t
    parts.append(f'''<section class="scene" style="--s:{s-.2:.1f}s;--e:{s+3:.1f}s"><div class="wrap">
<div class="tipbox pop" style="--d:{s:.1f}s">{d["tip"]}</div></div></section>''')
    s += 3.2
    parts.append(f'''<section class="scene last" style="--s:{s-.2:.1f}s"><div class="wrap">
<img class="bigicon pop" style="--d:{s:.1f}s" src="../../docs/assets/icon.png" alt="">
<h1 class="fu" style="--d:{s+.4:.1f}s">Scannera</h1><p class="fu" style="--d:{s+.7:.1f}s">{d["end"]}</p>
<div class="urlpill pop" style="--d:{s+1:.1f}s">{d["url"]}</div></div></section>''')
    total = s + 3.5
    bar = f'<div class="bar"><i style="animation-duration:{total}s"></i></div>'
    open(f'{name}.html', 'w').write(HEAD + bar + "\n".join(parts) + "</body></html>")
    print(name, round(total, 1))
