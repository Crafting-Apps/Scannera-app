# Voice-over for Short 9: narration.json [[start_s, text], ...] -> out/vo9-<i>.wav (silence trimmed) + out/vo9.json
# run with the kokoro-onnx venv: python tts9.py <model.onnx> <voices.npz> [voice] [speed]
import sys, json, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro(sys.argv[1], sys.argv[2]); voice = sys.argv[3] if len(sys.argv) > 3 else 'af_heart'; speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.1
os.makedirs('out', exist_ok=True); info = []
for i, (st, t) in enumerate(json.load(open('narration.json'))):
    a, sr = k.create(t, voice=voice, speed=speed, lang='en-us')
    idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - int(.03 * sr)):idx[-1] + int(.08 * sr)]
    sf.write(f'out/vo9-{i}.wav', a, sr, subtype='PCM_16'); info.append([st, round(len(a) / sr, 2), t])
nxt = [s for s, _, _ in info[1:]] + [30.0]
for (st, d, t), n in zip(info, nxt): print(f'{st:5.2f} +{d:4.2f} -> {st+d:5.2f}  (next {n:5.2f}) {"OVER " if st+d > n-.05 else ""}{t}')
json.dump(info, open('out/vo9.json', 'w'))
