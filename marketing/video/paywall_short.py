# "Other scanner apps: pay, pay, pay again" Short / Reel: python3 paywall_short.py
# Built from a look at competitor ads (iScanner, ScannerKit, PDF Reader on the Meta Ad Library; the
# Adobe Scan and Genius Scan sites): they run almost all video, open on a pain point or a utility line,
# and end on "Download free" / "Start free trial" / "Subscribe". None of them states a price or offline
# use. This one opens on the meme everyone knows (a paywall before the first scan), then answers it
# with Scannera's real screens and the one-time Pro purchase. The paywall is a generic, unbranded mock:
# it names no app. Claims: scanning is free, no account, works offline, QR reading, history, Pro is
# a one-time purchase. Real screens (crop, pages, OCR copy, signing, App Lock) come from the developer's
# phone; names, logos, QR codes and the real signature were blurred or replaced before use.
from shortkit import scene, end_card, timeline, write

NAME = "short-paywall-pov"
ST, TOTAL = timeline(NAME, [3.0, 2.4, 1.4, 4.4, 4.4, 3.4, 3.0])

CSS = """
/* meme captions, UGC style */
.meme{position:absolute;left:60px;right:120px;top:230px;text-align:center;font:800 70px/1.12 Inter;color:#fff;
 text-shadow:0 0 1px #000,4px 4px 0 #000,-4px 4px 0 #000,4px -4px 0 #000,-4px -4px 0 #000,0 6px 0 #000,0 -6px 0 #000,6px 0 0 #000,-6px 0 0 #000}
.meme em{font-style:normal;color:#FFD23F}
.pph{position:absolute;left:325px;top:560px;width:430px;height:840px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.scr{position:absolute;inset:14px;border-radius:46px;overflow:hidden;background:linear-gradient(#E9EEF5,#CBD3E0)}
/* generic paywall */
.pw{position:absolute;inset:0;background:linear-gradient(160deg,#5B21B6,#1E1B4B);color:#fff;text-align:center;padding:70px 34px 0;font-family:Inter}
.pw .crown{font-size:96px}
.pw h3{margin:10px 0 0;font:800 50px/1.1 Inter}
.pw p{font:600 26px/1.4 Inter;color:#C7C2F0;margin:18px 0 0}
.pw ul{list-style:none;padding:0;margin:28px 0 0;text-align:left;font:700 28px/1.9 Inter}
.pw .cta{position:absolute;left:34px;right:34px;bottom:120px;padding:26px 0;border-radius:999px;background:#FACC15;color:#1E1B4B;font:800 34px Inter;animation:throb .5s ease-in-out infinite alternate}
@keyframes throb{to{transform:scale(1.05)}}
.pw .tiny{position:absolute;left:34px;right:34px;bottom:70px;font:600 17px Inter;color:#8C86C9}
.pw .x{position:absolute;right:26px;top:22px;font:600 26px Inter;color:rgba(255,255,255,.18)}
.pw2{animation:pwin .35s cubic-bezier(.3,1.5,.6,1) var(--d) both;background:linear-gradient(160deg,#BE123C,#4C0519)}
@keyframes pwin{from{transform:scale(.3);opacity:0}to{transform:none;opacity:1}}
.off{display:inline-block;margin-top:24px;font:900 120px/1 Inter;color:#FDE047;transform:rotate(-6deg)}
.finger{position:absolute;font-size:110px;animation:poke .6s ease-in-out var(--d) both;z-index:5}
@keyframes poke{from{transform:translate(80px,200px)}60%{transform:translate(0,0)}80%{transform:translate(0,0) scale(.85)}to{transform:none}}
.miss{position:absolute;right:20px;top:20px;width:70px;height:70px;border-radius:50%;border:5px solid #FF5A4E;animation:missr .4s ease-out var(--d) both}
@keyframes missr{from{transform:scale(.2);opacity:1}to{transform:scale(1.6);opacity:0}}
/* hook: payment asks piling up */
.note{position:absolute;left:110px;width:800px;display:flex;align-items:center;gap:26px;background:#FBF8F2;border-radius:34px;padding:26px 32px;
 box-shadow:0 24px 50px rgba(0,0,0,.5);transform:rotate(var(--r));font-family:Inter;color:#0A1022}
.note b{font-size:64px;width:96px;height:96px;border-radius:24px;background:#FDE2E1;display:grid;place-items:center;flex:none}
.note h5{margin:0;font:800 40px Inter}.note p{margin:4px 0 0;font:600 30px Inter;color:#B91C1C}
.slamn{animation:slamn .32s cubic-bezier(.3,1.6,.6,1) var(--d) both}
@keyframes slamn{from{opacity:0;transform:translateY(-140px) scale(1.3) rotate(var(--r))}to{opacity:1;transform:rotate(var(--r))}}
.stampg{position:absolute;left:520px;top:1190px;font:900 64px Inter;color:#16A34A;border:9px solid #16A34A;border-radius:20px;padding:6px 26px;background:rgba(240,253,244,.92);
 transform:rotate(-10deg);animation:slamg .35s cubic-bezier(.3,1.6,.6,1) var(--d) both;white-space:nowrap}
@keyframes slamg{from{opacity:0;transform:scale(2.2) rotate(-10deg)}to{opacity:1;transform:rotate(-10deg)}}
/* uninstall */
.toss{animation:toss .7s cubic-bezier(.6,0,.4,1) var(--d) both}
@keyframes toss{to{transform:translate(-120px,1400px) rotate(-38deg)}}
.bin{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1200px;font-size:200px;animation:pop .4s cubic-bezier(.34,1.56,.64,1) var(--d) both}
/* scannera */
.sph{position:absolute;left:325px;top:560px;width:430px;height:840px;background:#0A1022;border-radius:60px;padding:14px;box-shadow:0 50px 90px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.1);overflow:hidden}
.sph .scr{background:#F1E9DE}
.sph .doc{position:absolute;left:40px;top:120px;width:322px;height:452px;border-radius:6px;box-shadow:0 18px 36px rgba(0,0,0,.35);animation:clean .55s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes clean{from{transform:rotate(-12deg) skewX(7deg) scale(.84);filter:brightness(.6) sepia(.6) contrast(.75)}to{transform:none;filter:none}}
.sph .cn{position:absolute;left:26px;top:106px;width:350px;height:480px;animation:lock .4s ease-out var(--d) both}
.sph .cn i{position:absolute;width:56px;height:56px;border:8px solid #22C55E}
.sph .cn i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0;border-radius:14px 0 0 0}.sph .cn i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0;border-radius:0 14px 0 0}
.sph .cn i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0;border-radius:0 0 0 14px}.sph .cn i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0;border-radius:0 0 14px 0}
@keyframes lock{from{opacity:0;transform:scale(1.2)}to{opacity:1;transform:none}}
.sph .ok{position:absolute;left:0;right:0;margin:0 auto;width:max-content;bottom:90px;font:800 30px Inter;padding:16px 28px;border-radius:999px;background:#10301E;color:#6EE7A0}
.ssw{position:absolute;inset:14px;border-radius:46px;overflow:hidden;opacity:0;animation:on 1ms linear var(--d) forwards}
.ssw img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.ssw img.fit{object-fit:contain;background:#F1E9DE}
.ftag{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:1440px;font:800 46px Inter;padding:20px 36px;border-radius:999px;background:var(--orange);color:#fff;opacity:0;animation:on 1ms linear var(--d) forwards,off 1ms linear var(--o) forwards}
/* receipts */
.rc{position:absolute;top:560px;width:430px;background:#FBF8F2;color:#0A1022;border-radius:10px 10px 0 0;padding:40px 30px 60px;font:700 36px/1.6 Inter;box-shadow:0 30px 60px rgba(0,0,0,.45);
 -webkit-mask:linear-gradient(#000 0 0) top/100% calc(100% - 22px) no-repeat,radial-gradient(circle 14px at 50% 100%,transparent 13px,#000 14px) bottom/34px 22px repeat-x}
.rc h4{margin:0 0 18px;font:800 36px Inter;letter-spacing:.06em;text-align:center;border-bottom:3px dashed #C9C1B4;padding-bottom:16px}
.rc .r{display:flex;justify-content:space-between;gap:10px;white-space:nowrap}
.rc .tot{margin-top:20px;border-top:3px dashed #C9C1B4;padding-top:18px;font:900 42px Inter}
.rc.a{left:55px;transform:rotate(-4deg)}.rc.b{left:525px;top:640px;transform:rotate(3deg)}
.rc .bad{color:#DC2626}.rc .good{color:#15803D}
.prt{animation:print .6s cubic-bezier(.2,.8,.2,1) var(--d) both}
@keyframes print{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 -10% 0)}}
"""

parts = []
# 0 hook at frame 0: the paywall before the first scan
s = ST[0]
PW = '''<div class="pw"><div class="x">✕</div><div class="crown">👑</div><h3>Unlock<br>PREMIUM</h3><p>to save your scan</p>
<ul><li>✓ Unlimited scans</li><li>✓ Export PDF</li><li>✓ Remove ads</li></ul><div class="cta">Start free trial</div><div class="tiny">then billed weekly · cancel anytime*</div></div>'''
asks = [("💳", "Subscription renewed", "You were charged again", -5, 0), ("⏰", "Free trial ends today", "Pay now to keep your scans", 4, 0),
        ("👑", "Upgrade to Premium", "Required to export PDF", -3, 0), ("🔁", "Weekly plan renewed", "Charged again this week", 5, .7), ("⚠️", "Payment due", "Update your card to continue", -4, 1.3)]
notes = "".join(f'<div class="note{" slamn" if d else ""}" style="top:{520 + j * 170}px;--r:{r}deg;--d:{s + d:.2f}s"><b>{e}</b><div><h5>{t}</h5><p>{m}</p></div></div>' for j, (e, t, m, r, d) in enumerate(asks))
parts.append(scene(ST, 0, f'''<div class="meme">Other scanner apps:<br><em>pay, pay, pay again</em> 😩</div>
<div class="pph" style="opacity:.55"><div class="scr">{PW}</div></div>{notes}''', "first"))
# 1 try to close it: miss, a second paywall pops
s = ST[1]
parts.append(scene(ST, 1, f'''<div class="meme">Just to save <em>ONE</em> page 🙄</div>
<div class="pph"><div class="scr">{PW}<div class="miss" style="--d:{s + .6:.2f}s"></div>
<div class="pw pw2" style="--d:{s + .9:.2f}s"><div class="crown">🥺</div><h3>Wait!<br>Don&rsquo;t go</h3><div class="off">70% OFF</div><p>this offer ends in 00:59</p><div class="cta">Claim my deal</div><div class="tiny">billed weekly after trial*</div></div></div></div>
<div class="finger" style="left:640px;top:520px;--d:{s + .05:.2f}s">👆</div>'''))
# 2 uninstall
s = ST[2]
parts.append(scene(ST, 2, f'''<div class="meme">Me:</div>
<div class="pph toss" style="--d:{s + .2:.2f}s"><div class="scr"><div class="pw pw2" style="animation:none"><div class="crown">🥺</div><h3>Wait!<br>Don&rsquo;t go</h3><div class="off">70% OFF</div></div></div></div>
<div class="bin" style="--d:{s + .5:.2f}s">🗑️</div>'''))
# 3 Scannera: the real flow, crop -> pages
s = ST[3]
parts.append(scene(ST, 3, f'''<div class="meme">But then I found <em>Scannera</em> 👀</div>
<div class="sph swing" style="--d:{s + .05:.2f}s"><div class="scr"></div>
<div class="ssw" style="--d:{s:.2f}s"><img src="src/real/crop.png"></div><div class="ssw" style="--d:{s + 2.3:.2f}s"><img src="src/real/pages.png"></div></div>
<div class="ftag" style="background:#10301E;color:#6EE7A0;--d:{s + 2.5:.2f}s;--o:{ST[4]:.2f}s">✓ Scanned. No sign-up.</div>'''))
# 4 quick montage of real screens
s = ST[4]
shots = [("src/real/ocr-copy.png", "📋 Copies text"), ("src/real/sign.png", "✍️ Signs PDFs (Pro)"), ("src/real/qr-scan-result.png", "🔳 Reads QR codes"), ("src/real/app-lock.png", "🔒 App Lock")]
step = round((ST[5] - s) / len(shots), 2)
mont = "".join(f'<div class="ssw" style="--d:{s + j * step:.2f}s"><img{' class="fit"' if 'sign' in p else ''} src="{p}"></div>' for j, (p, _) in enumerate(shots))
tags = "".join(f'<div class="ftag" style="--d:{s + j * step:.2f}s;--o:{(s + (j + 1) * step) if j < len(shots) - 1 else ST[5]:.2f}s">{t}</div>' for j, (_, t) in enumerate(shots))
parts.append(scene(ST, 4, f'''<div class="meme">And it does <em>way</em> more</div>
<div class="sph"><div class="scr"></div>{mont}</div>{tags}'''))
# 5 receipts
s = ST[5]
parts.append(scene(ST, 5, f'''<div class="meme">And Pro? <em>Pay ONE time</em> 🧾</div>
<div class="rc a prt" style="--d:{s + .2:.2f}s"><h4>MANY SCANNER APPS</h4><div class="r"><span>Free trial</span><span>3 days</span></div>
<div class="r"><span>Then</span><span class="bad">weekly</span></div><div class="r"><span>Year 2</span><span class="bad">paying</span></div><div class="tot bad">♾️ forever</div></div>
<div class="rc b prt" style="--d:{s + .9:.2f}s"><h4>SCANNERA</h4><div class="r"><span>Scanning</span><span class="good">free</span></div>
<div class="r"><span>Account</span><span class="good">none</span></div><div class="r"><span>Internet</span><span class="good">not needed</span></div><div class="r"><span>Pro</span><span class="good">pay once</span></div><div class="tot good">✓ yours to keep</div></div>
<div class="stampg" style="--d:{s + 1.7:.2f}s">ONE-TIME ✓</div>'''))
# 6 end
parts.append(scene(ST, 6, end_card(ST[6], "Free to use · Pro is a one-time purchase"), "last"))

write(NAME, CSS, parts, ST, TOTAL)
