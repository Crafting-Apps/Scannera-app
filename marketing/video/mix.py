# Build voice + generated music track for each video, and SRT captions.
# run with the kokoro-onnx venv (numpy, soundfile): python mix.py
import json, os, re, sys, numpy as np, soundfile as sf
SR = 48000
narr = json.load(open('narration.json'))
# python mix.py [video ...]: only those videos (default: all with a timeline)
tl = {}
for f, key in (('vo/main-timeline.json', 'main'), ('vo/shorts-timeline.json', None), ('vo/shorts-v2-timeline.json', None)):
    if os.path.exists(f): tl.update({key: json.load(open(f))} if key else json.load(open(f)))
narr = {k: v for k, v in narr.items() if k in tl and (not sys.argv[1:] or k in sys.argv[1:])}

def note(m): return 440 * 2 ** ((m - 69) / 12)
CHORDS = [[48, 55, 64, 71, 74], [45, 52, 60, 67, 71], [41, 48, 57, 64, 67], [43, 50, 59, 62, 69]]  # Cmaj9 Am9 Fmaj9 G6/9

def music(total, seed=1):
    n = int(total * SR); t = np.arange(n) / SR; out = np.zeros(n)
    bar = 2.4; rng = np.random.default_rng(seed)
    for k in range(int(total / bar) + 2):
        ch = CHORDS[k % 4]; s0 = int(k * bar * SR); L = int((bar + 1.2) * SR)
        if s0 >= n: break
        L = min(L, n - s0); tt = np.arange(L) / SR
        env = np.minimum(tt / 0.8, 1) * np.exp(-np.maximum(tt - bar, 0) / 0.4)
        pad = sum(np.sin(2 * np.pi * note(m + 12) * tt * (1 + d)) for m in ch[1:] for d in (-.0015, .0015)) / 8
        bass = np.sin(2 * np.pi * note(ch[0] - 12) * tt) * np.minimum(tt / .05, 1) * np.exp(-tt / 1.5)
        out[s0:s0 + L] += .18 * pad * env + .22 * bass
        for j in range(8):  # eighth-note arpeggio
            a0 = s0 + int(j * bar / 8 * SR)
            if a0 >= n: break
            m = ch[[1, 2, 3, 4, 3, 2, 4, 3][j]] + 24; Lp = min(int(1.0 * SR), n - a0); tp = np.arange(Lp) / SR
            pl = (np.sin(2 * np.pi * note(m) * tp) + .3 * np.sin(4 * np.pi * note(m) * tp)) * np.exp(-tp / .25) * np.minimum(tp / .004, 1)
            out[a0:a0 + Lp] += .07 * pl * (0.8 + 0.4 * rng.random())
    # simple stereo-ish smoothing + fades
    out = np.convolve(out, np.ones(6) / 6, 'same')
    f = np.minimum(1, np.minimum(t / 1.5, (total - t) / 2.5)); return out * np.clip(f, 0, 1)


# Energetic bed for ad-style videos: four-on-the-floor kick, off-beat hats, and a whoosh on every cut.
ENERGETIC = {'short-one-app'}

def beat(total, cuts, bpm=124, seed=3):
    n = int(total * SR); out = np.zeros(n); rng = np.random.default_rng(seed); b = 60 / bpm
    def put(at, sig):
        s0 = int(at * SR)
        if 0 <= s0 < n: L = min(len(sig), n - s0); out[s0:s0 + L] += sig[:L]
    tk = np.arange(int(.35 * SR)) / SR
    kick = np.sin(2 * np.pi * (45 + 110 * np.exp(-tk / .03)) * tk) * np.exp(-tk / .12)
    th = np.arange(int(.06 * SR)) / SR
    hat = rng.standard_normal(len(th)) * np.exp(-th / .012); hat = np.diff(hat, prepend=0)
    for k in range(int(total / b) + 1):
        if k * b > total - 1.2: break
        put(k * b, .9 * kick); put(k * b + b / 2, .25 * hat)
    tw = np.arange(int(.45 * SR)) / SR
    wh = rng.standard_normal(len(tw)); wh = np.convolve(wh, np.ones(40) / 40, 'same') * np.sin(np.pi * tw / tw[-1]) ** 2
    for c in cuts[1:]: put(c - .2, 1.6 * wh)
    return out

def srt_time(x):
    h, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{int(h):02}:{int(m):02}:{int(s):02},{int(round((s % 1) * 1000)):03}"

for vid, segs in narr.items():
    total = tl[vid]['total']; starts = tl[vid]['vo_starts']; n = int(total * SR)
    voice = np.zeros(n); cues = []
    for i, txt in enumerate(segs):
        a, sr = sf.read(f'vo/{vid}-{i}.wav'); a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
        s0 = int(starts[i] * SR); a = a[:n - s0]; voice[s0:s0 + len(a)] += a
        # captions: split on sentences, time by character share
        parts = [p for p in re.split(r'(?<=[.?!])\s+', txt) if p]; d = len(a) / SR; c = starts[i]; tot = sum(map(len, parts))
        for p in parts:
            e = c + d * len(p) / tot; cues.append((c, e, p.replace(' dot in', '.in').replace('scannera.in, slash blog', 'scannera.in/blog'))); c = e
    voice /= max(1e-6, np.abs(voice).max()) / 0.85
    mus = music(total); mus /= np.abs(mus).max()
    if vid in ENERGETIC:
        bt = beat(total, [x - 0.2 for x in starts]); bt /= np.abs(bt).max(); mus = 0.6 * mus + 0.9 * bt
    env = np.convolve(np.abs(voice) > 0.02, np.ones(int(.35 * SR)) / int(.35 * SR), 'same'); duck = 1 - 0.55 * np.clip(env * 3, 0, 1)
    mix = voice + (0.32 if vid in ENERGETIC else 0.22) * mus * duck
    mix /= max(1, np.abs(mix).max() / 0.95)
    sf.write(f'vo/{vid}-mix.wav', np.stack([mix, mix], 1), SR)
    with open(f'out/{vid if vid != "main" else "scannera-main"}.srt', 'w') as fh:
        for k, (a, b, p) in enumerate(cues, 1): fh.write(f"{k}\n{srt_time(a)} --> {srt_time(b)}\n{p}\n\n")
    print(vid, total, len(cues), 'cues')
