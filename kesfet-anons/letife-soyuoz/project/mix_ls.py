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
# 50 Cent — «In Da Club», genuine instrumental: 0:04.70–0:19.74. Two-bar phrases start at 0.73, 6.07 and 11.40 s.
# The beat stops when the candle goes out (10.55 s) and comes back on the downbeat with the question (11.40 s).
m=fade(load(S+'ls/mus/m987768868.m4a',4.70,DUR),.03,.6)*10**(-3/20)
t=np.arange(m.shape[1])/SR
m*=np.interp(t,[10.50,10.64,11.375,11.39],[1,0,0,1])
put(m,0)
putn(fade(lp(sfx('match1',.15,1.1),6500),.01,.4),3.30,-33)     # the candle lights
putn(fade(lp(sfx('blow2',.3,1.1),7000),.05,.2),10.50-.30,-29)  # she blows it out
putn(fade(lp(sfx('whoosh4'),3500),.002,.08),5.55-.26,-31)
sf.write(S+'ls/a.wav',(np.tanh(mix*.9)/.9).T,SR,subtype='PCM_24')
