import librosa,numpy as np,json,sys
sr=22050
y,_=librosa.load('sep/htdemucs/yene/no_vocals.wav',sr=sr)
bt=np.array(json.load(open('beats2.json'))['bt'])
names='C C# D D# E F F# G G# A A# B'.split()
Ch=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=512,bins_per_octave=36)
C=np.abs(librosa.cqt(y,sr=sr,hop_length=512,fmin=librosa.note_to_hz('E1'),n_bins=24)); mid=np.arange(24)+28
t=librosa.times_like(Ch,sr=sr,hop_length=512)
def seg(a,b):
    m=(t>=a)&(t<b); h=Ch[:,m].mean(1); e=C[:,m].mean(1); pc=np.zeros(12)
    for k in range(24): pc[mid[k]%12]+=e[k]
    return names[int(np.argmax(pc))]+'| '+' '.join(names[j] for j in np.argsort(-h)[:4])
for i0 in range(0,len(bt)-4,4):
    print(f"{bt[i0]:6.2f}", ' || '.join(f"{seg(bt[i0+k],bt[i0+k+2]):18s}" for k in (0,2)))
