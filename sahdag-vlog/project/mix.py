"""Music (Kevin MacLeod, CC BY 4.0) + CC0 SFX, timed from scenes.OFF. Writes $VLOG/mix.wav"""
from scenes import *; import glob, wave
SR=48000; N=int(TOTAL*SR); mus=np.zeros((N,2),np.float32); fx=np.zeros((N,2),np.float32)
def rd(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def db(x): return 10**(x/20)
def put(b,a,t,fi=.008,fo=.012):
    i=int(t*SR); a=a[:max(0,N-i)]; n=len(a); k=min(n//2,int(fi*SR)); q=min(n//2,int(fo*SR))
    if k: a[:k]*=np.linspace(0,1,k)[:,None]
    if q: a[-q:]*=np.linspace(1,0,q)[:,None]
    b[i:i+n]+=a
def M(name,sc,t0,t1,ss,lev=-21,fi=.01,fo=.03):
    a=rd(f'{B}/music/{name}.mp3',ss,t1-t0); assert len(a)>.95*(t1-t0)*SR,name
    a*=db(lev)/np.sqrt((a**2).mean()); put(mus,a,OFF[sc]+t0,fi,fo)
def X(name,sc,t,lev=-10,d=None,ss=None,fo=.05):
    """lev = peak dBFS; leading silence trimmed unless ss is given"""
    p=(glob.glob(f'{B}/sfx/{name}.flac')+glob.glob(f'{B}/sfx/{name}.wav'))[0]; a=rd(p,ss or 0,(d or 6)+2)
    assert len(a),name
    if ss is None: a=a[max(0,int(np.argmax(np.abs(a).max(1)>.08*np.abs(a).max()))-100):]
    a=a[:int((d or 6)*SR)]; a*=db(lev)/np.abs(a).max(); put(fx,a,OFF[sc]+t,.002,fo)
def boom(sc,t,lev=-5):
    x=np.arange(int(1.1*SR))/SR; f=46+70*np.exp(-x*22); y=np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*4.2))
    y+=.25*np.convolve(np.random.default_rng(1).normal(size=len(x)),np.ones(60)/60,'same')*np.exp(-x*30)*6
    y*=db(lev)/np.abs(y).max(); put(fx,np.stack([y,y],1).astype(np.float32),OFF[sc]+t,.001,.1)
D={s.name:s.dur for s in S}
M('Enter_the_Party','hook',0,2.4,36,-18); X('crowd','hook',0,-20,2.4)
X('scratch1','freeze',0,-5); M('Investigations','freeze',.9,3.3,0,-25,.1); boom('freeze',.6,-7); X('shutter','freeze',.02,-10)
X('rewind','rewind',0,-9,1.35)
M('Strength_of_the_Titans','cinema',0,6.7,0,-19,.15,.02); X('wind','cinema',0,-22,6,ss=5); X('whoosh3','cinema',5.1,-12); boom('cinema',5.3,-4); X('gong','cinema',5.3,-14,1.4,fo=.2)
X('scratch11','reality',0,-7); M('Local_Forecast_-_Elevator','reality',.5,4.5,0,-24,.1,.01); M('Local_Forecast_-_Elevator','hair',0,2.7,4,-24,.01,.06)
X('counterbell','reality',1.2,-12,.7); X('shutter','reality',2.52,-14)
for i in range(6): X('counterbell','reality',2.75+i*.13,-14,.4)
X('whoosh5','hair',0,-14); X('pop','hair',1.5,-12,.5); X('cricket','hair',1.6,-22,1.1)
X('whoosh5','mud',0,-14); M('Monkeys_Spinning_Monkeys','mud',0,5.5,0,-22,.01,.02)
boom('mud',1.6,-5); boom('mud',1.78,-9); X('pop','mud',2.2,-12,.4); X('whoosh3','mud',3.3,-13); X('ding','mud',3.8,-13,1.2); X('thunder','mud',5.6,-5,2.2,fo=.5)
M('Darkness_is_Coming','horror',0,3.1,0,-20,.3,.01); X('wind','horror',0,-20,3.2,ss=20); X('heart','horror',1.5,-12,1.6); X('bushorn','horror',3.1,-6,.32)
M('Fluffing_a_Duck','bus',.15,5.1,0,-21); X('clap','bus',.5,-11,2.4,fo=.15); X('whoosh5','bus',2.85,-12); boom('bus',2.95,-6); X('rimshot','bus',3.6,-13,1.4)
M('Just_Nasty','glow',0,5.8,0,-18); X('shutter','glow',0,-8); X('burst','glow',1.6,-12,1.2); X('whoosh4','glow',4.0,-13)
M('Hitman','stage',0,4.7,69,-18); boom('stage',.8,-5); X('whoosh5','stage',0,-13); X('cheer','stage',2.3,-15,2.4,fo=.3)
for i in range(3): boom('midnight',i*.5,-8)
X('drumroll','midnight',0,-15,1.5); X('fireworks','midnight',1.5,-9,2.8,fo=.5); X('horn1','midnight',1.55,-13,1.2); X('cork','midnight',1.5,-10,.6)
M('Disco_con_Tutti','midnight',1.5,D['midnight']+4.72,20,-20,.01,.01)
for i in range(3): X('ding','midnight',4.15+i*.42,-14,.6)
boom('midnight',6.55,-6); X('whoosh5','midnight',3.65,-13)
X('cheer','dance',0,-19,2.6); X('cash','dance',3.9,-13,.8)
X('scratch18','dance',4.68,-6); X('cricket','dance',4.9,-17,1.9); boom('dance',4.76,-9); X('pop','dance',5.2,-13,.4)
M('Our_Story_Begins','dance',6.8,9.1,0,-18,.01,.25); boom('dance',7.3,-6); X('applause','dance',7.3,-17,1.8,fo=.5)
M('There_is_Romance','home',0,8.5,39,-22,.5,1.2); X('snore','home',6.1,-17,2.1,fo=.4); X('doorbell','home',.5,-20,.6)
m=mus+fx; np.clip(m,-1.5,1.5,out=m)
(m/1.6*32767).astype(np.int16).tofile(f'{B}/mix.raw')
subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i',f'{B}/mix.raw','-af','volume=4dB,highpass=f=28,alimiter=limit=0.8:attack=4:release=90:level=false',f'{B}/mix0.wav'],check=True)
r=subprocess.run(['ffmpeg','-i',f'{B}/mix0.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-[\d.]+)',r)[-1]); print('LUFS',I)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{B}/mix0.wav','-af',f'volume={-14-I}dB,alimiter=limit=0.82:attack=4:release=90:level=false','-ar','48000',f'{B}/mix.wav'],check=True)
