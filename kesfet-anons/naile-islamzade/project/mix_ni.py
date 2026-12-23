import numpy as np,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt
S='/tmp/claude-0/-workspace-castielnvk/43561772-53c0-5d88-b8db-71dfa03327a8/scratchpad/'
SR=48000;DUR=15.0417;N=int(SR*DUR)
def load(f,off=0,dur=None):
    c=['ffmpeg','-v','error','-ss',str(off),'-i',f]+(['-t',str(dur)] if dur else [])+['-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).T.astype(float).copy()
lp=lambda y,fc:sosfilt(butter(4,fc,fs=SR,output='sos'),y,axis=1)
def fade(y,fi,fo):
    a=np.ones(y.shape[1]);i,o=int(fi*SR),int(fo*SR);a[:i]=np.linspace(0,1,i);a[-o:]*=np.linspace(1,0,o);return y*a
mix=np.zeros((2,N))
def put(y,t):
    s=int(t*SR);y=y[:,:N-s];mix[:,s:s+y.shape[1]]+=y
def putn(y,t,rms): put(y*10**(rms/20)/np.sqrt((y**2).mean()),t)
sfx=lambda n,o=0,d=None:load(S+'sfx/'+n+'.wav',o,d)
# Wham! — «Last Christmas» (original master), 0:02.89–0:17.93: the synth intro. A downbeat (song 11.69 s) lands on
# the camera's red light at 8.80 s; the sung verse starts at 0:18.0, after the end.
put(fade(load(S+'ni/mus/w1.m4a',2.89,DUR),.04,.75)*10**(-3/20),0)
sfxs=[('switch',0,.5,.02,2600,-27),('whoosh4',0,None,3.95-.26,3500,-29),('casspause',0,.3,8.77,4000,-24),('whoosh3',0,None,9.45-.25,3500,-30)]
for n,o,d,t,fc,r in sfxs: putn(fade(lp(sfx(n,o,d),fc),.002,.08),t,r)
sf.write(S+'ni/a.wav',(np.tanh(mix*.9)/.9).T,SR,subtype='PCM_24')
