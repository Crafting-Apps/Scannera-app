# Synthesize narration.json segments to vo/<video>-<i>.wav and vo/durations.json
# run with the kokoro-onnx venv: python tts.py <model.onnx> <voices.npz> [voice] [speed]
import sys,json,os,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro(sys.argv[1],sys.argv[2]);voice=sys.argv[3] if len(sys.argv)>3 else 'af_heart';speed=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
os.makedirs('vo',exist_ok=True)
# ONLY=a,b limits to those videos; other durations already in vo/durations.json are kept
only=[x for x in os.environ.get('ONLY','').split(',') if x]
dur=json.load(open('vo/durations.json')) if os.path.exists('vo/durations.json') else {}
for vid,segs in json.load(open('narration.json')).items():
    if only and vid not in only: continue
    dur[vid]=[]
    for i,t in enumerate(segs):
        a,sr=k.create(t,voice=voice,speed=speed,lang='en-us');sf.write(f'vo/{vid}-{i}.wav',a,sr);dur[vid].append(round(len(a)/sr,2))
    print(vid,dur[vid])
json.dump(dur,open('vo/durations.json','w'),indent=1)
