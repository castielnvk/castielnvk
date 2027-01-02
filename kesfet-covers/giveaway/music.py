# music.py IN.mp4 OUT.wav : voice 0-5.5s + non-repeating bed, wheel ticks, win chord
import sys,subprocess,numpy as np,wave
src,out=sys.argv[1:3];SR=48000
g=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-vf','fps=30,scale=54:96,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,96,54).astype(float)
L=len(g)/30
m=g[:,15:60].mean((1,2));S=int(10.5*30)
base=np.median(m[S+15:S+60]);win=next(i for i in range(S+60,len(g)) if m[i]<base*.85)/30
d=np.abs(np.diff(g[:,17:60],axis=0)).mean((1,2));spin=next(i for i in range(S+30,len(g)) if d[i]>d[S+5:S+30].mean()*2.5)/30
print('len',round(L,2),'spin',round(spin,2),'win',round(win,2))
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
n=int(L*SR);y=np.zeros((n,2));k=int(5.5*SR);vv=v[:k].copy();vv[-4800:]*=np.linspace(1,0,4800)[:,None];y[:k]=vv
f=lambda q:440*2**((q-69)/12)
def add(t,s,p=0.):
  i=int(t*SR);s=s[:max(0,n-i)];y[i:i+len(s),0]+=s*(1-p)*.5*2**.5;y[i:i+len(s),1]+=s*(1+p)*.5*2**.5
def pluck(q,dur,a):
  t=np.arange(int(dur*SR))/SR;s=sum(np.sin(2*np.pi*f(q)*h*t)/h**1.6*np.exp(-t*(2.2+h*1.3)) for h in (1,2,3,4,5))
  s[:200]*=np.linspace(0,1,200);s[-2000:]*=np.linspace(1,0,2000);return a*s
def kick(a):
  t=np.arange(int(.25*SR))/SR;return a*np.sin(2*np.pi*(48*t+5*(1-np.exp(-t*28))))*np.exp(-t*15)
rng=np.random.default_rng(3)
def hat(a):
  t=np.arange(int(.06*SR))/SR;return a*np.diff(rng.normal(size=len(t)+1))*np.exp(-t*75)
# bed: varied chords, builds up until the wheel stops
ch=[(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62),(45,57,60,64),(50,57,62,65),(41,57,60,65),(43,59,62,67),(45,60,64,69),(43,59,62,67)]
b=60/104;t=5.6;i=0
while t<win-.05:
  c=ch[(i//8)%len(ch)];u=(t-5.6)/(win-5.6);a=.10+.07*u
  if i%8==0:add(t,pluck(c[0],2.2,.26))
  add(t,pluck(c[1+[0,1,2,1,0,2,1,2][(i+i//16)%8]]+(12 if (i//16)%2 else 0),.8,a),.35*(-1)**i)
  if i%4==0:add(t,kick(.35+.15*u))
  if i%2 and i>=16:add(t,hat(.03+.02*u),.2)
  t+=b/2;i+=1
# wheel ticks slowing down to the real stop
T=max(win-.5-spin,2);N=70
for j in range(N):
  tt=spin+T*(1-(1-j/N)**.5) if j<N else 0
  s=np.arange(int(.03*SR))/SR;add(tt,.16*np.sin(2*np.pi*1900*s)*np.exp(-s*190)+hat(.05)[:len(s)])
# win: rising notes and a held chord, then a soft second one on the last card
for j,q in enumerate((60,64,67,72,76)):add(win+.08*j,pluck(q,2.5,.26),.15*(j-2))
add(win+.4,kick(.6));[add(win+.4,pluck(q,3.2,.2)) for q in (36,48,55,64,72)]
e=L-4
for q in (41,57,60,65,69):add(e,pluck(q,2.2,.2))
for j,q in enumerate((72,76,79,84)):add(e+1.15+.1*j,pluck(q,2.6,.17),.2*(j-1.5))
for q in (36,48,55,64):add(e+1.15,pluck(q,2.8,.22))
y[-9600:]*=np.linspace(1,0,9600)[:,None]
bed=y[k:];print('bed peak',np.abs(bed).max(),'rms',(bed**2).mean()**.5,'voice rms',(y[:k]**2).mean()**.5)
y=np.tanh(y*.95)
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32000).astype('<i2').tobytes())
