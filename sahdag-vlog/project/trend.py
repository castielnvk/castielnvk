"""v4: fast, meme-clip-heavy cut. Reuses readers/graders/transitions from film.py. trend.py <chunk> <n> | list"""
import sys
from film import *
import film
from functools import lru_cache
SIZ.clear()
class K:
    def __init__(s,src,ss,dur,sub=None,x=None,sp=1.,z=(1.,1.06),c=(.5,.5),g='nat',time=None,fx=None,rev=False,snd=None,sd=.2,still=False):
        s.__dict__.update(src=src,ss=ss,dur=dur,sub=sub,x=x,sp=sp,z=z,c=c,g=g,time=time,fx=fx,rev=rev,snd=snd,sd=sd,still=still,meme=src.startswith('@'))
PU,ZO,UP,DI=('push',.4),('zoom',.4),('up',.4),('dis',.4); CUT=('cut',0)
# meme clip '@name'; snd=(file, start, peak dBFS)
T=[
 K('IMG_9212',11.9,2.7,'yeni ili sakit qarşılayacaqdım',CUT,z=(1.02,1.1),c=(.45,.5),g='party'),
 K('IMG_9212',14.55,2.5,'yep, that’s me',CUT,z=(1.1,1.2),c=(.42,.4),g='party',fx='freeze',still=True,sd=.7),
 K('IMG_9211',4.2,.36,None,CUT,2.5,g='party',fx='vhs',rev=True),K('IMG_8541',21.5,.36,None,CUT,2.5,g='party',fx='vhs',rev=True),
 K('IMG_9198',2,.36,None,CUT,2.5,fx='vhs',rev=True),K('IMG_9190',4,.5,None,CUT,2.5,fx='vhs',rev=True),
 K('dam_1051231768C03D5F15',1.2,2.9,None,('glow',.4),z=(1.05,1.14),g='cine',fx='title'),
 K('IMG_9171',4.6,1.5,None,DI,z=(1.06,1.1),g='cine'),
 K('IMG_9178',.2,1.9,'təmiz hava, sakitlik',DI,z=(1.04,1.14),c=(.5,.45),g='cine',still=True),
 K('@penguin_4',0,2.9,'şəhərdən qaçan mən',DI,snd=('penguin',0,-9)),
 K('IMG_9184',1.0,3.3,None,ZO,z=(1.,1.14),c=(.35,.52),g='bright',time='15:33',fx='xp'),
 K('@hamster_2',0,2.5,None,DI,snd=('hamster',0,-9)),
 K('IMG_9185',.15,2.3,'“beş dəqiqəyə hazırıq”',PU,z=(1.02,1.09),g='bright'),
 K('@bean_4',0,2.6,None,UP,3.7,snd=('later',0,-9)),
 K('@hours_0',0,1.9,None,CUT,snd=('eternity',0,-8)),
 K('IMG_9189',2.7,1.6,'qar gözləyirdim',PU,time='16:53'),
 K('IMG_9190',.9,1.9,'palçıq gəldi',UP,z=(1,1.1),c=(.5,.7)),
 K('@huhA',0,1.9,None,ZO,snd=('huh',0,-8)),
 K('IMG_9190',4.6,1.9,'əhvalımız yaxşı idi',PU,.8,z=(1,1.06),c=(.5,.3)),
 K('IMG_9190',8.4,1.8,'nisbətən',DI,.85,z=(1,1.07),c=(.5,.35)),
 K('dam_16591060BF955CEC96',4.4,2.0,'avtobus on dəqiqəyə gəlir',ZO,z=(1.04,1.12),g='horror'),
 K('@travolta_0',0,2.4,None,DI,snd=('whathell',0,-10)),
 K('IMG_9192',2.2,2.4,'təyyarə enəndə bizimkilər',PU,z=(1,1.09),c=(.45,.35),g='bright'),
 K('@clap_1',0,1.8,None,DI,snd=('applause',0,-13)),
 K('IMG_9193',2.85,1.7,'everything is fine',UP,z=(1,1.05),g='bright'),
 K('@fine_4',0,1.6,None,ZO,snd=('bowomp',0,-9)),
 K('IMG_9197',.0,1.5,None,('glow',.4),.9,z=(1.2,1.25),c=(.45,.1),time='19:03',snd=('wow',0,-10)),
 K('IMG_9198',1.1,2.0,None,ZO,.8,z=(1.12,1.28),c=(.5,.06),g='cine'),
 K('@peaky_0',.3,2.1,None,PU,snd=('aura',0,-8)),
 K('IMG_8541',10.0,3.1,'anam həkim olacağımı düşünürdü',ZO,z=(1.05,1.15),c=(.5,.4),g='party',time='22:48'),
 K('@cinema_3',0,2.0,None,DI,.75,snd=('boom',0,-5)),
 K('IMG_9210',7.3,2.15,None,DI,z=(1,1.1),c=(.55,.55),g='party',fx='leader'),
 K('IMG_9209',.45,2.3,None,('glow',.4),z=(1.1,1.18),c=(.5,.55),g='dark',fx='2027'),
 K('@happycat_2',0,2.1,None,ZO,snd=('happy',0,-8)),
 K('IMG_9208',2.9,2.4,'00:01, bütün nəsil zəng edir',PU,z=(1.2,1.25),c=(.75,.5),g='party'),
 K('@catphone_1',0,1.7,None,UP),
 K('IMG_9210',10.3,2.2,'2027-də hər şey dəyişəcək',ZO,.95,z=(1,1.08),c=(.3,.6),g='party'),
 K('@leopoint_0',0,1.8,None,PU),
 K('IMG_9212',23.0,2.8,'“yox, mən oynamıram”',ZO,z=(1,1.08),c=(.35,.5),g='party'),
 K('@oldman_2',.3,1.8,None,DI),
 K('IMG_9212',27.9,2.9,None,DI,z=(1.04,1.14),c=(.45,.45),g='party',fx='cats'),
 K('@pedro_2',0,1.8,None,ZO),
 K('IMG_9212',34.5,2.3,'i don’t know this man',PU,z=(1,1.16),c=(.85,.35),g='party'),
 K('@sideeye_3',.3,2.7,None,DI,1.5,snd=('bruh',0,-8)),
 K('IMG_9211',4.35,1.9,None,ZO,.8,z=(1,1.09),c=(.5,.4),g='party',snd=('rizz',0,-9)),
 K('IMG_9218',.45,2.3,'sosial batareya 1%',('dip',.6),.82,z=(1,1.06),g='dark',time='01:18',snd=('lowbat',0,-10),sd=.5),
 K('@tired_0',.2,2.7,None,DI),
 K('IMG_9215',.4,2.0,'yeni il',DI,z=(1.06,1.1),g='night',sd=.4),
 K('IMG_9227',.5,2.2,'yeni mən',DI,z=(1.1,1.18),c=(.5,.55),g='night',sd=.4),
 K('black',0,1.9,'sabahdan',('dis',.5),snd=('xpoff',0,-9),sd=.4),
]
t=0
for c in T:
    c.n=round(c.dur*FPS); c.xn=round(c.x[1]*FPS); c.f0=max(0,t-c.xn); c.t0=c.f0/FPS; t=c.f0+c.n
NF=t; TOTAL=NF/FPS
def pipe(p,pre,vf,w,h,n):
    q=subprocess.Popen(['ffmpeg','-v','quiet','-threads','2']+pre+['-i',p,'-filter_complex',vf,'-map','[o]','-frames:v',str(n+1),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=w*h*3); x=None
    for _ in range(n):
        r=q.stdout.read(w*h*3)
        if len(r)==w*h*3: x=np.frombuffer(r,np.uint8).reshape(h,w,3)
        assert x is not None,(p,pre); yield x
    q.stdout.close(); q.kill(); q.wait()
def dims(p): return tuple(map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]))
def memeclip(c,k,n):
    p=f'{B}/mc/{c.src[1:]}.mp4'; w,h=dims(p)
    if h/w>1.1: V='scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:.5,setsar=1[o]'
    else:       # square / wide: clip at 1180 px over its own blurred fill
        V='split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=14,eq=brightness=-.12,scale=1080:1920[bg];[b]scale=1080:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1080,unsharp=5:5:.5[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-40[o]'
        if w/h>1.5: V=V.replace('scale=1080:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1080','scale=-2:860:flags=lanczos,crop=1080:860')
    pre={'hours_0':'crop=iw:ih*.9:0:0,','hamster_2':'crop=iw:ih*.87:0:0,','leopoint_0':'eq=gamma=1.7:saturation=1.1,'}.get(c.src[1:],'')
    if c.src=='@hours_0': V=V.replace('scale=1080:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1080','scale=1080:-2:flags=lanczos').replace('scale=-2:860:flags=lanczos,crop=1080:860','scale=1080:-2:flags=lanczos')
    V=pre+V
    yield from pipe(p,['-stream_loop','-1']+(['-ss',str(c.ss)] if c.ss else []),f'[0:v]setpts=PTS/{c.sp},fps=30,trim=start_frame={k},setpts=PTS-STARTPTS,{V}',W,H,n)
def sticker(name,w,sp,k,n,thr):
    """white-background meme -> RGBA sprite frames"""
    p=f'{B}/mc/{name}.mp4'; a,b=dims(p); h=int(b*w/a)//2*2
    for f in pipe(p,['-stream_loop','-1'],f'[0:v]setpts=PTS/{sp},fps=30,trim=start_frame={k},setpts=PTS-STARTPTS,scale={w}:{h}:flags=lanczos[o]',w,h,n):
        m=(f.min(2)>thr).astype(np.uint8); m=cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT,value=1); ff=np.zeros((h+4,w+4),np.uint8); cv2.floodFill(m,ff,(0,0),2)
        al=((m[1:-1,1:-1]!=2)*255).astype(np.uint8); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(0,0),1); 
        P=14; f=cv2.copyMakeBorder(f,P,P,P,P,cv2.BORDER_REPLICATE); al=cv2.copyMakeBorder(al,P,P,P,P,cv2.BORDER_CONSTANT,value=0)
        ring=cv2.GaussianBlur(cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))),(0,0),1); q=al[...,None]/255.
        yield np.dstack([(f*q+255*(1-q)).astype(np.uint8),ring])
def sub(t):
    f=font('sub',60); L=[t]
    if f.getlength(t)>900:
        ws=t.split(' '); j=min(range(1,len(ws)),key=lambda i:abs(f.getlength(' '.join(ws[:i]))-f.getlength(' '.join(ws[i:])))); L=[' '.join(ws[:j]),' '.join(ws[j:])]
    return text('\n'.join(L),'sub',60,'white',stroke=3,scol=(0,0,0,150),lh=1.25)
def win(hot=False):
    w,h=760,300; im=Image.new('RGBA',(w,h),'#ECE9D8'); d=ImageDraw.Draw(im)
    for i in range(56): d.line((0,i,w,i),fill=(int(10+i*.5),int(80+i*.9),int(225-i*.5)))
    d.rectangle((0,0,w-1,h-1),outline='#0A3FC2',width=5); d.text((20,28),'yuxu.exe',font=font('sub',30),fill='white',anchor='lm')
    d.rounded_rectangle((w-54,8,w-12,48),6,fill='#E0462B',outline='white',width=2); d.text((w-33,28),'×',font=font('interx',34),fill='white',anchor='mm')
    d.ellipse((40,92,120,172),fill='#E0362B',outline='white',width=4); d.line((62,114,98,150),fill='white',width=10); d.line((98,114,62,150),fill='white',width=10)
    d.text((152,132),'Yuxu tapılmadı',font=font('sub',42),fill='#111',anchor='lm'); d.rounded_rectangle((260,215,500,272),8,fill='#F7F6F0',outline='#0A3FC2',width=2); d.text((380,243),'Yenidən',font=font('sub',30),fill='#111',anchor='mm'); return np.array(im)
WIN=win(); XP=[(540,1480,1.0)]+[(500+i*26,1400-i*92,1.75+i*.13) for i in range(7)]
def circle(fr,t):
    u=eo((t-.55)/.3)
    if t>=.55: o=fr.copy(); cv2.ellipse(o,(408,795),(180,225),-8,-90,-90+int(375*u),(255,255,255),10,cv2.LINE_AA); return o
    return fr
VF=[i for i,c in enumerate(T) if c.fx=='vhs']; V0=T[VF[0]].t0; V1=T[VF[-1]].t0+T[VF[-1]].dur-.4
def vhs(fr,f):
    rng=np.random.default_rng(f); fr=np.stack([np.roll(fr[...,0],9,1),fr[...,1],np.roll(fr[...,2],-9,1)],2)
    for _ in range(6):
        y=int(rng.integers(0,H-90)); h=int(rng.integers(8,80)); fr[y:y+h]=np.roll(fr[y:y+h],int(rng.integers(-160,160)),1)
    fr[::4]=(fr[::4]*.7).astype(np.uint8); return fr
for i,c in enumerate(T):
    c.nx=T[i+1].x[1] if i+1<len(T) else 0
    c.subs=sub(c.sub) if c.sub else None; c.ts=text(c.time,'sub',150,'white',tr=-3) if c.time else None
def over(fr,c,t,f):
    end=c.dur-c.nx
    if c.fx=='xp':
        for x,y,a in XP:
            if t>=a: blit(fr,WIN,x,y,max(.01,back((t-a)/.12)),0,1 if t<end else max(0,1-(t-end)/c.nx))
    if c.fx=='vhs' and f/FPS<V1:
        m=int(1445-eo((f/FPS-V0)/(V1-V0-.1))*(1445-648)); blit(fr,text(f'{m//60%24:02d}:{m%60:02d}','mono',200,'white',tr=-4),540,960)
    if c.fx=='title': blit(fr,TITLE,540,900,1+.02*t,0,fio(t,.3,end+.1,.35))
    if c.fx=='2027': blit(fr,Y27,540,520,1+.02*t,0,fio(t,.15,end+.1,.3))
    if c.ts is not None: blit(fr,c.ts,540,330,1,0,fio(t,c.x[1]*.5,min(end+.05,1.9),.25))
    if c.subs is not None:
        a=fio(t,c.sd,end+.08,.2)
        if a>0: blit(fr,c.subs,540,(960 if c.src=='black' else 1540 if c.meme and dims(f'{B}/mc/{c.src[1:]}.mp4')[1]<1.1*dims(f'{B}/mc/{c.src[1:]}.mp4')[0] else 1480),.94+.06*eo((t-c.sd)/.25),0,a)
    return fr
def source(c,k,n):
    if c.rev:
        fs=[x for x in pipe(f'{B}/sdr/{c.src}.mp4',['-ss',str(c.ss),'-t',str(c.dur*c.sp+.1)],f'[0:v]setpts=(PTS-STARTPTS)/{c.sp},fps=30[o]',W,H,c.n)][::-1]; yield from fs[k:k+n]; return
    yield from read(c.src,c.ss,c.sp,k,n,c.still)
def clip_frames(c,k,n):
    ca=(sticker('toothless_1',640,1.25,k,n,225),sticker('happycat_1',560,1.2,k,n,232)) if c.fx=='cats' else None
    for j,fr in enumerate(memeclip(c,k,n) if c.meme else source(c,k,n),k):
        u=j/max(1,c.n-1); z=c.z[0]+(c.z[1]-c.z[0])*u
        if c.src=='black': yield fr.copy(); continue
        if c.meme: yield zoom(fr,z).copy(); continue
        fr=zoom(grade(fr,c.g),z,*c.c)
        if c.fx=='leader': fr=leader(fr,j/FPS)
        if c.fx=='freeze':
            y=cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); fr=circle(cv2.addWeighted(y,.92,fr,.08,-10),j/FPS)
        if c.fx=='vhs': fr=vhs(fr,c.f0+j)
        if ca:
            a=smooth((j/FPS-.35)/.35); s1,s2=next(ca[0]),next(ca[1]); fr=fr.copy(); blit(fr,s1,270,1520+(1-a)*700,1); blit(fr,s2,820,1540+(1-a)*700,1)
        yield fr.copy()
def tr(a,b,kind,u):
    if kind=='up':
        e=smooth(u); d=int(round(e*H)); o=np.empty_like(a); o[:H-d]=a[d:]; o[H-d:]=b[:d]; return hblur(o,math.sin(math.pi*u)*190,0)
    return trans(a,b,kind,u)
def render(f0,f1):
    its={}
    for f in range(f0,f1):
        act=[(i,c) for i,c in enumerate(T) if c.f0<=f<c.f0+c.n]; assert 1<=len(act)<=2,(f,[i for i,_ in act])
        for i,c in act:
            if i not in its: its[i]=clip_frames(c,f-c.f0,c.n-(f-c.f0))
        for i in [i for i in its if i not in [a[0] for a in act]]: its.pop(i).close()
        fs=[next(its[i]) for i,_ in act]; o=fs[0]
        if len(fs)==2: c=act[1][1]; o=tr(fs[0],fs[1],c.x[0],(f-c.f0+1)/(c.xn+1))
        for _,c in act: o=over(o,c,(f-c.f0)/FPS,f)
        yield o
if __name__=='__main__':
    if sys.argv[1]=='list':
        for c in T: print(f'{c.t0:6.2f} {c.dur:.1f} {c.src[:12]} {c.sub or ""}')
        print('TOTAL',TOTAL)
    else:
        k,n=int(sys.argv[1]),int(sys.argv[2]); a,b=NF*k//n,NF*(k+1)//n; os.makedirs(f'{B}/v4',exist_ok=True)
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','16','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{B}/v4/{k:02d}.mp4'],stdin=subprocess.PIPE); m=0
        for fr in render(a,b): p.stdin.write(fr.tobytes()); m+=1
        p.stdin.close(); assert p.wait()==0; print(k,m,b-a,flush=True)
