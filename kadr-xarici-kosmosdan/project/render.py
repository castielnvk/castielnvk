"""Azerbaijan from space, 38 New Years. Real NASA/USGS/Copernicus imagery. 30 fps, beat = 0.5 s. Usage: render.py OUT F0 F1 | render.py still t1,t2,... out.jpg"""
import numpy as np,cv2,math,sys,subprocess,functools
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1)
W,H,FPS,DUR=1080,1920,30,51.5; K='../king/fonts/package/%s/CormorantGaramond_%s.ttf'; CG=K%('500Medium','500Medium'); CI=K%('500Medium_Italic','500Medium_Italic'); IN='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
IV=(244,238,226); GO=(240,206,140)
def my(lat): return math.degrees(math.log(math.tan(math.pi/4+math.radians(lat)/2)))
def st(x,a,b): t=min(max((x-a)/(b-a),0),1); return t*t*(3-2*t)
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
WIN=dict(A=(49.90,40.37,.63),P=(50.335,40.455,.17),B=(49.875,40.365,.25),sum=(49.655,40.590,.13),gan=(46.365,40.685,.14),nax=(45.412,39.215,.11),min=(47.045,40.785,.14),lan=(48.855,38.750,.10),sek=(47.170,41.198,.09),agd=(46.945,39.995,.11),fuz=(47.145,39.605,.09),sus=(46.752,39.765,.08),ags=(49.897,40.386,.06),sta=(49.907,40.425,.055))
@functools.lru_cache(10)
def img(n):
    a=cv2.imread(f'g/{n}.png')[...,::-1].astype(np.float32)/255
    if not n.startswith('az') and abs(a.shape[0]/a.shape[1]-16/9)>.01: a=cv2.resize(a,(a.shape[1],round(a.shape[1]*16/9)),interpolation=cv2.INTER_CUBIC)      # the tile server caps height at 2048
    if n[:3] in('B20','sek','lan','gan','sus'): l=(a@np.array([.3,.59,.11],np.float32))[...,None]; g=np.clip((a[...,1]-np.maximum(a[...,0],a[...,2]))*5,0,1)[...,None]; a=a+(l*np.array([.92,1.03,.80],np.float32)-a)*g*.62
    return a
def view(n,cx,cyl,w,win=None):                                  # camera centre lon / lat / width in degrees
    a=img(n); x,y,ww=win or WIN[n[:3] if n[:3] in WIN else n[0]]; h,wd=a.shape[:2]; s=wd/ww; k=W/(w*s); px=(cx-x)*s+wd/2; py=h/2-(my(cyl)-my(y))*s
    M=np.float32([[k,0,W/2-px*k],[0,k,H/2-py*k]]); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).clip(0,1)
def city(k,y,z,dx=0,dy=0): c=WIN[k[:3]]; return view(f'{k}{y}',c[0]+dx,c[1]+dy,c[2]/z,c)
AZ=(47.6103,44.0894,6.4678)
@functools.lru_cache(3)
def azi(n):
    m=cv2.GaussianBlur(cv2.imread('g/az_fill.png',0).astype(np.float32)/255,(0,0),5)[...,None]; return img(n)*(.16+.84*m)
def azv(n,cx,cyl,w):
    a=azi(n); h,wd=a.shape[:2]; s=wd/AZ[2]; k=W/(w*s); px=(cx-AZ[0])*s+wd/2; py=h/2-(my(cyl)-AZ[1])*s
    return cv2.warpAffine(a,np.float32([[k,0,W/2-px*k],[0,k,H/2-py*k]]),(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC,borderValue=(.01,.016,.028)).clip(0,1)
@functools.lru_cache(1)
def iss():
    a=np.asarray(Image.open('n/iss.jpg').convert('RGB'),np.float32)/255; a=np.clip((a-.035)/.80,0,1)**.86; g=cv2.GaussianBlur(a,(0,0),9); return np.clip(a+g*.45*np.array([1.1,.85,.6],np.float32)+np.array([.006,.011,.022],np.float32),0,1)
def issv(z,cx=1830,cy=1700): a=iss(); k=H/3712*z; return cv2.warpAffine(a,np.float32([[k,0,W/2-cx*k],[0,k,H*.5-cy*k]]),(W,H),flags=cv2.INTER_AREA,borderValue=(.01,.014,.022))
def zb(f,amt):                                                  # radial blur for the dives
    if amt<.01: return f
    o=f.copy()
    for i in range(1,6): k=1+amt*i/5; o+=cv2.warpAffine(f,np.float32([[k,0,W/2*(1-k)],[0,k,H/2*(1-k)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    return o/6
@functools.lru_cache(400)
def txt(t,f,s,col,tr=0,sh=.85):
    fo=ImageFont.truetype(f,s); ft=['lnum'] ; w=sum(fo.getlength(c,features=ft)+tr for c in t)-tr if tr else fo.getlength(t,features=ft); p=50; im=Image.new('L',(int(w)+2*p,int(s*1.5)+2*p)); d=ImageDraw.Draw(im); x=p; b=p+int(s*1.05)
    if tr:
        for c in t: d.text((x,b),c,font=fo,fill=255,anchor='ls',features=ft); x+=fo.getlength(c,features=ft)+tr
    else: d.text((x,b),t,font=fo,fill=255,anchor='ls',features=ft)
    a=np.asarray(im,np.float32)/255; S=np.asarray(im.filter(ImageFilter.GaussianBlur(15)),np.float32)/255; return a,np.clip(S*1.5,0,1)*sh,np.array(col,np.float32)/255,p,b
def put(fr,t,f,s,col,cx,base,al=1,tr=0,anchor='m',sc=1):
    if al<=.003: return
    a,S,c,p,b=txt(t,f,s,col,tr)
    if abs(sc-1)>.002: a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR); S=cv2.resize(S,(a.shape[1],a.shape[0])); p*=sc; b*=sc
    h,w=a.shape; x=int(round(cx-w/2 if anchor=='m' else cx-p)); y=int(round(base-b)); x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    a=a[y0-y:y1-y,x0-x:x1-x,None]*al; S=S[y0-y:y1-y,x0-x:x1-x,None]*al; r=fr[y0:y1,x0:x1]; r*=1-S*.75; r*=1-a; r+=a*c
LG=Image.open('src/logo.png').convert('RGBA'); LG=LG.crop(LG.getchannel('A').getbbox())
@functools.lru_cache(4)
def logo(w): return np.asarray(LG.resize((w,round(w*LG.height/LG.width)),Image.LANCZOS),np.float32)/255
def plogo(fr,w,y,al):
    l=logo(w); h=l.shape[0]; x=(W-w)//2; a=l[...,3:]*al; s=cv2.GaussianBlur(np.pad(l[...,3],20),(0,0),9)[...,None]*al*.5; fr[y-20:y+h+20,x-20:x+w+20]*=1-s; r=fr[y:y+h,x:x+w]; r*=1-a; r+=a*l[...,:3]
YY=np.linspace(0,1,H,dtype=np.float32)[:,None]; XX=np.linspace(-1,1,W,dtype=np.float32)[None]; VG=(1-.34*np.clip((XX**2*.55+(YY*2-1)**2*.6),0,1))[...,None]
def scrim(fr,a,b,k): m=np.clip((YY-a)/(b-a),0,1); fr*=(1-k*m*m*(3-2*m))[...,None]
RB=np.random.default_rng(12); BK=[(RB.random()*W,RB.random()*H,RB.uniform(14,46),RB.uniform(.3,1),RB.uniform(-9,9),RB.uniform(-22,-7),RB.random()*6) for _ in range(34)]
def bokeh(fr,t,al):                                            # soft garland lights, only where the film is about New Year
    if al<=.01: return
    q=np.zeros((H//4,W//4,3),np.float32)
    for x,y,r,i,vx,vy,ph in BK:
        X=(x+vx*t)%(W+100)-50; Y=(y+vy*t)%(H+100)-50; v=i*(.5+.5*math.sin(t*1.7+ph)); c=np.zeros(q.shape[:2],np.float32); cv2.circle(c,(int(X/4*16),int(Y/4*16)),int(r/4*16),1.0,-1,cv2.LINE_AA,4); q+=c[...,None]*v*np.array([1,.72,.36],np.float32)*.20
    fr+=cv2.resize(cv2.GaussianBlur(q,(0,0),1.6),(W,H),interpolation=cv2.INTER_LINEAR)*al
OY={'sum': '1987', 'gan': '1986', 'nax': '1987', 'min': '1987', 'lan': '1988', 'sek': '1987', 'agd': '1987', 'fuz': '1986', 'sus': '1987'}
YT=lambda y: 5.5+(y-1988)*.25
CITY=[('ags','Ağ şəhər',16,1),('sta','Olimpiya stadionu',17,1),('sum','Sumqayıt',18,1.5),('gan','Gəncə',19.5,1.5),('nax','Naxçıvan',21,1.5),('min','Mingəçevir',22.5,1.5),('lan','Lənkəran',24,1.5),('sek','Şəki',25.5,1.5)]
def year(fr,y,base=1560,p=0,col=IV,al=1,s=300): put(fr,str(y),CG,s,col,W/2,base,al,8,sc=1+.07*p)
def wipe(a,b,u):
    if u<=0: return a
    if u>=1: return b
    e=u*u*(3-2*u); x=int(W*e); f=a.copy(); f[:,:x]=b[:,:x]; g=np.exp(-((np.arange(W)-x)/16.)**2).astype(np.float32)[None,:,None]; return f+g*np.array([1,.8,.45],np.float32)*.9
def frame(t):
    wm=1.0
    if t<4:                                                     # midnight over Baku, from the Space Station
        d=st(t,3.3,4.0); f=issv(1.0+.045*t+1.1*d**2); f=zb(f,.5*d); bokeh(f,t,1-d); scrim(f,.58,.78,.72); o=1-st(t,3.25,3.6)
        put(f,'Azərbaycan',CG,172,IV,W/2,1450,o,sc=1+.01*t); put(f,'kosmosdan',CI,104,GO,W/2,1562,o); put(f,'38 YENİ İL',IN,40,IV,W/2,1660,o*st(t,.35,.8),18); f+=d**3*np.array([1,.86,.62],np.float32)*.9
    elif t<16:                                                  # one change of picture = one New Year
        u=st(t,4.0,15.6); w=.60*(.215/.60)**u; cx=49.90-.035*u; cy=40.37-.012*u
        if t<15: 
            q=max((t-5.5)/.25,0); y=min(1988+int(q),2026); fr_=q-int(q) if y<2026 else 1; f=view(f'A{y}',cx,cy,w)
            if y<2026 and fr_>.72 and t>5.5: n=view(f'A{y+1}',cx,cy,w); k=(fr_-.72)/.28; f=f*(1-k)+n*k
            p=max(0,1-fr_*2.2) if 5.5<t and y>1988 else 0
        else: y=2026; p=max(0,1-(t-15)*3); f=view('B2026',cx,cy,w); 
        h=st(t,14.75,15.0)
        if 14.75<t<15: f=f*(1-h)+view('B2026',cx,cy,w)*h
        f=zb(f,.35*(1-st(t,4,4.5))); f*=VG; f+=(1-st(t,4,4.45))*np.array([1,.86,.62],np.float32)*.9; f+=.10*p*np.array([1,.8,.5],np.float32)*f
        scrim(f,.62,.95,.72); year(f,y,1600,p,GO if y==2026 else IV); put(f,'BAKI',IN,40,IV,W/2,1290,st(t,4.3,4.8)*.95,20)
        put(f,'Hər zərbə bir Yeni ildir.',CI,70,GO,W/2,1705,st(t,5.6,6.1)*(1-st(t,9,9.5)))
    elif t<27:                                                  # the country, then and now
        k,nm,a,L=[c for c in CITY if c[2]<=t][-1]; r=(t-a)/L; wp=(t-a-L*.36)/.26; z=1.10+.12*r; dy=.004 if k=='lan' else 0; dx=-.005 if k=='lan' else 0
        o=city(k,1988,z,dx,dy); f=wipe(o,city(k,2026,z,dx,dy),wp) if wp>0 else o; f=zb(f,.22*(1-st(t-a,0,.16))); f*=VG; f*=1+.35*(1-st(t-a,0,.14)); scrim(f,.58,.95,.74)
        put(f,nm,CG,150 if len(nm)<12 else 116,IV,W/2,1500,1,sc=1+.05*(1-eo((t-a)*4))); now=wp>.5; put(f,'2026' if now else OY.get(k,'1988'),CG,104,GO if now else IV,W/2,1630,1,10,sc=1+.10*max(0,1-abs(wp-.5)*1.3) if wp>.5 else 1)
    elif t<32.5:                                                # Karabakh: the lights
        u=st(t,27.6,30.2); w=6.1*(2.15/6.1)**u; cx=47.62+(46.93-47.62)*u; cy=40.05+(39.50-40.05)*u; on=st(t,30.5,31.9); a=azv('az2019',cx,cy,w); f=a*(1-on)+azv('az2026',cx,cy,w)*on if on>0 else a
        l=azl(cx,cy,w); f+=l*np.array([.94,.80,.54],np.float32)*(.62*st(t,27.1,28)); f*=st(t,27,27.5); f*=1+.5*on*(1-st(t,31.2,32.4)); scrim(f,.60,.92,.55)
        put(f,'QARABAĞ VƏ ŞƏRQİ ZƏNGƏZUR',IN,32,IV,W/2,1330,st(t,28.6,29.1),9); year(f,2019 if t<30.5 else 2026,1600,max(0,1-(t-30.5)*2.5) if t>30.5 else 0,IV if t<30.5 else GO,st(t,27.5,28),250)
        put(f,'Gecələr demək olar qaranlıq idi.',CI,72,IV,W/2,1712,st(t,28.9,29.4)*(1-st(t,30.3,30.5))); put(f,'İşıqlar yanır.',CI,84,GO,W/2,1712,st(t,31.0,31.5))
    elif t<37:                                                  # Ağdam in three states, then Füzuli and Şuşa
        if t<35: 
            a=t-32.5; k=int(a/.834); k=min(k,2); z=1.12+.05*a; S_=['1988','2020','2026']; f=city('agd',S_[k] if k<2 else '2026b',z) if k<2 else view('agd2026b',WIN['agd'][0],WIN['agd'][1],WIN['agd'][2]/z,WIN['agd']); nm='Ağdam'; y=(OY['agd'],'2019','2026')[k]; b=a-k*.834
        else:
            a=t-35; k=int(a/1.0); c=('fuz','sus')[min(k,1)]; b0=a-k; o=city(c,2020,1.10+.1*b0); f=wipe(o,city(c,2026,1.10+.1*b0),(b0-.38)/.24); nm=('Füzuli','Şuşa')[min(k,1)]; y='2026' if b0>.5 else '2019'; b=b0 if b0<.5 else b0-.5
        f=f*VG*(1+.35*(1-st(b,0,.14))); scrim(f,.58,.95,.74); put(f,nm,CG,150,IV,W/2,1500); put(f,y,CG,104,GO if y=='2026' else IV,W/2,1630,1,10,sc=1+.08*max(0,1-b*4)); 
        if nm=='Ağdam' : put(f,'27 il boş qaldı.',CI,76,IV,W/2,1735,st(t,33.35,33.6)*(1-st(t,34.75,34.95)))
    elif t<43:                                                  # the sea
        q=min(max((t-38)/3.3,0),1)*30; y=1996+int(q); k=q-int(q); z=1.0+.50*st(t,37,43); cx,cy=50.335+.018*st(t,37,42),40.447-.014*st(t,37,42); g=lambda n: view(f'P{n}',cx,cy,.168/z); f=g(y)
        if y<2026: f=f*(1-k)+g(y+1)*k
        f*=VG; f*=st(t,37,37.35); scrim(f,.58,.95,.80); year(f,y,1600,0,IV if y<2026 else GO,st(t,37.2,37.5)*(1-st(t,41.3,41.5)),250); put(f,'PİRALLAHI',IN,36,IV,W/2,1352,st(t,37.3,37.8)*(1-st(t,41.3,41.5)),18)
        put(f,'Amma Xəzər geri çəkilir.',CI,82,IV,W/2,1720,st(t,37.6,38.1)*(1-st(t,39.6,39.8))); put(f,'30 ildə təxminən 2,5 metr.',CI,78,GO,W/2,1720,st(t,39.8,40.2)*(1-st(t,41.3,41.5)))
        if t>=41.5: n=3-int((t-41.5)/.5); b=(t-41.5)%.5; f*=.42-.10*(3-n); put(f,str(n),CG,620,IV,W/2,1130,1-st(b,.34,.5)*.9,sc=1.22-.22*eo(b*4))
    elif t<49:                                                  # midnight: 2027
        u=st(t,43,49); w=6.35-.35*u; cx,cy=47.62,40.05; f=azv('az2026',cx,cy,w); R=(t-43)*1500; xb=(49.87-cx)/w*W+W/2; yb=H/2-(my(40.4)-my(cy))/w*W; d=np.hypot((XX+1)/2*W-xb,YY*H-yb); on=np.clip((R-d)/260,0,1)[...,None]; f=f*(.10+.95*on)
        f+=(np.exp(-((d-R)/90)**2)*max(0,1-(t-43)/1.5)*.35)[...,None]*np.array([1,.75,.4],np.float32); f+=azl(cx,cy,w)*np.array([.94,.80,.54],np.float32)*.75*on; f+=(1-st(t,43,43.5))*np.array([1,.84,.55],np.float32)*.8; bokeh(f,t,st(t,43.3,44.5)); f*=1-.55*st(t,46.3,47); f*=1-st(t,48.5,49)
        put(f,'2027',CG,360,GO,W/2,560,1-st(t,46.2,46.6),10,sc=1.12-.12*eo((t-43)*2)); o=1-st(t,46.2,46.6); put(f,'Yeni iliniz mübarək,',CG,104,IV,W/2,1480,st(t,44.0,44.5)*o); put(f,'Azərbaycan.',CI,128,GO,W/2,1610,st(t,44.5,45.0)*o)
        o=1-st(t,48.5,49); put(f,'Bu il bir arzumuz var:',CI,80,IV,W/2,900,st(t,46.7,47.1)*o); put(f,'Xəzər qayıtsın.',CG,150,GO,W/2,1060,st(t,47.3,47.8)*o)
        wm=1-st(t,48.4,48.9)
    else:
        f=np.zeros((H,W,3),np.float32)+np.array([.008,.009,.012],np.float32); bokeh(f,t,.35*st(t,49.2,50)*(1-st(t,50.9,51.4))); o=st(t,49.1,49.7)*(1-st(t,51.1,51.45)); plogo(f,700,880,o); wm=0
        w=int(220*st(t,49.4,50.4)); f[1130:1133,W//2-w:W//2+w]=f[1130:1133,W//2-w:W//2+w]*(1-o)+o*np.array(GO)/255
    if wm>0: plogo(f,264,148,.9*wm)
    return (np.clip(f,0,1)*255+.5).astype(np.uint8)
@functools.lru_cache(1)
def _l(): return cv2.imread('g/az_line.png',0).astype(np.float32)/255
def azl(cx,cyl,w):
    a=_l(); h,wd=a.shape; s=wd/AZ[2]; k=W/(w*s); px=(cx-AZ[0])*s+wd/2; py=h/2-(my(cyl)-AZ[1])*s; return cv2.warpAffine(a,np.float32([[k,0,W/2-px*k],[0,k,H/2-py*k]]),(W,H),flags=cv2.INTER_LINEAR)[...,None]
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[float(x) for x in sys.argv[2].split(',')]; c=min(len(T),8); s=Image.new('RGB',(c*240,((len(T)-1)//c+1)*427))
        for i,t in enumerate(T): s.paste(Image.fromarray(frame(t)).resize((240,427),Image.LANCZOS),((i%c)*240,(i//c)*427))
        s.save(sys.argv[3],quality=92)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait(); print('done',sys.argv[1])
