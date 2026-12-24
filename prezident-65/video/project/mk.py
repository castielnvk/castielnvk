import sys,cv2,numpy as np
from sg import seg
from tl import *
J=[]
for i in range(len(L)):
    n=S[i+1]-S[i];K=set()
    if L[i][4] in("subj","subjR"):K|={ck(i,k) for k in range(HD-12,HD+12)}
    if i+1<len(L) and L[i+1][4]=="hold":K|={ck(i,k) for k in range(HD+n-12,HD+n+12)}
    J+=[(i,k) for k in sorted(K)]
J=J[int(sys.argv[1])::int(sys.argv[2])];c={}
for i,k in J:
    if i not in c:c={i:[cv2.VideoCapture(f"z/{i:02d}.mkv"),-1,None]}
    q=c[i]
    while q[1]<k:_,q[2]=q[0].read();q[1]+=1
    cv2.imwrite(f"ms/{i:02d}_{k:03d}.png",(seg(cv2.resize(q[2],(540,675)))*255).astype(np.uint8))
print(len(J))
