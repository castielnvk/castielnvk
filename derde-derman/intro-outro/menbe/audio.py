import numpy as np, wave, sys
SR=48000
def lp(x,fc):
    # bir qütblü aşağı keçid süzgəci (fc massiv və ya ədəd)
    fc=np.broadcast_to(np.asarray(fc,float),x.shape); a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s=(1-a[i])*x[i]+a[i]*s; y[i]=s
    return y
def env(n,att,dec):
    t=np.arange(n)/SR; return np.minimum(1,t/max(att,1e-4))*np.exp(-t/dec)
def tone(f,dur,amp,att=0.016,dec=1.2,harm=(1,.35,.12)):
    n=int(dur*SR);t=np.arange(n)/SR;x=sum(h*np.sin(2*np.pi*f*(k+1)*t)*np.exp(-t*k*1.5) for k,h in enumerate(harm))
    e=env(n,att,dec);r=min(n,int(.08*SR));e[-r:]*=np.linspace(1,0,r)
    return amp*x*e
def add(buf,x,t0,pan=0.0):
    i=int(t0*SR);x=x[:max(0,len(buf)-i)];l=np.cos((pan+1)*np.pi/4);r=np.sin((pan+1)*np.pi/4)
    buf[i:i+len(x),0]+=x*l;buf[i:i+len(x),1]+=x*r
def whoosh(dur,amp,rise=True,seed=0):
    n=int(dur*SR);rng=np.random.default_rng(seed);w=rng.standard_normal(n)
    t=np.linspace(0,1,n);shape=(t**2 if rise else (1-t)**2)*np.sin(np.pi*np.clip(t*1.0,0,1))**0.5
    fc=180+700*(t if rise else 1-t)
    y=w
    for _ in range(4): y=lp(y,fc)
    y/=np.max(np.abs(y))
    return amp*y*shape
def thump(amp):
    n=int(.35*SR);t=np.arange(n)/SR;f=95*np.exp(-t*6)+50;ph=2*np.pi*np.cumsum(f)/SR
    return amp*np.sin(ph)*np.exp(-t*11)
def tock(amp):
    n=int(.08*SR);t=np.arange(n)/SR;return amp*lp(np.sin(2*np.pi*720*t)*np.exp(-t*60),2500)
def pad(freqs,dur,amp,att=.5,rel=.8):
    n=int(dur*SR);t=np.arange(n)/SR;x=np.zeros(n)
    for f in freqs:
        for d in (-0.15,0.15): x+=np.sin(2*np.pi*(f+d)*t)+.2*np.sin(2*np.pi*2*(f+d)*t)
    e=np.minimum(1,t/att)*np.minimum(1,(dur-t)/rel);return amp*lp(x/len(freqs),1200)*e
N=lambda m:440*2**((m-69)/12)
def build(mode,dur):
    b=np.zeros((int(dur*SR),2))
    tj=0.93 if mode=='intro' else 0.2+0.85*0.8
    st=tj-0.78
    add(b,whoosh(0.8,0.22,True,1),st,-0.8);add(b,whoosh(0.8,0.22,True,2),st,0.8)
    add(b,thump(0.55),tj);add(b,tock(0.12),tj)
    # D maj9 akkordu: D3 A3 F#4 E5
    for m,a in ((50,.16),(57,.12),(66,.09),(76,.05)): add(b,lp(tone(N(m),dur-tj,a,dec=2.2),1800),tj+0.005)
    add(b,pad([N(50),N(57),N(62),N(66)],dur-tj-0.05,0.10,att=.6,rel=.9 if mode=='intro' else 1.2),tj)
    for k,m in enumerate((69,74,78)): add(b,lp(tone(N(m),1.6,.055,dec=.7),2200),tj+0.18+0.2*k,(k-1)*0.4)
    if mode=='intro':
        add(b,whoosh(0.75,0.16,True,3),3.2,-0.6);add(b,whoosh(0.75,0.16,True,4),3.2,0.6)
        f=np.ones(len(b));i0=int(3.55*SR);f[i0:]=np.linspace(1,0,len(b)-i0);b*=f[:,None]
    else:
        for k,(m,t) in enumerate(((81,2.35),(86,2.85))): add(b,lp(tone(N(m),1.8,.045,dec=.9),2200),t,(k-.5)*.5)
        f=np.ones(len(b));i0=int(5.2*SR);f[i0:]=np.linspace(1,0,len(b)-i0);b*=f[:,None]
    b/=np.max(np.abs(b))*1.12
    w=wave.open(sys.argv[3],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((b*32767).astype('<i2').tobytes());w.close()
build(sys.argv[1],float(sys.argv[2]))
