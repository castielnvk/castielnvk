import json,glob,numpy as np,cv2,math
X0,X1,Y0,Y1=4940000,5660000,4268000,5548000; R=6378137; S=2
def px(lon,lat): return ((math.radians(lon)*R-X0)/(X1-X0)*1440*S,(Y1-math.log(math.tan(math.pi/4+math.radians(lat)/2))*R)/(Y1-Y0)*2560*S)
T=json.load(open('ne/package/countries-10m.json')); sc,tr=T['transform']['scale'],T['transform']['translate']; A=[]
for a in T['arcs']:
    x=y=0; o=[]
    for d in a: x+=d[0]; y+=d[1]; o.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
    A.append(o)
g=[c for c in T['objects']['countries']['geometries'] if c['properties']['name']=='Azerbaijan'][0]; rings=[]
for poly in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
    for r in poly:
        p=[]
        for i in r: p+=A[i] if i>=0 else A[~i][::-1]
        rings.append(np.array([px(*q) for q in p],np.float32))
fill=np.zeros((2560*S,1440*S),np.uint8); line=fill.copy()
for r in rings: cv2.fillPoly(fill,[r.round().astype(np.int32)],255); cv2.polylines(line,[(r*16).round().astype(np.int32)],True,255,3,cv2.LINE_AA,4)
cv2.imwrite('g/az_fill.png',fill); cv2.imwrite('g/az_line.png',line); print('rings',len(rings),'area',(fill>0).mean())
for y in (2019,2026):
    a=np.stack([cv2.imread(f,0) for f in sorted(glob.glob(f'n/az{y}_*.png'))]).astype(np.float32); a=a-np.median(a,(1,2))[:,None,None]; m=np.median(a,0); m=np.clip((m-16)/(215-16),0,1)
    b=cv2.resize(m,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).clip(0,1); gl=cv2.GaussianBlur(b,(0,0),5)*.55+cv2.GaussianBlur(b,(0,0),16)*.45; v=b**.85*1.05+gl*.9
    o=np.zeros((2560*S,1440*S,3),np.float32)+np.array([.010,.016,.028]); o+=(fill/255.)[...,None]*np.array([.020,.026,.036]); o+=np.clip(v,0,1.5)[...,None]*np.array([1.0,.70,.36])+(np.clip(b-.45,0,1)*1.1)[...,None]*np.array([.3,.45,.5])
    cv2.imwrite(f'g/az{y}.png',(np.clip(o,0,1)[...,::-1]*255).astype(np.uint8)); print(y,'sum lights inside',round(float((m*(cv2.resize(fill,(1440,2560))>0)).sum())))
z=[]
for y in (2019,2026):
    i=cv2.imread(f'g/az{y}.png').astype(np.float32); l=cv2.imread('g/az_line.png',0)[...,None]/255.; i=i*(1-l*.6)+l*.6*np.array([130,195,230]); z.append(cv2.resize(i[int(1400*1):int(3700)],(900,int(900*2300/2880)),interpolation=cv2.INTER_AREA))
cv2.imwrite('n/night.jpg',np.hstack(z))
