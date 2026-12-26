import numpy as np,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
S='/tmp/claude-0/-workspace-castielnvk/43561772-53c0-5d88-b8db-71dfa03327a8/scratchpad/'
SR=48000;DUR=438/24;N=int(SR*DUR)
def load(f,o=0,d=None):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(o),'-i',f]+(['-t',str(d)] if d else [])+['-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).T.astype(float).copy()
lp=lambda y,fc:sosfilt(butter(4,fc,fs=SR,output='sos'),y,axis=1)
def fade(y,i,o):
    a=np.ones(y.shape[1]);i,o=int(i*SR),int(o*SR);a[:i]=np.linspace(0,1,i);a[-o:]*=np.linspace(1,0,o);return y*a
t=np.arange(N)/SR
# «Viva La Vida» (Coldplay), string quartet — song 42.70 s, where the full quartet enters, falls on 10.21 s: the theatre
# picture lands in the monitor. The end rings out in a small hall instead of being cut.
y=load(S+'ma/m37275758.m4a',32.49,DUR);y=np.pad(y,((0,0),(0,max(0,N-y.shape[1]))))[:,:N];y=y*np.interp(t,[0,.25],[0,1])*10**(-3/20)
rng=np.random.default_rng(4);k=np.arange(int(2.6*SR))/SR
ir=rng.standard_normal((2,len(k)))*np.exp(-k*2.6)*np.minimum(1,k/.02);ir=sosfilt(butter(2,[160,5000],'bandpass',fs=SR,output='sos'),ir,axis=1);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
src=y*np.interp(t,[15.6,16.1,17.08,17.12],[0,1,1,0]);wet=np.stack([fftconvolve(src[c],ir[c])[:N] for c in (0,1)])
i=slice(int(16.4*SR),int(17*SR));wet*=.85*np.sqrt((y[:,i]**2).mean()/(wet[:,i]**2).mean())
a=np.interp(t,[16.75,17.1],[0,1]);m=y*np.cos(a*np.pi/2)+wet*np.sin(a*np.pi/2)*np.interp(t,[17.3,DUR-.03],[1,0])**1.4
def putn(y,at,rms):
    y=y*10**(rms/20)/np.sqrt((y**2).mean());s=int(at*SR);y=y[:,:N-s];m[:,s:s+y.shape[1]]+=y
putn(fade(load(S+'sfx/applause600.wav',6,3.6),.5,1.2),2.9,-34)       # the audience behind her
putn(fade(lp(load(S+'sfx/whoosh4.wav'),3000),.01,.15),9.35,-31)      # the picture flies
putn(fade(lp(load(S+'sfx/clapper.wav',.33,.22),7000),.001,.1),10.21-.02,-25)  # clapperboard as it lands
sf.write(S+'ma/a.wav',m.T,SR,subtype='FLOAT')
