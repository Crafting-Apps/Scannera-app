# Sound for short-8 (no voice): sound effects + generated beat that drops when the clean page appears. -> ../vo/short-8-mix.wav
import numpy as np, soundfile as sf
SR = 48000; T = 25.0; n = int(T * SR); rng = np.random.default_rng(11)
def tt(s): return np.arange(int(s * SR)) / SR
def nt(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, x, at, g=1.0):
    s = int(at * SR); x = x[:max(0, n - s)]; buf[s:s + len(x)] += g * x
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
music = np.zeros(n); sfx = np.zeros(n)
BPM = 118; beat = 60 / BPM; DROP = 4.95
kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-tt(.4) * 30)) * tt(.4)) * np.exp(-tt(.4) * 9)
hat = np.diff(rng.standard_normal(int(.05 * SR)) * np.exp(-tt(.05) * 90), prepend=0)
clap = rng.standard_normal(int(.18 * SR)) * np.exp(-tt(.18) * 22)
prog = [[45, 57, 60, 64], [41, 53, 57, 60], [36, 48, 52, 55], [43, 55, 59, 62]]
# intro tension: low drone + ticking hats until the drop
t = tt(DROP); add(music, (np.sin(2 * np.pi * nt(33) * t) + .5 * np.sin(2 * np.pi * nt(45) * t)) * np.minimum(t / 1.5, 1) * .5, 0)
for b in range(int(DROP / (beat / 2))): add(music, hat, b * beat / 2, .12)
riser = rng.standard_normal(int(1.6 * SR)); riser = lp(riser, 8) * np.linspace(0, 1, len(riser)) ** 2; add(music, riser, DROP - 1.6, .25)
for b in range(int((T - DROP) / beat) + 1):
    at = DROP + b * beat; ch = prog[(b // 4) % 4]
    if at > T - 1.5: break
    add(music, kick, at, .9); add(music, hat, at + beat / 2, .18)
    if b % 2 == 1: add(music, clap, at, .25)
    if b % 4 == 0:
        t = tt(beat * 4); add(music, np.sign(np.sin(2 * np.pi * nt(ch[0] - 12) * t)) * .5 * np.exp(-((t % beat) * 5)), at, .16)
        for k in range(4):
            ts = tt(.35); add(music, sum(np.sin(2 * np.pi * nt(m + 12) * ts) for m in ch[1:]) * np.exp(-ts * 7), at + k * beat + beat / 2, .07)
ts = tt(3.0); add(music, sum(np.sin(2 * np.pi * nt(m + 12) * ts) for m in [57, 60, 64, 69]) * np.exp(-ts * 1.5), 21.4, .14)
music = lp(music, 4)
# sound effects
def crinkle(L):
    x = np.zeros(int(L * SR))
    for _ in range(int(L * 90)):
        s = rng.integers(0, len(x) - 800); m = rng.integers(80, 700)
        x[s:s + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (m / 4)) * rng.uniform(.2, 1)
    return np.diff(x, prepend=0) * np.sin(np.pi * tt(L) / L)[:len(x)] ** .5
def whoosh(L=.4):
    x = lp(rng.standard_normal(int(L * SR)), 30); return x * np.sin(np.pi * tt(L) / L) ** 2
def tick(f=2400): return np.sin(2 * np.pi * f * tt(.06)) * np.exp(-tt(.06) * 80)
def click(): return np.diff(rng.standard_normal(int(.03 * SR)) * np.exp(-tt(.03) * 200), prepend=0)
def ding(fs=(1318, 1976), L=.9): return sum(np.sin(2 * np.pi * f * tt(L)) * np.exp(-tt(L) * 5) for f in fs) / len(fs)
add(sfx, crinkle(1.4), 0.0, .5)
add(sfx, whoosh(), 2.25, .45)
for i in range(4): add(sfx, tick(1800 + 300 * i), 3.5 + i * .12, .35)
add(sfx, click(), 4.55, .9); add(sfx, click(), 4.68, .6)
sw = np.sin(2 * np.pi * np.cumsum(np.linspace(600, 2400, int(.7 * SR))) / SR) * np.sin(np.pi * tt(.7) / .7); add(sfx, sw, 5.0, .12)
for i, at in enumerate((6.2, 6.6, 7.0)): add(sfx, tick(1400 + 200 * i), at, .4)
add(sfx, whoosh(1.4), 8.9, .4); add(sfx, whoosh(1.0), 10.3, .25)
sc = np.sin(2 * np.pi * np.cumsum(np.linspace(900, 1500, int(1.3 * SR))) / SR) * .3 * np.sin(np.pi * tt(1.3) / 1.3); add(sfx, sc, 11.5, .25)
for i in range(9): add(sfx, tick(2000 + 90 * i), 12.7 + i * .16, .25)
add(sfx, ding(), 14.4, .35)
add(sfx, click(), 16.3, .8); add(sfx, ding((1568, 2093), .7), 16.5, .3); add(sfx, whoosh(.5), 16.75, .4)
add(sfx, whoosh(), 18.3, .4)
thump = np.sin(2 * np.pi * 90 * tt(.25)) * np.exp(-tt(.25) * 14)
for at in (19.0, 19.5, 20.0): add(sfx, thump, at, .5)
add(sfx, whoosh(), 21.2, .45); add(sfx, ding((1047, 1568, 2093), 1.5), 22.6, .3)
music /= np.abs(music).max(); sfx /= np.abs(sfx).max()
mix = .75 * music + .7 * sfx
t = tt(T)[:n]; mix *= np.clip(np.minimum(t / .02, (T - t) / 1.0), 0, 1); mix /= np.abs(mix).max() / .95
mix = np.tanh(2.2 * mix) / np.tanh(2.2); mix /= np.abs(mix).max() / .95
sf.write('../vo/short-8-mix.wav', np.stack([mix, mix], 1), SR); print('ok')
