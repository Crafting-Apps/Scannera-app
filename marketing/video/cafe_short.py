# "Still paying the cyber café to scan?" Short / Reel: python3 cafe_short.py
# Follows the "Don't buy a barcode scanner" pattern (a money-saving "don't" hook), the channel's #2 Short.
# No café price is stated (prices vary): the board says "₹ / page". Claims: Scannera crops the page,
# saves several pages as one PDF, and shares through the phone's share sheet (WhatsApp, email...).
# No "no watermark" claim: free exports carry a small watermark. Real screens are the cleaned copies in
# src/real (names, logos, QR codes and the real signature were blurred or replaced).
from shortkit import scene, end_card, timeline, write

NAME = "short-cyber-cafe"
ST, TOTAL = timeline(NAME, [2.8, 2.8, 3.4, 3.0, 3.4, 3.2, 3.0])

CSS = """
.meme{position:absolute;left:60px;right:120px;top:230px;text-align:center;font:800 70px/1.12 Inter;color:#fff;
 text-shadow:0 0 1px #000,4px 4px 0 #000,-4px 4px 0 #000,4px -4px 0 #000,-4px -4px 0 #000,0 6px 0 #000,0 -6px 0 #000,6px 0 0 #000,-6px 0 0 #000}
.meme em{font-style:normal;color:#FFD23F}
/* café counter */
.board{position:absolute;z-index:2;left:110px;top:520px;width:800px;border-radius:26px;background:#14321F;border:10px solid #6B4A2B;padding:34px 44px;box-shadow:0 30px 60px rgba(0,0,0,.5);font-family:Inter}
.board h3{margin:0 0 18px;text-align:center;font:900 54px Inter;letter-spacing:.08em;color:#FDE68A}
.board .r{display:flex;justify-content:space-between;font:800 50px/1.6 Inter;color:#F0FDF4;border-top:3px dashed rgba(240,253,244,.25)}
.board .r b{color:#FCA5A5}
.counter{position:absolute;left:60px;right:120px;top:1130px;height:60px;border-radius:14px;background:#8B5E34;box-shadow:0 20px 40px rgba(0,0,0,.5)}
.jar{position:absolute;left:560px;top:960px;width:230px;height:190px;border:8px solid rgba(220,235,255,.6);border-top:0;border-radius:0 0 50px 50px;background:rgba(200,220,255,.08);overflow:hidden}
.jar .pile{position:absolute;left:0;right:0;bottom:0;height:40%;background:repeating-radial-gradient(circle at 20px 20px,#F59E0B 0 16px,#B45309 17px 19px,transparent 20px 40px);background-size:44px 44px}
.coin{position:absolute;width:64px;height:64px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#FDE68A,#F59E0B 60%,#B45309);color:#7C2D12;font:900 36px/64px Inter;text-align:center;
 animation:drop .6s cubic-bezier(.5,0,1,1) var(--d) infinite}
@keyframes drop{from{transform:translateY(-130px) rotate(0);opacity:0}20%{opacity:1}85%{opacity:1}to{transform:translateY(70px) rotate(220deg);opacity:0}}
/* pain list */
.pains{position:absolute;left:0;right:0;top:520px;display:flex;flex-direction:column;align-items:center;gap:30px}
.pain{font:800 60px Inter;color:#fff;background:#3B1416;border:3px solid #7F1D1D;border-radius:999px;padding:22px 48px;white-space:nowrap;animation:pop .4s cubic-bezier(.34,1.56,.64,1) var(--d) both}
/* phone with real screens */
.sph{position:absolute;left:325px;top:540px;width:430px;height:840px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.sph .scr{position:absolute;inset:14px;border-radius:46px;overflow:hidden;background:#F1E9DE}
.sph .scr img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.tap{position:absolute;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;background:rgba(255,122,51,.55);border:5px solid #FF7A33;animation:tap .7s ease-out var(--d) 2 both}
@keyframes tap{from{transform:scale(.3);opacity:1}to{transform:scale(1.8);opacity:0}}
.ring{position:absolute;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;border:6px solid #FF7A33;box-shadow:0 0 24px rgba(255,122,51,.8);animation:pop .4s cubic-bezier(.34,1.56,.64,1) var(--d) both}
.ftag{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1420px;font:800 46px Inter;padding:20px 36px;border-radius:999px;background:var(--orange);color:#fff;white-space:nowrap}
/* share sheet (generic, no brand logos) */
.share{position:absolute;left:0;right:0;bottom:0;height:380px;background:#fff;border-radius:34px 34px 0 0;padding:30px 26px;font-family:Inter;color:#0A1022;
 animation:sheet .45s cubic-bezier(.2,.8,.2,1) var(--d) both;box-shadow:0 -10px 30px rgba(0,0,0,.25)}
@keyframes sheet{from{transform:translateY(100%)}to{transform:none}}
.share h5{margin:0 0 6px;font:800 30px Inter}.share .f{font:600 20px Inter;color:#6B7184;margin-bottom:26px}
.apps{display:flex;justify-content:space-between}
.app{width:86px;text-align:center;font:700 19px Inter;color:#30364A}
.app i{display:grid;place-items:center;width:78px;height:78px;margin:0 auto 10px;border-radius:50%;font-style:normal;font-size:38px}
.app.hit i{box-shadow:0 0 0 6px #FF7A33,0 0 24px rgba(255,122,51,.7)}
.sent{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:250px;font:800 30px Inter;color:#15803D;background:#DCFCE7;border-radius:999px;padding:12px 24px}
/* savings */
.zero{position:absolute;left:0;right:0;top:500px;text-align:center;font:900 300px/1 Inter;color:#22C55E;text-shadow:0 0 80px rgba(34,197,94,.45)}
.queue{position:absolute;left:0;right:0;top:1230px;text-align:center;font-size:120px;letter-spacing:-10px}
.qlab{position:absolute;left:0;right:0;top:1380px;text-align:center;font:800 40px Inter;color:#FCA5A5}
.chips{position:absolute;left:0;right:0;top:880px;display:flex;flex-direction:column;align-items:center;gap:24px}
.chip{font:800 52px Inter;padding:22px 44px;border-radius:999px;background:#10301E;color:#6EE7A0;white-space:nowrap}
"""

COINS = "".join(f'<div class="coin" style="left:{x}px;top:960px;--d:{d:.2f}s">₹</div>' for x, d in ((600, 0.0), (690, .25), (645, .5)))
BOARD = '''<div class="board"><h3>CYBER CAFÉ</h3><div class="r"><span>Scan</span><b>₹ / page</b></div>
<div class="r"><span>Print</span><b>₹ / page</b></div><div class="r"><span>Email it</span><b>₹ extra</b></div></div>'''

parts = []
# 0 hook at frame 0
parts.append(scene(ST, 0, f'''<div class="meme">Still paying the <em>cyber café</em> to scan? 🧾</div>
{BOARD}<div class="counter"></div><div class="jar"><div class="pile"></div></div>{COINS}
<div class="queue">🧍🧍‍♀️🧍‍♂️🧍🧍‍♀️</div><div class="qlab">⏳ the queue…</div>''', "first"))
# 1 the pain, every time
s = ST[1]
pains = ["🚶 Walk there", "⏳ Wait in line", "💸 Pay per page", "🔁 Every. Single. Form."]
parts.append(scene(ST, 1, f'''<div class="meme">Every time 😮‍💨</div>
<div class="pains">{"".join(f'<div class="pain" style="--d:{s + .1 + j * .55:.2f}s">{p}</div>' for j, p in enumerate(pains))}</div>'''))
# 2 real crop screen, tap Apply crop
s = ST[2]
parts.append(scene(ST, 2, f'''<div class="meme">Do it on your <em>phone</em> 📱</div>
<div class="sph swing" style="--d:{s + .05:.2f}s"><div class="scr"><img src="src/real/crop.png"></div>
<div class="tap" style="left:215px;top:782px;--d:{s + 1.9:.2f}s"></div></div>
<div class="ftag up" style="--d:{s + 1.2:.2f}s">✂️ Auto-cropped</div>'''))
# 3 real pages screen, tap Save
s = ST[3]
parts.append(scene(ST, 3, f'''<div class="meme">All pages, <em>one PDF</em></div>
<div class="sph"><div class="scr"><img src="src/real/pages.png"></div><div class="tap" style="left:314px;top:782px;--d:{s + 1.2:.2f}s"></div></div>
<div class="ftag pop" style="--d:{s + .6:.2f}s">📄 Pages → 1 PDF</div>'''))
# 4 share: ring the share icon, generic share sheet, WhatsApp
s = ST[4]
apps = [("💬", "WhatsApp", "#DCFCE7", True), ("✉️", "Email", "#FEE2E2", False), ("📁", "Drive", "#DBEAFE", False), ("📲", "Nearby", "#EDE9FE", False)]
sheet = "".join(f'<div class="app{" hit" if h else ""}"><i style="background:{c}">{e}</i>{n}</div>' for e, n, c, h in apps)
parts.append(scene(ST, 4, f'''<div class="meme">Send it <em>anywhere</em> 🚀</div>
<div class="sph"><div class="scr"><img src="src/real/ocr-copy.png"></div>
<div class="ring" style="left:342px;top:41px;--d:{s + .3:.2f}s"></div>
<div class="share" style="--d:{s + .9:.2f}s"><h5>Share PDF</h5><div class="f">Scan 11.pdf</div><div class="apps">{sheet}</div>
<div class="sent pop" style="--d:{s + 2.1:.2f}s">✓ Sent</div></div></div>'''))
# 5 savings
s = ST[5]
parts.append(scene(ST, 5, f'''<div class="meme">Cyber café bill:</div>
<div class="zero pop" style="--d:{s + .1:.2f}s">₹0</div>
<div class="chips">{"".join(f'<div class="chip up" style="--d:{s + .7 + j * .3:.2f}s">{c}</div>' for j, c in enumerate(["🙅 No queue", "🚶 No walking", "📱 Just your phone"]))}</div>'''))
# 6 end
parts.append(scene(ST, 6, end_card(ST[6], "Free to use · Pro is a one-time purchase"), "last"))

write(NAME, CSS, parts, ST, TOTAL)
