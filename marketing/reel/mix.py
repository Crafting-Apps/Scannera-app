# Reel audio: upbeat generated beat + sound effects (+ voice). python mix.py -> vo/reel-voice.wav, vo/reel-music.wav
import json, numpy as np, soundfile as sf
SR = 48000; tl = json.load(open('vo/timeline.json')); D = json.load(open('vo/durations.json'))['reel']
T = tl['total']; n = int(T * SR); rng = np.random.default_rng(7)
def nt(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, x, at, g=1.0):
    s = int(at * SR); x = x[:max(0, n - s)]; buf[s:s + len(x)] += g * x
def tt(sec): return np.arange(int(sec * SR)) / SR
BPM = 118; beat = 60 / BPM
music = np.zeros(n)
kick = (lambda t: np.sin(2 * np.pi * (50 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 9))(tt(.4))
hat = rng.standard_normal(int(.05 * SR)) * np.exp(-tt(.05) * 90); hat = np.diff(hat, prepend=0)
clap = rng.standard_normal(int(.18 * SR)) * np.exp(-tt(.18) * 22)
prog = [[45, 57, 60, 64], [41, 53, 57, 60], [36, 48, 52, 55], [43, 55, 59, 62]]  # Am F C G
start = 0.0
for b in range(int(T / beat) + 1):
    at = start + b * beat; ch = prog[(b // 4) % 4]
    if at > T - 1.2: break
    add(music, kick, at, .9)
    if b % 2 == 1: add(music, clap, at, .25)
    add(music, hat, at + beat / 2, .18)
    if b % 4 == 0:  # chord stab + bass for the bar
        t = tt(beat * 4)
        bass = np.sign(np.sin(2 * np.pi * nt(ch[0] - 12) * t)) * .5 * np.exp(-((t % beat) * 5))
        add(music, bass, at, .16)
        for k in range(4):
            ts = tt(.35); st = sum(np.sin(2 * np.pi * nt(m + 12) * ts) for m in ch[1:]) * np.exp(-ts * 7)
            add(music, st, at + k * beat + beat / 2, .07)
music = np.convolve(music, np.ones(4) / 4, 'same')
# final hit + ring-out at the CTA
ts = tt(2.0); add(music, sum(np.sin(2 * np.pi * nt(m + 12) * ts) for m in [57, 60, 64, 69]) * np.exp(-ts * 2), T - 1.9, .12)
sfx = np.zeros(n)
def whoosh(L=.35):
    x = rng.standard_normal(int(L * SR)); x = np.convolve(x, np.ones(30) / 30, 'same'); e = np.sin(np.pi * tt(L) / L) ** 2; return x * e
for s in tl['scene_starts'][1:]: add(sfx, whoosh(), max(0, s - .18), .5)
ding = lambda: sum(np.sin(2 * np.pi * f * tt(.9)) * np.exp(-tt(.9) * 5) for f in (1318, 1976)) / 2
buzz = lambda: np.sign(np.sin(2 * np.pi * 110 * tt(.35))) * np.exp(-tt(.35) * 6) * .6
sc = tl['scene_starts']
add(sfx, buzz(), sc[2] + .7, .35); add(sfx, ding(), sc[3] + .05, .4); add(sfx, ding(), sc[9] + 1.9, .3)
for k in range(8): add(sfx, rng.standard_normal(int(.015 * SR)) * np.exp(-tt(.015) * 300), sc[10] + .7 + k * .1, .2)
voice = np.zeros(n)
for i, st in enumerate(tl['vo_starts']):
    a, sr = sf.read(f'vo/reel-{i}.wav'); a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a); add(voice, a, st)
voice /= np.abs(voice).max() / .9; music /= np.abs(music).max()
env = np.convolve(np.abs(voice) > .02, np.ones(int(.3 * SR)) / int(.3 * SR), 'same'); duck = 1 - .5 * np.clip(env * 3, 0, 1)
fade = np.clip(np.minimum(tt(T)[:n] / .05, (T - tt(T)[:n]) / .8), 0, 1)
for name, mix in (('voice', voice + (.30 * music * duck + .5 * sfx)), ('music', .8 * music + .6 * sfx)):
    mix = mix * fade; mix /= max(1, np.abs(mix).max() / .95)
    sf.write(f'vo/reel-{name}.wav', np.stack([mix, mix], 1), SR)
print('ok', T)
