B=60/130;F=30;G='new/';HD=20          # HD: handle frames before/after every shot
W,H=1080,1350
D,A,X,V,Q='x9z2dey','xbv2nc6','xc1hs9u','xbvjo1q','xbutju6_a'
v=(577,60,766,958);x=(128,0,768,960);p=(664,0,864,1080);s=(676,0,740,796)
o=99.37;o2=767.37                     # speech source time minus reel time: shots marked s are in sync
at=lambda b,off:round(b*B+off,3)
L=[(A,65.0,5,(718,0,864,1080),None),(Q,at(5,o),5,s,"subj"),(V,34.53,3,v,"slats"),("xake4uu",57.4,4,p,"subjR"),(Q,at(17,o),4,s,"star"),
(A,78.3,4,(578,0,864,1080),"hold"),(V,28.47,3,v,"slats"),(Q,at(28,o),4,s,"subj"),(D,395.5,3,(450,0,704,880),"word"),(V,60.92,3,v,"hold"),
(A,69.6,5,(628,0,864,1080),"star"),(Q,at(43,o2),4,s,"subjR"),("xake4uu",121.5,3,p,"slats"),(X,139.4,4,x,"hold"),(Q,994.95,6,(640,0,864,796),"star")]
S=[round(sum(q[2] for q in L[:i])*B*F) for i in range(len(L)+1)]
TN={"word":40}                         # transition length in frames, centred on the cut
tn=lambda t:TN.get(t,24)
fade=lambda i:round(L[i][3][3]*W/L[i][3][2]) if L[i][3][3]*W/L[i][3][2]<H-20 else 0
# usable source range of tight shots; handle frames outside it hold the nearest good frame
RG={2:(34.17,36.23),6:(28.34,30.66),8:(395.18,397.11),9:(60.58,62.8)}
def ck(i,k):
    if i in RG:k=min(max(k,int(np.ceil((RG[i][0]-L[i][1])*F))+HD),int((RG[i][1]-L[i][1])*F)+HD)
    return k
import numpy as np
