import numpy as np, score as s
bad=[]
for ins in ('vc','vn','cb','pn'):
    for k in sorted(s.BK[ins]):
        if ins=='pn' and not 28<=k<=90: continue
        f0=440*2**((k-69)/12); a=s.raw(ins,k)[int(.25*48000):int(1.6*48000)]; a=a-a.mean(); n=1<<18; A=np.abs(np.fft.rfft(a*np.hanning(len(a)),n)); fr=np.fft.rfftfreq(n,1/48000)
        c=np.arange(-250,251,2); sc=[sum(A[int(round(h*f0*2**(x/1200)*n/48000))] for h in range(1,7)) for x in c]; b=c[int(np.argmax(sc))]
        half=sum(A[int(round((h+.5)*f0*2**(b/1200)*n/48000))] for h in range(0,6))
        if abs(b)>14 or half>.8*max(sc): bad.append((ins,k,int(b),round(half/max(sc),2)))
print('out of tune / wrong octave:',bad)
