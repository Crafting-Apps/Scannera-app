# Sound for Short 9 (no voice): tension until airplane mode goes on, a beat after, a pop when the QR
# appears, a scan beep when phone 2 reads it, a chord on the end card. -> out/short-9-mix.wav
import numpy as np, wave, os
SR = 48000; T = 25.0; n = int(T * SR); rng = np.random.default_rng(9)
def tt(s): return np.arange(int(s * SR)) / SR
def nt(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, x, at, g=1.0):
    s = int(at * SR); x = x[:max(0, n - s)]; buf[s:s + len(x)] += g * x
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
music = np.zeros(n); sfx = np.zeros(n)
BPM = 120; beat = 60 / BPM; DROP = 2.5; END = 21.5
kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-tt(.4) * 30)) * tt(.4)) * np.exp(-tt(.4) * 9)
hat = np.diff(rng.standard_normal(int(.05 * SR)) * np.exp(-tt(.05) * 90), prepend=0)
clap = rng.standard_normal(int(.18 * SR)) * np.exp(-tt(.18) * 22)
prog = [[45, 57, 60, 64], [41, 53, 57, 60], [36, 48, 52, 55], [43, 55, 59, 62]]
t = tt(DROP); add(music, (np.sin(2 * np.pi * nt(33) * t) + .5 * np.sin(2 * np.pi * nt(45) * t)) * np.minimum(t / .8, 1) * .5, 0)
for b in range(int(DROP / (beat / 2))): add(music, hat, b * beat / 2, .12)
for b in range(int((END - DROP) / beat)):
    at = DROP + b * beat; ch = prog[(b // 4) % 4]
    add(music, kick, at, .9); add(music, hat, at + beat / 2, .18)
    if b % 2 == 1: add(music, clap, at, .25)
    if b % 4 == 0:
        t = tt(beat * 4); add(music, np.sign(np.sin(2 * np.pi * nt(ch[0] - 12) * t)) * .5 * np.exp(-((t % beat) * 5)), at, .16)
        for k in range(4):
            ts = tt(.35); add(music, sum(np.sin(2 * np.pi * nt(m + 12) * ts) for m in ch[1:]) * np.exp(-ts * 7), at + k * beat + beat / 2, .07)
ts = tt(3.5); add(music, sum(np.sin(2 * np.pi * nt(m + 12) * ts) for m in [57, 60, 64, 69]) * np.exp(-ts * 1.3), END, .16)
music = lp(music, 4)
def whoosh(L=.45): x = lp(rng.standard_normal(int(L * SR)), 30); return x * np.sin(np.pi * tt(L) / L) ** 2
def tone(f, L, d): return np.sin(2 * np.pi * f * tt(L)) * np.exp(-tt(L) * d)
add(sfx, whoosh(), 2.2, .5)                                    # airplane mode on
add(sfx, tone(1320, .25, 18) + .5 * tone(1980, .25, 22), 2.5, .35)
add(sfx, tone(660, .18, 20), 9.5, .4); add(sfx, tone(990, .22, 16), 9.6, .4)   # QR appears
add(sfx, whoosh(.35), 12.3, .35)
add(sfx, tone(2000, .12, 30), 16.3, .45)                      # scan beep
add(sfx, whoosh(.5), 21.3, .45)
mix = music * .8 + sfx; mix /= max(1e-9, np.abs(mix).max()) / .89
f = np.ones(n); f[-int(.8 * SR):] = np.linspace(1, 0, int(.8 * SR)); mix *= f
os.makedirs('out', exist_ok=True)
pcm = (np.stack([mix, mix], 1) * 32767).astype('<i2')
with wave.open('out/short-9-mix.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('out/short-9-mix.wav')
