import json; from common import V
R=[(9.8,15.3),(15.3,20.6),(32.85,35.3),(48.25,51.45),(77.35,85.9)]; F=[(int(V(a)*24)-2,int(V(b)*24)+12) for a,b in R]
F[0]=(F[0][0],F[1][0]); a,b=F[-1]; m=(a+b)//2; F[-1]=(a,m); F.append((m,b)); json.dump(F,open('patch.json','w')); print('\n'.join(f'{i} {a} {b}' for i,(a,b) in enumerate(F)))
