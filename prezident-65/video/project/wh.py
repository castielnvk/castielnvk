import numpy as np,wave
from tl import *
R=48000;o=np.zeros((R*32,2));r=np.random.default_rng(1)
for q,s in enumerate(S[1:-1]):
    n=int(.46*R);w=np.fft.rfft(r.standard_normal(n));f=np.fft.rfftfreq(n,1/R);w*=np.exp(-(np.log((f+1)/1100)/.75)**2);x=np.fft.irfft(w,n);x/=np.abs(x).max()
    t=np.linspace(0,1,n);x*=np.sin(np.pi*t)**2.2*.085;p=t if q%2 else 1-t;a=int(s/F*R)-n//2
    o[a:a+n,0]+=x*np.sqrt(1-p*.8);o[a:a+n,1]+=x*np.sqrt(.2+p*.8)
w=wave.open('wh.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
