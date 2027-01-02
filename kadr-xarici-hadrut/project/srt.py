from render import SUBS, SQ, TEL, TEL0
from common import *
f = lambda t: f'{int(t//3600):02}:{int(t//60%60):02}:{int(t%60):02},{int(round(t%1*1000))%1000:03}'
o = [(s['t_in'], s['t_out'], ' '.join(w[0] for w in c)) for s, c in zip(SUBS, CHUNKS)] + [(V(116.87) - .1, V(120.35) + .4, 'Onların hekayəsi kadr xaricində qaldı.')] + [(b, c, '«' + a + '»') for a, b, c in SQ] + [(TEL0 + t0 + .2, TEL0 + (TEL[i + 1][2] + .15 if i < 4 else 8.1), 'Teleqram: ' + b if i == 0 else b) for i, (a, b, t0) in enumerate(TEL)]
o.sort(); o = [(a, min(b, o[i + 1][0]) if i + 1 < len(o) else b, t) for i, (a, b, t) in enumerate(o)]
open('out.srt', 'w').write('\n'.join(f'{i+1}\n{f(max(a,0))} --> {f(b)}\n{t}\n' for i, (a, b, t) in enumerate(o)))
