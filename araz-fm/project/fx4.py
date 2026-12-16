import numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
SR=48000; TOTAL=63.5; N=int(SR*TOTAL); rng=np.random.default_rng(3); t=np.arange(N)/SR
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
fx=np.zeros((N,2))
def add(sig,start,g=1.0):
    i=int(start*SR); j=min(N,i+len(sig))
    if sig.ndim==1: sig=np.stack([sig,sig],1)
    fx[i:j]+=sig[:j-i]*g
V0,V1=4.64,37.56   # VHS / 1989 section
m=((t>V0)&(t<V1)).astype(float); k=int(0.25*SR); m=np.convolve(m,np.ones(k)/k,'same')
fx+=np.stack([hp(rng.standard_normal(N),3000)*0.009*m, hp(rng.standard_normal(N),3000)*0.009*m],1)
w=bp(np.cumsum(rng.standard_normal(N))*0.002,150,900); w=w/np.max(np.abs(w))*0.05*(0.6+0.4*np.sin(2*np.pi*0.11*t))*m
fx+=np.stack([w,np.roll(w,2400)],1)
def boom(g,L=2.2,f1=70,f2=32):
    n=int(L*SR); tt=np.arange(n)/SR; f=f2+(f1-f2)*np.exp(-tt/0.15)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/0.7)+lp(rng.standard_normal(n),400)*np.exp(-tt/0.08)*0.5
    return s*g
def static(L,g):
    n=int(L*SR); return hp(rng.standard_normal(n),800)*np.exp(-np.arange(n)/(L*0.4*SR))*g
add(static(0.6,0.20),V0-0.05); add(boom(0.35),V0)          # flashback into 1989
th=lp(rng.standard_normal(int(0.25*SR)),1800)*np.exp(-np.arange(int(0.25*SR))/(0.04*SR))*0.35
add(boom(0.55,f1=90),27.6); add(th,27.6)                    # post hits the snow
rn=int(2.0*SR); rt=np.arange(rn)/SR; add(bp(rng.standard_normal(rn),400,6000)*(rt/2)**2.5*0.16,V1-2.0)
add(static(0.25,0.22),V1-0.05); add(boom(0.4),V1)          # back to today
add(boom(0.5,3.0),52.16)                                     # "qovuşdurdu"
def ir(sec,s):
    r=np.random.default_rng(s); n=int(sec*SR); tt=np.arange(n)/SR; x=lp(r.standard_normal(n)*np.exp(-tt/(sec/6.5)),6000); return x/np.sqrt(np.sum(x**2))
for c,s in ((0,1),(1,2)): fx[:,c]=fx[:,c]*0.8+fftconvolve(fx[:,c],ir(2.5,s))[:N]*0.2
sf.write('fx4.wav',np.clip(fx,-1,1).astype(np.float32),SR); print('ok')
