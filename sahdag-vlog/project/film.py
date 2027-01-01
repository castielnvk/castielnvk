"""v3 timeline: deadpan, one type system, eased transitions, silent-film cutaways. film.py <chunk> <n> | list"""
import sys
from engine import *
OLD={'north','sherlock','camera'}
F['sub']='Inter_600SemiBold'
IV='#F6F1E6'; GOLD='#E9C987'
class C:
    """clip: src, in, dur(s, incl. outgoing overlap), sub, x=(kind, seconds) transition INTO it"""
    def __init__(s,src,ss,dur,sub=None,x=('dis',.45),sp=1.,z=(1.,1.05),c=(.5,.5),g='nat',mode='fill',cx=.5,chap=None,sd=.5,fx=None,tag=None):
        s.__dict__.update(src=src,ss=ss,dur=dur,sub=sub,x=x,sp=sp,z=z,c=c,g=g,mode=mode,cx=cx,chap=chap,sd=sd,fx=fx,tag=tag)
D=.5; P=('push',.5); Z=('zoom',.5)
T=[
 C('IMG_9212',11.9,3.3,'Mən yeni ili sakit qarşılamaq istəyirdim.',('cut',0),z=(1.02,1.1),c=(.45,.5),g='party',sd=.35),
 C('dam_1051231768C03D5F15',1.2,3.8,None,('dis',.9),z=(1.05,1.14),g='cine',fx='title'),
 C('IMG_9171',4.6,2.3,'Sakitlik.',('dis',.7),z=(1.06,1.1),g='cine'),
 C('IMG_9178',.2,2.6,'Təmiz hava. Hüzur.',('dis',.7),z=(1.04,1.13),c=(.5,.45),g='cine',mode='still'),
 C('IMG_9184',1.0,4.9,'Dincəlmək planı uğurla davam edir.',('dip',.8),z=(1.,1.14),c=(.35,.52),g='bright',chap=('I','İstirahət'),sd=1.5),
 C('north',150.3,3.3,'Bədənim buradadır. Ruhum yox.',('dis',.6),z=(1.0,1.08),cx=.5),
 C('IMG_9185',.15,3.1,'“Beş dəqiqəyə hazırıq.”',('dis',.6),z=(1.02,1.09),g='bright',chap=('II','Hazırlıq'),sd=.7),
 C('camera',550.7,2.1,'Bir saat sonra.',('dis',.6),z=(1.,1.04),cx=.46),
 C('camera',554.2,2.2,'İki saat sonra.',('dis',.7),z=(1.04,1.1),cx=.46),
 C('IMG_9189',2.7,1.6,'Qar nağılı gözləyirdim.',P,z=(1,1.05),chap=('III','Təbiət'),sd=.2),
 C('IMG_9190',.9,2.4,'Palçıq gəldi.',('dis',.45),.85,z=(1,1.1),c=(.5,.7),sd=.6),
 C('north',263.9,2.9,None,('dis',.5),1.05,z=(1.,1.05),mode='wide',cx=.56),
 C('IMG_9190',4.6,2.3,'Moralımız yüksək idi.',P,.8,z=(1,1.06),c=(.5,.3),sd=.3),
 C('IMG_9190',8.4,2.2,'Nisbətən.',('dis',.5),.85,z=(1,1.07),c=(.5,.35),sd=.6),
 C('dam_16591060BF955CEC96',4.4,3.0,'Avtobus on dəqiqəyə gəlməli idi.',('dip',.7),z=(1.04,1.12),g='horror',chap=('IV','Avtobus'),sd=.8),
 C('north',356.0,4.1,'Gözlədik.',('dis',.6),1.,z=(1,1.06),mode='wide',cx=.52,sd=1.7),
 C('IMG_9192',2.2,3.1,'Gəldi. Təyyarə enibmiş kimi alqışladıq.',('dis',.5),z=(1,1.09),c=(.45,.35),g='bright',sd=.3),
 C('IMG_9193',2.75,1.9,'Everything is fine.',P,z=(1,1.05),g='bright',sd=.5),
 C('IMG_9197',.0,1.5,None,Z,.9,z=(1.2,1.25),c=(.45,.1),chap=('V','Çevrilmə')),
 C('IMG_9198',1.1,3.0,'Həmin adamlar. Həmin gün.',('dis',.45),.8,z=(1.12,1.26),c=(.5,.06),g='cine',sd=.5),
 C('IMG_8541',10.0,6.6,'Anam həkim olacağıma inanırdı.',Z,z=(1.0,1.0),g='party',fx='theatre',chap=('VI','Səhnə'),sd=.5),
 C('IMG_9210',7.3,2.1,None,('dis',.6),z=(1,1.1),c=(.55,.55),g='party',fx='leader'),
 C('IMG_9209',.45,2.6,'Yeni iliniz mübarək.',('glow',.5),z=(1.1,1.18),c=(.5,.55),g='dark',fx='2027',sd=.7),
 C('camera',199.2,1.9,None,('dis',.5),1.,z=(1.03,1.1),mode='wide'),
 C('IMG_9208',2.9,3.0,'Bütün nəsil eyni anda zəng etdi.',P,z=(1.2,1.25),c=(.75,.5),g='party',sd=.4),
 C('IMG_9210',10.3,2.6,'2027-də hər şey dəyişəcək. Bazar ertəsindən.',('dis',.5),.95,z=(1,1.08),c=(.3,.6),g='party',sd=.35),
 C('IMG_9212',23.0,3.2,'“Yox, mən oynamıram.”',Z,1.,z=(1,1.08),c=(.35,.5),g='party',chap=('VII','Rəqs'),sd=.5),
 C('north',913.35,1.5,None,('dis',.35),.9,z=(1,1.05),cx=.5),
 C('IMG_9212',27.9,2.4,None,('dis',.35),1.,z=(1.08,1.18),c=(.45,.45),g='party'),
 C('north',575.2,2.3,None,('dis',.4),1.,z=(1,1.06),cx=.57),
 C('IMG_9212',34.5,2.4,'I don’t know this man.',('dis',.4),1.,z=(1,1.16),c=(.85,.35),g='party',sd=.5),
 C('IMG_9211',4.35,2.3,'Peşman deyiləm.',('dis',.5),.8,z=(1,1.09),c=(.5,.4),g='party',sd=.5),
 C('IMG_9218',.45,2.6,'Sosial batareya: 1%.',('dip',.9),.82,z=(1,1.06),g='dark',chap=('VIII','Qayıdış'),sd=.9),
 C('IMG_9215',.4,2.9,'Yeni il.',('dis',.8),z=(1.06,1.1),g='night',sd=.8),
 C('IMG_9227',.5,3.1,'Yeni mən.',('dis',.9),z=(1.1,1.18),c=(.5,.55),g='night',sd=.9),
 C('sherlock',1150.5,3.0,'Sabahdan.',('dis',.7),1.,z=(1.,1.07),mode='fill',cx=.57,sd=.8),
 C('black',0,2.0,None,('dis',.7),fx='son'),
]
t=0
for i,c in enumerate(T):
    c.n=round(c.dur*FPS); c.xn=round(c.x[1]*FPS); c.f0=max(0,t-c.xn); t=c.f0+c.n
NF=t; TOTAL=NF/FPS
SIZ={'north':(962,720),'sherlock':(1424,1072),'camera':(1440,1072)}
def read(src,ss,sp,k,n,still=False):
    """decode n output frames from local frame k"""
    w,h=SIZ.get(src,(W,H)); p=f'{B}/old/{src}.mp4' if src in OLD else f'{B}/sdr/{src}.mp4'
    if src=='black':
        for _ in range(n): yield np.zeros((H,W,3),np.uint8)
        return
    vf=f'setpts=(PTS-STARTPTS)/{sp},fps={FPS}'+(',hqdn3d=1:1:3:3' if src in OLD else '')
    q=subprocess.Popen(['ffmpeg','-v','quiet','-threads','2','-ss',f'{ss+(0 if still else k*sp/FPS)}','-i',p]+([] if still else ['-vf',vf])+['-frames:v','1' if still else str(n+2),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=w*h*3)
    x=None
    for _ in range(n):
        r=q.stdout.read(w*h*3)
        if len(r)==w*h*3: x=np.frombuffer(r,np.uint8).reshape(h,w,3)
        assert x is not None,(src,ss)
        yield x
    q.stdout.close(); q.kill(); q.wait()
SE=lambda u:u*u*(3-2*u)
def smooth(u): u=min(1,max(0,u)); return u*u*u*(u*(6*u-15)+10)
OLUT=(np.linspace(0,1,256)[:,None]**.92*np.array([1.0,.975,.93])*255).astype(np.uint8).reshape(1,256,3)
def old(fr,c,z):
    h,w=fr.shape[:2]
    s=(H/h if c.mode=='fill' else 1180/h)*z
    M=np.float32([[s,0,W/2-c.cx*w*s],[0,s,H/2-(.5*h*s)-(0 if c.mode=='fill' else 60)]])
    o=cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_CUBIC); o=cv2.LUT(o,OLUT)
    if c.mode=='wide':
        o[:310]=0; o[1490:]=0
    return (o*VIG).astype(np.uint8)
SCR=(411,138,980,564)
def rrect(w,h,r):
    m=np.zeros((h,w),np.uint8); cv2.rectangle(m,(r,0),(w-r,h),255,-1); cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for a,b in((r,r),(w-r,r),(r,h-r),(w-r,h-r)): cv2.circle(m,(a,b),r,255,-1,cv2.LINE_AA)
    return cv2.GaussianBlur(m,(0,0),1.5).astype(np.float32)[...,None]/255
def theatre(src,th,u):
    """the full-frame shot shrinks into the cinema screen; u 0..1"""
    S=1.3; x0,y0,x1,y1=SCR; fw,fh=(x1-x0)*S,(y1-y0)*S; cx1,cy1=W/2,640
    w=W*(fw/W)**u; h=H*(fh/H)**u; cx=W/2; cy=H/2+(cy1-H/2)*u
    s=S*w/fw*(1 if u>=1 else max(1,h/(fh*w/fw))); scx,scy=(x0+x1)/2,(y0+y1)/2
    o=cv2.warpAffine(th,np.float32([[s,0,cx-scx*s],[0,s,cy-scy*s]]),(W,H),flags=cv2.INTER_CUBIC); o=cv2.LUT(o,OLUT)
    ar=w/h; cw,ch=(W,W/ar) if ar>W/H else (H*ar,H); top=min(max(0,760-ch/2),H-ch)*1.0
    top=(H-ch)/2*(1-u)+min(560,H-ch)*u; W2,H2=int(round(w)),int(round(h))
    M=np.float32([[W2/cw,0,-(W-cw)/2*W2/cw],[0,H2/ch,-top*H2/ch]]); q=cv2.warpAffine(src,M,(W2,H2),flags=cv2.INTER_AREA)
    X,Y=int(round(cx-w/2)),int(round(cy-h/2)); a,b=max(0,X),max(0,Y); e,f=min(W,X+W2),min(H,Y+H2)
    m=rrect(W2,H2,max(2,int(26*u)))[b-Y:f-Y,a-X:e-X] if u>0 else 1.
    o[b:f,a:e]=(o[b:f,a:e]*(1-m)+q[b-Y:f-Y,a-X:e-X]*m).astype(np.uint8)
    return o
GW=cv2.GaussianBlur(np.pad(np.ones((700,760),np.float32),0),(0,0),1)
def sub(t):
    f=font('sub',58); L=[t]
    if f.getlength(t)>880:
        ws=t.split(' '); k=min(range(1,len(ws)),key=lambda i:abs(f.getlength(' '.join(ws[:i]))-f.getlength(' '.join(ws[i:])))); L=[' '.join(ws[:k]),' '.join(ws[k:])]
    return text('\n'.join(L),'sub',58,IV,lh=1.3)
SC=np.ones((H,1,1),np.float32); SC[1250:1700,0,0]=1-.42*np.sin(np.linspace(0,np.pi,450))**1.5
TITLE=text('ŞAHDAĞ','play',190,IV,tr=16); T2=text('on üç saat əvvəl','playi',58,IV); SON=text('Son','playi',150,IV); Y27=text('2027','play',290,GOLD,tr=8)
def fio(t,a,b,d=.35): return smooth((t-a)/d)*smooth((b-t)/d)
def over(fr,c,t):
    """overlays in clip-local seconds (drawn after transitions, so type never smears)"""
    end=c.dur-c.nx; sy=1590 if c.mode=='wide' else 1500
    if c.sub:
        a=fio(t,c.sd,2.7 if c.fx=='theatre' else end+.05,.28)
        if a>0:
            fr=(fr*(1-(1-SC)*a)).astype(np.uint8); blit(fr,c.subs,540,sy+(1-smooth((t-c.sd)/.4))*10,1,0,a)
    if c.chap:
        a=fio(t,c.x[1]*.5+.05,min(end+.05,2.9),.35)
        if a>0: blit(fr,c.ch1,540,262,1,0,a); blit(fr,c.ch2,540,345,1,0,a)
    if c.fx=='title':
        blit(fr,TITLE,540,880,1+.012*t,0,fio(t,.9,end,.6)); blit(fr,T2,540,1030,1,0,fio(t,1.5,end,.5))
    if c.fx=='2027': blit(fr,Y27,540,520,1+.015*t,0,fio(t,.25,end+.1,.45))
    if c.fx=='son': blit(fr,SON,540,940,1+.01*t,0,fio(t,.5,1.95,.4))
    if c.fx=='theatre': 
        a=fio(t,4.1,end+.05,.35)
        if a>0: blit(fr,c.cin,540,1660,1,0,a)
    return fr
for i,c in enumerate(T):
    c.nx=T[i+1].x[1] if i+1<len(T) else 0
    if c.sub: c.subs=sub(c.sub)
    if c.chap: c.ch1=text(c.chap[0],'play',46,GOLD,tr=4); c.ch2=text(c.chap[1],'playi',78,IV)
    if c.fx=='theatre': c.cin=sub('“Absolute cinema.”')
def leader(fr,t):
    k=min(2,int(t/.62)); u=(t-k*.62)/.62; d=cv2.GaussianBlur(cv2.resize(fr,(270,480)),(0,0),5); g=cv2.cvtColor(cv2.cvtColor(cv2.resize(d,(W,H)),cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB)
    a=smooth(t/.35); fr=cv2.addWeighted(fr,1-a*.9,cv2.LUT((g*.75).astype(np.uint8),OLUT),a*.9,0)
    o=fr.copy(); cv2.ellipse(o,(540,930),(1300,1300),-90,0,360*u,(20,18,16),-1,cv2.LINE_AA); fr=cv2.addWeighted(o,.38*a,fr,1-.38*a,0)
    o=fr.copy(); col=(246,241,230)
    for r in (330,380): cv2.circle(o,(540,930),r,col,5,cv2.LINE_AA)
    cv2.line(o,(0,930),(W,930),col,3); cv2.line(o,(540,0),(540,H),col,3); fr=cv2.addWeighted(o,.7*a,fr,1-.7*a,0)
    return blit(fr,NUM[k],540,930,1,0,a)
NUM=[text(n,'play',430,IV) for n in '321']
def clip_frames(c,k,n):
    th=read('sherlock',1139.5,1,max(0,k),n) if c.fx=='theatre' else None
    for j,fr in enumerate(read(c.src,c.ss,c.sp,k,n,c.mode=='still'),k):
        u=j/max(1,c.n-1); z=c.z[0]+(c.z[1]-c.z[0])*u
        if c.src=='black': yield fr.copy(); continue
        if c.src in OLD: yield old(fr,c,z); continue
        fr=grade(fr,c.g,c.fx!='theatre')
        if c.fx=='theatre':
            v=next(th); q=smooth((j/FPS-2.5)/1.5); yield theatre(fr,v,q) if q>0 else (fr*VIG).astype(np.uint8); continue
        fr=zoom(fr,z,*c.c)
        if c.fx=='leader': fr=leader(fr,j/FPS)
        yield fr
def hblur(fr,k,ax=1):
    k=int(k)|1; return fr if k<4 else cv2.blur(fr,(k,1) if ax else (1,k))
def trans(a,b,kind,u):
    e=smooth(u)
    if kind=='dis': return cv2.addWeighted(a,1-e,b,e,0)
    if kind=='dip': return (a*(1-smooth(u*2))).astype(np.uint8) if u<.5 else (b*smooth(u*2-1)).astype(np.uint8)
    if kind=='glow':
        x=a.astype(np.float32)*(1-e)+b.astype(np.float32)*e; g=cv2.GaussianBlur(cv2.resize(x,(270,480)),(0,0),14); return (x+cv2.resize(g,(W,H))*1.1*math.sin(math.pi*u)).clip(0,255).astype(np.uint8)
    v=math.sin(math.pi*u)
    if kind=='push':
        d=int(round(e*W)); o=np.empty_like(a); o[:,:W-d]=a[:,d:]; o[:,W-d:]=b[:,:d]; return hblur(o,v*150)
    if kind=='zoom':
        x=zoom(a,1+.55*e); y=zoom(b,1+.35*(1-e)); w=smooth((u-.25)/.5); o=cv2.addWeighted(x,1-w,y,w,0)
        for s in (1.03,1.06): o=cv2.addWeighted(o,.66,zoom(o,1+(s-1)*v),.34,0)
        return o
def render(f0,f1):
    its={}
    for f in range(f0,f1):
        act=[(i,c) for i,c in enumerate(T) if c.f0<=f<c.f0+c.n]
        for i,c in act:
            if i not in its: its[i]=clip_frames(c,f-c.f0,c.n-(f-c.f0))
        for i in [i for i in its if i not in [a[0] for a in act]]: its.pop(i).close()
        fs=[next(its[i]) for i,_ in act]; assert len(fs)<=2,(f,[i for i,_ in act])
        o=fs[0].copy()
        if len(fs)==2: c=act[1][1]; o=trans(fs[0],fs[1],c.x[0],(f-c.f0+1)/(c.xn+1))
        for _,c in act: o=over(o,c,(f-c.f0)/FPS)
        yield o
if __name__=='__main__':
    if sys.argv[1]=='list':
        for c in T: print(f'{c.f0/FPS:6.2f} {c.dur:.1f} {c.src[:9]} {c.sub}')
        print('TOTAL',TOTAL)
    else:
        k,n=int(sys.argv[1]),int(sys.argv[2]); a,b=NF*k//n,NF*(k+1)//n
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','16','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{B}/v3/{k:02d}.mp4'],stdin=subprocess.PIPE)
        m=0
        for fr in render(a,b): p.stdin.write(fr.tobytes()); m+=1
        p.stdin.close(); assert p.wait()==0; print(k,m,b-a,flush=True)
