import librosa,numpy as np,json
sr=22050
y,_=librosa.load('sep/htdemucs/yene/no_vocals.wav',sr=sr)
names='C C# D D# E F F# G G# A A# B'.split()
o=librosa.onset.onset_strength(y=y,sr=sr,hop_length=256)
# global tempo fixed grid via PLP / fit
tempo,beats=librosa.beat.beat_track(onset_envelope=o,sr=sr,hop_length=256,start_bpm=112,tightness=400)
bt=librosa.frames_to_time(beats,sr=sr,hop_length=256)
print('first beat',bt[:3],'n',len(bt),'tempo',tempo)
d=np.diff(bt); print('irregular beats',[(round(bt[i],2),round(d[i],2)) for i in range(len(d)) if abs(d[i]-np.median(d))>0.06][:30])
Cb=np.abs(librosa.cqt(y,sr=sr,hop_length=512,fmin=librosa.note_to_hz('E1'),n_bins=36))
Cb=librosa.feature.chroma_cqt(C=Cb,sr=sr,hop_length=512,fmin=librosa.note_to_hz('E1')) if False else None
C=np.abs(librosa.cqt(y,sr=sr,hop_length=512,fmin=librosa.note_to_hz('E1'),n_bins=24))
t=librosa.times_like(C,sr=sr,hop_length=512)
mid=np.arange(24)+librosa.note_to_midi('E1')
Ch=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=512)
out=[]
for i in range(len(bt)-1):
    m=(t>=bt[i])&(t<bt[i+1]); e=C[:,m].mean(1)
    pc=np.zeros(12)
    for k in range(24): pc[mid[k]%12]+=e[k]
    hc=Ch[:,m].mean(1)
    out.append((names[int(np.argmax(pc))], ''.join(names[j][0].lower() if '#' not in names[j] else names[j][0]+'#' for j in np.argsort(-hc)[:3])))
json.dump(dict(bt=bt.tolist(),bass=[o[0] for o in out]),open('beats2.json','w'))
for i in range(0,len(out),8):
    print(f"{bt[i]:6.2f} "+' '.join(f"{b:2s}" for b,_ in out[i:i+8]))
