import sys,math; sys.path.insert(0,'../sat')
import os; os.chdir('../sat'); from fetch import get,win; os.chdir('../neft')
from concurrent.futures import ThreadPoolExecutor
E='S2C_MSIL2A_20260916T072611_R049_T39TVE_20260916T105811'; F=E.replace('TVE','TUE'); N='S2B_MSIL2A_20260723T072619_R049_T39TVE_20260723T094118'
R='950,6800'; C=('B04','B03','B02'); J=[]
m=lambda la: math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2))); im=lambda y: math.degrees(2*math.atan(math.exp(math.radians(y)))-math.pi/2)
y0,y1=m(39.90),m(40.68); X=[49.70,50.18,50.66,51.14]; ym=(y0+y1)/2
for i in range(3):
    for j,(a,b) in enumerate(((ym,y1),(y0,ym))):
        bb=f'{X[i]:.5f},{im(a):.5f},{X[i+1]:.5f},{im(b):.5f}'; w=1440; h=round(w*(b-a)/.48)
        J.append(('sentinel-2-l2a',E,bb,w,h,C,R,f'sat/m{i}{j}_E.png'))
        if i==0: J.append(('sentinel-2-l2a',F,bb,w,h,C,R,f'sat/m{i}{j}_F.png'))
J.append(('sentinel-2-l2a',N,win(50.85,40.23,.16),1152,2048,C,R,'sat/nd.png'))
with ThreadPoolExecutor(9) as e: print(list(e.map(get,J)))
import json; json.dump([X,y0,y1],open('sat/g.json','w'))
