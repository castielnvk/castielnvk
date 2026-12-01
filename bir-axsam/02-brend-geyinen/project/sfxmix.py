import numpy as np,subprocess,sys
SR=48000
def load(f,ss=None,t=None):
    cmd=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-t',str(t)] if t else [])+['-i',f,'-ac','2','-ar',str(SR),'-af','lowpass=f=8000','-f','f32le','-']
    if f.endswith('.mp3'): cmd[cmd.index('-af')+1]='anull'
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
mus=load('music/Funkorama.mp3',6.895,15)
n=15*SR; mus=np.pad(mus[:n],((0,max(0,n-len(mus))),(0,0)))
fade=np.ones(n); i0=int(14.1*SR); fade[i0:]=np.linspace(1,0,n-i0); fade[:int(0.02*SR)]=np.linspace(0,1,int(0.02*SR))
# gentle duck of music while text enters
t=np.arange(n)/SR
duck=np.ones(n)
def env(a,b,d):  # dip to d dB between a and b with 80ms ramps
    g=10**(d/20); r=0.08
    m=np.clip(np.minimum((t-(a-r))/r,((b+r)-t)/r),0,1); return 1-(1-g)*m
duck*=env(0.3,2.3,-4)
out=mus*(fade*duck)[:,None]
stem=np.zeros_like(out)
def add(f,start,gain_db,trim=None):
    s=load(f)
    if trim: s=s[:int(trim*SR)]
    i=int(start*SR); e=min(n,i+len(s)); stem[i:e]+=s[:e-i]*10**(gain_db/20)
EV=[('sfx/1797.flac',0.33,-7),('sfx/2394.flac',0.52,+2),('sfx/2392.flac',1.24,+3,0.62),('sfx/2395.flac',1.56,+3),('sfx/1795.flac',1.89,-8)]
for e in EV: add(*e)
out+=stem
pk=np.abs(out).max(); print('peak',pk)
out=out/max(pk,1)*0.98
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-13:TP=-1.5:LRA=11,alimiter=limit=0.79:level=false','-ar',str(SR),sys.argv[1]],input=out.astype(np.float32).tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-',sys.argv[1].replace('.wav','_sfxstem.wav')],input=stem.astype(np.float32).tobytes())
