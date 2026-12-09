# Stretch main.html scenes to fit narration -> main-vo.html + vo/main-timeline.json
import re,json
LEAD,TAIL=0.7,1.1
html=open('main.html').read();narr=json.load(open('vo/durations.json'))['main']
parts=re.split(r'(?=<!-- S\d)',html);head,secs=parts[0],parts[1:]
starts=[float(re.search(r'--s:([\d.]+)s',s).group(1)) for s in secs];ORIG_END=72.0
L=[(starts[i+1] if i+1<len(starts) else ORIG_END)-starts[i] for i in range(len(starts))]
newL=[max(L[i],LEAD+narr[i]+TAIL) for i in range(len(L))]
ns=[0.0]
for x in newL[:-1]: ns.append(round(ns[-1]+x,2))
out=[];tl=[]
for i,s in enumerate(secs):
    f=min(newL[i]/L[i],1.5)
    def sh(m): k,v=m.group(1),float(m.group(2));return f"--{k}:{ns[i]+(v-starts[i])*(f if k=='d' else 1):.2f}s"
    s=re.sub(r'--(d|s):([\d.]+)s',sh,s)
    if i+1<len(secs): s=re.sub(r'--e:[\d.]+s',f"--e:{ns[i+1]-.2:.2f}s",s)
    out.append(s);tl.append(round(ns[i]+LEAD,2))
total=round(ns[-1]+newL[-1],2)
open('main-vo.html','w').write(head+''.join(out));json.dump({'vo_starts':tl,'total':total},open('vo/main-timeline.json','w'))
print('scene starts',ns,'total',total)
