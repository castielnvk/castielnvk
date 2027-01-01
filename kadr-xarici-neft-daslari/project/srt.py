from text import SUBS
from common import *
f=lambda t: f'{int(t//3600):02}:{int(t//60%60):02}:{int(t%60):02},{int(round(t%1*1000))%1000:03}'
o=[(s['t_in'],s['t_out'],' '.join(w[0] for w in c)) for s,c in zip(SUBS,CHUNKS)]+[(V(86.18)-.1,V(88.5)+.5,'çox vaxt kadr xaricində qalır.')]
open('out.srt','w').write('\n'.join(f'{i+1}\n{f(max(a,0))} --> {f(b)}\n{t}\n' for i,(a,b,t) in enumerate(o)))
