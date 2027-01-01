"""v4 sound: clip audio + meme sounds (beds duck under them) on the picture's own crossfades"""
from trend import *
import glob
SR=48000; N=int(TOTAL*SR); db=lambda x:10**(x/20); rms=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-6)
bed=np.zeros((N,2),np.float32); nt=bed.copy(); me=bed.copy()
def rd(p,ss,d,af=None):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',(af+',' if af else '')+f'atrim=start={ss}:duration={d},asetpts=PTS-STARTPTS','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def put(A,a,t,fi,fo):
    i=int(t*SR); a=a[:N-i]; n=len(a); p,q=min(n,int(fi*SR)),min(n,int(fo*SR))
    if p: a[:p]*=np.sin(np.linspace(0,np.pi/2,p))[:,None]
    if q: a[-q:]*=np.cos(np.linspace(0,np.pi/2,q))[:,None]
    A[i:i+n]+=a
NAT={'IMG_9212':(-15,40,12),'IMG_8541':(-15,40,12),'IMG_9210':(-16,60,12),'IMG_9209':(-15,40,8),'IMG_9208':(-16,60,12),'IMG_9211':(-20,80,8),'IMG_9190':(-20,110,16),'IMG_9189':(-28,110,16),
 'IMG_9197':(-22,100,14),'IMG_9198':(-19,100,14),'IMG_9184':(-31,100,12),'IMG_9185':(-27,120,14),'dam_16591060BF955CEC96':(-25,100,12),'IMG_9192':(-21,130,14),'IMG_9193':(-22,130,14),
 'IMG_9171':(-30,130,12),'dam_1051231768C03D5F15':(-30,130,12),'IMG_9218':(-25,130,12),'IMG_9215':(-34,100,14),'IMG_9227':(-30,130,12)}
def nat(src,ss,t0,d,sp,fi,fo):
    tg,hp,mx=NAT[src]; sp=sp if sp>=.8 else 1; a=rd(f'{B}/wav/{src}.wav',ss,d*sp+.02,f'highpass=f={hp}')
    if sp!=1: a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'atempo={sp}','-f','f32le','-'],input=a.tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    put(nt,np.tanh(a*db(min(mx,tg-rms(a)))/.9)*.9,t0,fi,fo)
ix={}
for i,c in enumerate(T): ix.setdefault(c.src,[]).append(i)
dn=ix['IMG_9212'][2:]; a,b=T[dn[0]],T[dn[-1]]
for i,c in enumerate(T):
    if c.src in NAT and not c.still and not c.rev and i not in dn: nat(c.src,c.ss,c.t0,c.dur,c.sp,max(.02,c.x[1]),max(.03,c.nx))
nat('IMG_9212',23.0,a.t0,b.t0+b.dur-a.t0,1,a.x[1],b.nx)          # real song runs unbroken under the dancing memes
p=T[ix['IMG_9210'][0]]                                            # party room tone under the midnight memes
for k in ('@happycat_2','@catphone_1','@leopoint_0'):
    c=T[ix[k][0]]; NAT['IMG_9210']=(-25 if k=='@happycat_2' else -19,60,8); nat('IMG_9210',{'@happycat_2':0,'@catphone_1':5,'@leopoint_0':12.4}[k],c.t0,c.dur,1,c.x[1],c.nx)
c=T[ix['@sideeye_3'][0]]; x=rd(f'{B}/wav/IMG_9212.wav',36.8,c.dur,'highpass=f=50,lowpass=f=380,lowpass=f=380'); put(nt,x*db(-21-rms(x)),c.t0,c.x[1],c.nx)   # same song, heard through the car window
def S(f,t,d,peak,fo=.3,fi=.005,ss=None,A=None):
    g=glob.glob(f'{B}/ms/{f}.mp3') or glob.glob(f'{B}/sfx/{f}.flac')+glob.glob(f'{B}/sfx/{f}.wav')+glob.glob(f'{B}/mc/{f}.mp4'); x=rd(g[0],ss or 0,d+1.5); assert len(x),f
    if ss is None: x=x[max(0,int(np.argmax(np.abs(x).max(1)>.05*np.abs(x).max()))-200):]
    x=x[:int(d*SR)]; assert np.abs(x).max()>.001,f; x*=db(peak)/np.abs(x).max(); x*=min(1,db(-15-rms(x))); put(me if A is None else A,x,t,fi,fo)
for c in T:
    if c.snd:
        f,_,pk=c.snd
        if f=='huh': S('huh',c.t0+.55,c.dur-.45,pk,.2); continue   # mouth opens at .55 s
        tail={'penguin':.5,'boom':0,'aura':.3}.get(f,.15); S(f,c.t0+c.x[1]*.4,c.dur-c.x[1]*.4+tail,pk,.35)
fz=T[1]; S('scratch1',fz.t0,1.2,-6); S('boom',fz.t0+.6,1.3,-7); v=T[VF[0]]; S('rewind',v.t0,V1-v.t0+.4,-10)
xp=T[ix['IMG_9184'][0]]
for x,y,q in XP: S('xperr',xp.t0+q,.5,-12 if q>1.1 else -9,.1)
for c in T:
    if c.x[0] in('push','up'): S('whoosh5',c.t0,.5,-17,.15)
    if c.x[0]=='zoom': S('whoosh3',c.t0,.6,-18,.2)
ld=T[ix['IMG_9210'][0]]
for k in range(3): S('boom',ld.t0+k*.62+.05,.55,-11,.2)
fw=T[ix['IMG_9209'][0]]; S('fireworks',fw.t0,3.4,-11,1.)
def M(f,ss,t0,t1,lev,fi,fo): x=rd(f'{B}/music/{f}.mp3',ss,t1-t0); assert len(x)>.97*(t1-t0)*SR,f; x*=db(lev-rms(x)); put(bed,x,t0,fi,fo)
t=lambda s,k=0:T[ix[s][k]].t0
M('Gymnopedie_No_2',33,t('dam_1051231768C03D5F15'),t('@penguin_4')+.4,-19,.5,.5)
M('Funk_Game_Loop',0,t('IMG_9185'),t('IMG_9197')+.4,-22,.3,.5)
M('Just_Nasty',0,t('IMG_9197')+.1,t('@peaky_0')+.4,-21,.3,.4)
M('Gymnopedie_No_2',33,t('@tired_0'),t('black')+.5,-19,.6,.5)
e=np.abs(me).max(1); w=int(.05*SR); e=e[:len(e)//w*w].reshape(-1,w).max(1); e=np.convolve(np.pad(e,4,'edge'),np.ones(9)/9,'valid'); d=1-.62*np.clip((e-.04)/.16,0,1); D_=np.interp(np.arange(N),np.arange(len(d))*w,d)[:,None].astype(np.float32)
(bed*D_+nt*(.35+.65*D_)+me).astype(np.float32).tofile(f'{B}/v4.raw'); g=0
for _ in range(4):
    r=subprocess.run(['ffmpeg','-y','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i',f'{B}/v4.raw','-af',f'volume={g}dB,highpass=f=30,alimiter=limit=0.8:attack=5:release=100:level=false,ebur128=peak=true','-ar','48000','-c:a','pcm_s16le',f'{B}/v4.wav'],capture_output=True,text=True).stderr; I=float(re.findall(r'I:\s+(-[\d.]+)',r)[-1]); print(round(g,1),I)
    if abs(I+14)<.3: break
    g+=-14-I
m=bed*D_+nt*(.35+.65*D_)+me; print([int(rms(m[i:i+SR])) for i in range(0,N-SR,SR)])
