# Generates short-1..3.html (1080x1920) from data. python3 shorts.py
SHORTS = {
 "short-1-photo-to-pdf": dict(
   kicker="Android tip", hook="Turn a photo into a PDF.<br><em>No app needed.</em>",
   items=[("🖼️","Open the photo","In Google Photos or your Gallery app"),
          ("⋮","Find Print","In the ⋮ menu or under Share. No printer needed."),
          ("📄","Choose “Save as PDF”","Pick it from the printer list at the top"),
          ("⬇️","Tap the PDF button","Choose a folder. Done!")],
   tip="Many pages in one PDF? A scanner app does it faster.", shot="2_en-US_document_scanning",
   end="Full guide", url="scannera.in/blog"),
 "short-2-scanner-uploads": dict(
   kicker="Privacy check", hook="Is your scanner app<br><em>uploading your ID?</em>",
   items=[("🛡️","Read “Data safety”","On the app's Play Store page: does it collect or share files?"),
          ("✈️","Try airplane mode","Scan a page offline. If it fails, it likely uses a server."),
          ("📷","Check permissions","A scanner needs the camera. Not your contacts or location."),
          ("👤","Account required?","Forced sign-up can mean your files sync to a cloud.")],
   tip="Scannera works offline, with no account.", shot="8_en-US_privacy",
   end="Read the full check", url="scannera.in/blog"),
 "short-3-sharp-scan-tips": dict(
   kicker="5 quick tips", hook="Get a <em>sharp scan</em><br>with your phone",
   items=[("☀️","Use daylight","Skip the flash: it causes glare"),
          ("🟫","Dark surface","White paper on a dark table = clean edges"),
          ("📐","Hold it flat","Phone parallel to the page"),
          ("🧽","Wipe the lens","Pocket smudges blur everything"),
          ("txt:B&amp;W","Black &amp; white","Sharper text and smaller files")],
   tip="Scannera finds the edges and straightens it for you.", shot="3_en-US_auto_crop",
   end="Try it free", url="scannera.in"),
 "short-4-copy-text-from-photo": dict(
   kicker="Android tip", hook="Copy text from<br>any photo.<br><em>Even Hindi.</em>",
   items=[("🖼️","Open the photo","In Google Photos"),
          ("🔍","Tap Lens","Then choose Text"),
          ("👆","Select the words","Drag the handles over the lines you need"),
          ("📋","Tap Copy","Paste into WhatsApp, notes or email")],
   tip="Private document? Scannera reads text on your phone. Hindi too.", shot="4_en-US_ocr",
   end="Full guide", url="scannera.in/blog"),
 "short-5-sign-pdf-android": dict(
   kicker="Free · Android", hook="Sign a PDF<br>on your phone.<br><em>Free.</em>",
   items=[("📄","Open the PDF","In Adobe Acrobat Reader"),
          ("✍️","Tap “Fill &amp; Sign”","In the edit or tools menu"),
          ("👉","Draw your signature","With your finger, or use a photo of it"),
          ("💾","Place it and save","Fine for everyday forms. Some portals need a DSC.")],
   tip="Paper to sign? Scannera Pro scans and signs in one app.", shot="6_en-US_sign_annotate",
   end="Full guide", url="scannera.in/blog"),
 "short-6-scan-multiple-pages-pdf": dict(
   kicker="Android tip", hook="Many pages.<br><em>One PDF.</em>",
   items=[("📱","Open Google Drive","Start a new scan"),
          ("📸","Capture page 1","Hold the phone flat over the page"),
          ("➕","Tap + for the next page","Repeat for every page"),
          ("📄","Save as PDF","All pages go into one file")],
   tip="Long documents? Scannera's batch mode lets you reorder pages.", shot="2_en-US_document_scanning",
   end="Full guide", url="scannera.in/blog"),
 "short-7-camscanner-alternative": dict(
   kicker="4 free picks", hook="CamScanner alternatives<br><em>without ads</em>",
   items=[("📁","Files by Google","Free. Scans stay on your phone."),
          ("☁️","Google Drive","Free. Scans go to your Drive."),
          ("✨","Genius Scan","Free plan adds no watermark"),
          ("🔓","FairScan","Open source. No tracking, no ads.")],
   tip="Want OCR and folders too? Scannera: no ads, no account, works offline.", shot="5_en-US_document_management",
   end="Compare them all", url="scannera.in/blog"),
}
HEAD = open('short-head.html').read()
import json, os
DUR = json.load(open('vo/durations.json')) if os.path.exists('vo/durations.json') else {}
LEAD, TAIL = 0.5, 0.8
TL = {}
for name, d in SHORTS.items():
    n = len(d["items"]); base = [3.6] + [3.2 if n == 4 else 2.8] * n + [4.5, 3.5]
    narr = DUR.get(name, [0] * len(base))
    L = [max(b, LEAD + x + TAIL) for b, x in zip(base, narr)]
    st = [0.0]
    for x in L[:-1]: st.append(round(st[-1] + x, 2))
    total = round(st[-1] + L[-1], 2)
    TL[name] = {"vo_starts": [round(x + LEAD, 2) for x in st], "total": total}
    parts = [f'''<section class="scene first" style="--s:0s;--e:{st[1]-.2:.2f}s"><div class="wrap">
<div class="brandrow"><img src="../../docs/assets/icon.png" width="72" height="72" alt="">Scannera</div>
<div class="kicker">{d["kicker"]}</div><h1>{d["hook"]}</h1></div></section>''']
    for i, (ic, h, p) in enumerate(d["items"]):
        s, e = st[i+1], st[i+2] - .2
        parts.append(f'''<section class="scene" style="--s:{s:.2f}s;--e:{e:.2f}s"><div class="wrap">
<div class="num pop" style="--d:{s+.1:.2f}s">{i+1}<small>/{n}</small></div>
<div class="ic pop" style="--d:{s+.3:.2f}s;{"font-size:100px" if ic.startswith("txt:") else ""}">{ic.removeprefix("txt:")}</div>
<h2 class="fu" style="--d:{s+.5:.2f}s">{h}</h2><p class="fu" style="--d:{s+.9:.2f}s">{p}</p></div></section>''')
    s = st[-2]
    parts.append(f'''<section class="scene" style="--s:{s:.2f}s;--e:{st[-1]-.2:.2f}s">
<img class="shot" style="--d:{s:.2f}s" src="../../docs/assets/screenshots/{d["shot"]}.png" alt="">
<div class="tipbox shottip fu" style="--d:{s+.6:.2f}s">{d["tip"]}</div></section>''')
    s = st[-1]
    parts.append(f'''<section class="scene last" style="--s:{s:.2f}s"><div class="wrap">
<img class="bigicon pop" style="--d:{s+.2:.2f}s" src="../../docs/assets/icon.png" alt="">
<h1 class="fu" style="--d:{s+.6:.2f}s">Scannera</h1><p class="fu" style="--d:{s+.9:.2f}s">{d["end"]}</p>
<div class="urlpill pop" style="--d:{s+1.2:.2f}s">{d["url"]}</div></div></section>''')
    bar = f'<div class="bar"><i style="animation-duration:{total}s"></i></div>'
    open(f'{name}.html', 'w').write(HEAD + bar + "\n".join(parts) + "</body></html>")
    print(name, total)
os.makedirs('vo', exist_ok=True); json.dump(TL, open('vo/shorts-timeline.json', 'w'))
