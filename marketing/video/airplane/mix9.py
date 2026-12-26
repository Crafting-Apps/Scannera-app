# Sound for Short 9 (30 s): voice-over from out/vo9-*.wav (tts9.py) over tension through rounds 1-2 with a fail buzz on each, the beat drops when
# Scannera's round starts, success dings when the QR is made and read, ticks on the scoreboard. -> out/short-9-mix.wav
import numpy as np, wave, os
SR = 48000; T = 30.0; n = int(T * SR); rng = np.random.default_rng(9)
def tt(s): return np.arange(int(s * SR)) / SR
def nt(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, x, at, g=1.0):
    s = int(at * SR); x = x[:max(0, n - s)]; buf[s:s + len(x)] += g * x
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
music = np.zeros(n); sfx = np.zeros(n)
BPM = 120; beat = 60 / BPM; DROP = 8.4; END = 26.0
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
def buzz(L=.45):
    t = tt(L); return (np.sign(np.sin(2 * np.pi * 110 * t)) + .6 * np.sign(np.sin(2 * np.pi * 116 * t))) * np.exp(-t * 4) * .5
def ding(at): add(sfx, tone(1320, .4, 9) + .6 * tone(1760, .4, 11), at, .4); add(sfx, tone(1980, .5, 8), at + .09, .3)
add(sfx, whoosh(), 2.5, .4); add(sfx, buzz(), 3.6, .45)          # round 1 fails
add(sfx, whoosh(), 5.5, .4); add(sfx, buzz(), 6.6, .45)          # round 2 fails
add(sfx, whoosh(.6), 8.1, .55)                                    # round 3: Scannera
add(sfx, tone(1320, .25, 18) + .5 * tone(1980, .25, 22), 8.6, .3) # airplane mode chip
ding(15.3)                                                        # QR made offline
add(sfx, tone(2000, .12, 30), 20.0, .45); ding(20.2)              # read on phone 2
add(sfx, whoosh(.4), 22.9, .4)
for k, at in enumerate((23.3, 23.7)): add(sfx, tone(300, .2, 14), at, .35)
ding(24.1)                                                        # scoreboard winner
add(sfx, whoosh(.5), 25.9, .45)
# voice-over (tts9.py): placed at its start time; music and effects duck under it
import json
def readwav(f):
    with wave.open(f) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768; sr = w.getframerate()
        if w.getnchannels() == 2: x = x[::2]
    return np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
voice = np.zeros(n)
if os.path.exists('out/vo9.json'):
    for i, (st, d, txt) in enumerate(json.load(open('out/vo9.json'))): add(voice, readwav(f'out/vo9-{i}.wav'), st)
    voice /= max(1e-9, np.abs(voice).max()) / .9
env = np.convolve((np.abs(voice) > .02).astype(float), np.ones(int(.3 * SR)) / int(.3 * SR), 'same'); duck = 1 - .55 * np.clip(env * 3, 0, 1)
music *= duck; sfx *= 1 - .35 * np.clip(env * 3, 0, 1)
mix = voice + .45 * (music * .8 + sfx)
mix /= max(1e-9, np.abs(mix).max()) / .89
f = np.ones(n); f[-int(.25 * SR):] = np.linspace(1, 0, int(.25 * SR)); mix *= f
os.makedirs('out', exist_ok=True)
pcm = (np.stack([mix, mix], 1) * 32767).astype('<i2')
with wave.open('out/short-9-mix.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('out/short-9-mix.wav')
