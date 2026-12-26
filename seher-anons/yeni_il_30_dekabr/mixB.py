import numpy as np, soundfile as sf, librosa, subprocess as sp
SR=48000; D=15.0; N=int(D*SR); T0=114.14; F='sfxsrc/mk/'
m,_=librosa.load('dl/We_Wish_you_a_Merry_Christmas.mp3',sr=SR,mono=False,offset=T0,duration=D); m=m.T
if len(m)<N: m=np.pad(m,((0,N-len(m)),(0,0)))
m=m[:N].copy(); m[:240]*=np.linspace(0,1,240)[:,None]
out=np.zeros((N,2))
def ld(f,a=0,d=None,fi=.004,fo=.03):
    y,_=librosa.load(F+f,sr=SR,mono=True,offset=a,duration=d); n=len(y); e=np.ones(n); k=int(fi*SR); e[:k]=np.linspace(0,1,k); k2=min(n,int(fo*SR)); e[n-k2:]*=np.linspace(1,0,k2); y=y*e; return y/(np.abs(y).max()+1e-9)
def lvl(y): r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; return 20*np.log10(r.max()+1e-9)
def put(y,t,db,pan=0):
    g=10**((db-lvl(y))/20); i=int(max(0,t)*SR); y=y[:max(0,N-i)]; out[i:i+len(y),0]+=y*g*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*g*np.sin((pan+1)*np.pi/4)
bells=ld('584.mp3',0,3.4,fo=.6); wind=ld('2658.mp3',1.5,14,fi=.5,fo=1.5); gal=ld('83.mp3',.3,3.2,fi=.2,fo=.6); gal2=ld('83.mp3',3.5,4.2,fi=.3,fo=.6)
wh=ld('1474.mp3',.35,1.5,fi=.05,fo=.4); magic=ld('3062.mp3',0,1.2,fo=.3); fairy=ld('871.mp3',.1,1.0,fo=.3); tone=ld('939.mp3',0,3.0,fo=.8)
rocket=ld('3103.mp3',0,1.0,fo=.2); fw1=ld('2990.mp3',0,3.2,fo=.6); fw2=ld('2993.mp3',0,1.8,fo=.4); fw3=ld('2994.mp3',0,1.7,fo=.3); fw4=ld('2989.mp3',0,2.0,fo=.5); cheer=ld('974.mp3',.2,2.6,fi=.05,fo=.9)
put(wind,0,-34)
put(tone,0.0,-23); put(magic,.14,-20,-.2)
put(bells,.02,-21); put(gal,0,-29); 
put(fairy,.74,-22,-.3); put(fairy,1.1,-22,0); put(magic,1.5,-21,.3)
for c in (3.01,6.77,11.34): put(wh,c-.85,-21,0)
put(rocket,3.55,-24,.4); put(fw1,4.5,-19,.35); put(fw2,5.6,-27,-.3)
put(bells,6.9,-23,.2); put(gal2,7.0,-31,.2); put(fairy,8.3,-27,.3); put(bells,9.4,-26,0)
put(magic,11.64,-21,-.2); put(fairy,12.07,-20,.2)
put(fw3,11.8,-22,-.5); put(fw4,12.15,-22,.5)
put(fw1,12.88,-16,0); put(fw2,13.05,-20,-.5); put(tone,12.91,-21,0); put(cheer,12.8,-20,0); put(fw3,13.66,-20,.4); put(fw4,13.95,-21,-.3)
def lufs(f): 
    r=sp.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])
sf.write('aud/bm.wav',m,SR); m*=10**((-17-lufs('aud/bm.wav'))/20)
x=m+out*1.15; k=int(.22*SR); x[-k:]*=np.linspace(1,0,k)[:,None]; sf.write('aud/bx.wav',x,SR,subtype='FLOAT')
for i in range(3):
    g=(-14-lufs('aud/bx.wav' if i==0 else 'aud/bayram.wav')) if i==0 else g+(-14-lufs('aud/bayram.wav'))
    sp.run(f"ffmpeg -v error -y -i aud/bx.wav -af volume={g:.2f}dB,alimiter=limit=0.8:level=false:attack=2:release=60 -ar 48000 aud/bayram.wav",shell=True,check=True)
print('LUFS',lufs('aud/bayram.wav')); sf.write('aud/bs.wav',out,SR,subtype='FLOAT')
def db(y,a,b): s=y[int(a*SR):int(b*SR)]; return round(10*np.log10((s**2).mean()+1e-12),1)
print('music/sfx per s',[(db(m,i,i+1),db(out*1.15,i,i+1)) for i in range(15)])
