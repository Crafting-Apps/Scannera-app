# Build reel.html from narration timings. python3 reel.py
import json, re
N = json.load(open('narration.json'))['reel']; D = json.load(open('vo/durations.json'))['reel']
GAP = [0.35, 0.3, 0.3, 0.35, 0.12, 0.12, 0.12, 0.12, 0.3, 0.3, 0.0]
vo = []; t = 0.2
for i, d in enumerate(D): vo.append(round(t, 2)); t += d + GAP[i]
TOTAL = round(vo[-1] + D[-1] + 1.8, 2)
sc = [max(0, v - .15) for v in vo]; sc[0] = 0
se = [sc[i+1] for i in range(len(sc) - 1)] + [None]
A = '../../docs/assets/'

def scene(i, body, cls=''):
    e = f';--e:{se[i]:.2f}s' if se[i] is not None else ''
    return f'<section class="rs {cls} {"last" if se[i] is None else ""}" style="--s:{sc[i]:.2f}s{e}">{body}</section>\n'
def d(i, x): return f'--d:{sc[i] + x:.2f}s'

S = []
# 0 hook
S.append(scene(0, f'''<div class="flash" style="{d(0,0)}"></div>
<div class="stop pop" style="{d(0,.05)}">STOP <span>✋</span></div>
<div class="headline fu" style="{d(0,1.4)};top:560px">Does your scanner app<br><em>pass this test?</em></div>
<div class="idcard wob fu" style="{d(0,.6)};top:830px"><div class="idh">IDENTITY CARD</div><div class="av"></div><i></i><i style="width:55%"></i><i style="width:70%"></i><b class="num">XXXX XXXX 1234</b></div>
<div class="pill pop" style="{d(0,2.4)};top:1040px;left:640px">⏱️ 5-second test</div>''', 'navy'))
# 1 test
S.append(scene(1, f'''<div class="step fu" style="{d(1,0)}">STEP 1</div>
<div class="tile" style="{d(1,.35)}"><span>✈️</span><small>Airplane mode</small></div>
<div class="step fu" style="{d(1,1.1)};top:780px">STEP 2</div>
<div class="phoneo fu" style="{d(1,1.2)}"><div class="page"><i></i><i style="width:70%"></i><i></i><i style="width:50%"></i></div><div class="brk" style="{d(1,1.5)}"></div><div class="scanl"></div></div>''', 'navy'))
# 2 fail
S.append(scene(2, f'''<div class="phoneo red fu" style="{d(2,0)};top:300px"><div class="err"><b>⚠️</b>No connection<br><small>Couldn't process your scan. Try again later.</small></div></div>
<div class="bigx pop" style="{d(2,.7)}">✕</div>
<svg class="cloud2 fade" style="{d(2,2.4)}" viewBox="0 0 420 260"><path d="M110 230h220a80 80 0 0 0 6-160 110 110 0 0 0-210-10A90 90 0 0 0 110 230z" fill="#2A1620" stroke="#E5484D" stroke-width="6"/><text x="210" y="175" font-size="90" text-anchor="middle" fill="#E5484D" font-family="Inter" font-weight="900">?</text></svg>
<div class="idmini fly" style="{d(2,2.8)}"><div class="idh">ID</div><i></i><i style="width:60%"></i></div>''', 'redbg'))
# 3 reveal
S.append(scene(3, f'''<div class="burst" style="{d(3,0)}"></div>
<div class="brand2 pop" style="{d(3,0)}"><img src="{A}icon.png" alt="">Scannera</div>
<div class="phone rv fu" style="{d(3,.15)}"><img src="{A}ui/scan.png" alt=""></div>
<div class="pill pop" style="{d(3,.6)};top:420px;left:90px">✈️ Airplane mode ON</div>
<div class="pill ok pop" style="{d(3,1.1)};top:1010px;left:520px">✓ Saved on your phone</div>''', 'navy'))
# 4-8 montage, real Play Store screens
for i, shot in zip(range(4, 9), ['1_en-US_hero', '3_en-US_auto_crop', '2_en-US_document_scanning', '4_en-US_ocr', '6_en-US_sign_annotate']):
    S.append(scene(i, f'<img class="full punch" style="{d(i,0)}" src="{A}screenshots/{shot}.png" alt=""><div class="cnt pop" style="{d(i,.05)}">{i-3}/5</div>', 'cut'))
# 9 offer
S.append(scene(9, f'''<div class="sub fu" style="{d(9,0)}"><span class="strike" style="{d(9,1.8)}"></span>Monthly subscription</div>
<div class="payonce pop" style="{d(9,1.9)}">Pay once.</div>
<div class="free fu" style="{d(9,.1)}">Free to use</div>
<div class="free2 fu" style="{d(9,2.3)}">Pro is a one-time payment</div>''', 'cream'))
# 10 cta
S.append(scene(10, f'''<img class="bigicon pop" style="{d(10,0)}" src="{A}icon.png" alt="">
<div class="word fu" style="{d(10,.2)}">Scannera</div>
<div class="search fu" style="{d(10,.4)}">🔍 <span class="typed" style="{d(10,.7)}">Scannera</span><i class="caret"></i></div>
<div class="gp pop" style="{d(10,1.6)}">▶ Get it on Google Play</div>
<div class="again fu" style="{d(10,2.4)}">Take the test yourself ✈️</div>''', 'navy'))

# word-by-word captions
caps = []
for i, txt in enumerate(N):
    words = txt.split(); w = [len(x) + 2 for x in words]; tot = sum(w); t0 = vo[i]; dur = D[i]
    times = []; c = t0
    for x in w: times.append((c, c + dur * x / tot)); c += dur * x / tot
    chunks = []; cur = []
    for j, word in enumerate(words):
        cur.append(j)
        if len(cur) == 3 or re.search(r'[.?,!]$', word): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for k, ch in enumerate(chunks):
        a = times[ch[0]][0]; b = times[chunks[k+1][0]][0] if k + 1 < len(chunks) else times[ch[-1]][1] + .15
        spans = ''.join(f'<span style="animation-delay:{times[j][0]:.2f}s;animation-duration:{times[j][1]-times[j][0]:.2f}s">{words[j]}</span> ' for j in ch)
        caps.append(f'<div class="chunk" style="animation-delay:{a:.2f}s;animation-duration:{b-a:.2f}s">{spans.strip()}</div>')

head = open('reel-head.html').read()
open('reel.html', 'w').write(head + ''.join(S) + '<div class="caps">' + '\n'.join(caps) + '</div><div class="pbar"><i style="animation-duration:' + str(TOTAL) + 's"></i></div></body></html>')
json.dump({'vo_starts': vo, 'total': TOTAL, 'scene_starts': sc}, open('vo/timeline.json', 'w'))
print('total', TOTAL, 'scenes', [round(x, 1) for x in sc])
