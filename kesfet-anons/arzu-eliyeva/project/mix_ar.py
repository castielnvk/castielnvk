import numpy as np,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
S='/tmp/claude-0/-workspace-castielnvk/43561772-53c0-5d88-b8db-71dfa03327a8/scratchpad/'
SR=48000;DUR=514/24;N=int(SR*DUR)
def load(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).T.astype(float).copy()
y=load(S+'ar/raw.mp4');y=np.pad(y,((0,0),(0,max(0,N-y.shape[1]))))[:,:N];t=np.arange(N)/SR
# The clip's own song breaks off at 20.0 s in the middle of a held orchestral chord. The dry sound is eased out over the
# last half second while the same chord keeps ringing in a synthetic opera-hall reverb until 21.4 s.
rng=np.random.default_rng(4);L=int(3.2*SR);k=np.arange(L)/SR
ir=rng.standard_normal((2,L))*np.exp(-k*2.1)*np.minimum(1,k/.02);ir=sosfilt(butter(2,[140,5200],'bandpass',fs=SR,output='sos'),ir,axis=1);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
src=y*np.interp(t,[18.4,18.9,19.95,20.0],[0,1,1,0])
wet=np.stack([fftconvolve(src[c],ir[c])[:N] for c in (0,1)])
i=slice(int(19.2*SR),int(19.9*SR));wet*=np.sqrt((y[:,i]**2).mean()/(wet[:,i]**2).mean())
a=np.interp(t,[19.35,19.97],[0,1]);dry=y*np.cos(a*np.pi/2);wet=wet*np.sin(a*np.pi/2)*np.interp(t,[20.6,DUR-.02],[1,0])**1.5
m=dry+wet
# soft swish as the curtain opens
w=sosfilt(butter(4,2600,fs=SR,output='sos'),load(S+'sfx/whoosh4.wav'),axis=1);w*=10**(-33/20)/np.sqrt((w**2).mean());s=int(10.15*SR);m[:,s:s+w.shape[1]]+=w
sf.write(S+'ar/a.wav',m.T,SR,subtype='FLOAT')
lv=[int(20*np.log10(np.sqrt((m[:,int(x*SR):int((x+.1)*SR)]**2).mean())+1e-9)) for x in np.arange(18.6,21.3,.1)];print('ending',lv)
