# python tts.py <model.onnx> <voices.npz> [voice] [speed]  -> vo/reel-<i>.wav + vo/durations.json (leading/trailing silence trimmed)
import sys,json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro(sys.argv[1],sys.argv[2]);voice=sys.argv[3] if len(sys.argv)>3 else 'af_heart';speed=float(sys.argv[4]) if len(sys.argv)>4 else 1.1
os.makedirs('vo',exist_ok=True);dur={}
for vid,segs in json.load(open('narration.json')).items():
    dur[vid]=[]
    for i,t in enumerate(segs):
        a,sr=k.create(t,voice=voice,speed=speed,lang='en-us')
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-int(.03*sr)):idx[-1]+int(.08*sr)]
        sf.write(f'vo/{vid}-{i}.wav',a,sr);dur[vid].append(round(len(a)/sr,2))
    print(vid,dur[vid],round(sum(dur[vid]),1))
json.dump(dur,open('vo/durations.json','w'))
