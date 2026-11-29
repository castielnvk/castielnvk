import librosa,numpy as np,json
sr=22050
y,_=librosa.load('sep/htdemucs/yene/no_vocals.wav',sr=sr)
v,_=librosa.load('sep/htdemucs/yene/vocals.wav',sr=sr)
o=librosa.onset.onset_strength(y=y,sr=sr)
tempo,beats=librosa.beat.beat_track(onset_envelope=o,sr=sr,start_bpm=112)
bt=librosa.frames_to_time(beats,sr=sr)
d=np.diff(bt); print('tempo',tempo,'beat med',np.median(d),'std',d.std(), 'first',bt[:4], 'last',bt[-2:])
names='C C# D D# E F F# G G# A A# B'.split()
C=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=512,bins_per_octave=36)
tC=librosa.times_like(C,sr=sr,hop_length=512)
tmpl=[];lab=[]
for r in range(12):
    for q,iv in (('',[0,4,7]),('m',[0,3,7])):
        v_=np.zeros(12); v_[[(r+i)%12 for i in iv]]=1; v_[r]+=0.5; tmpl.append(v_/np.linalg.norm(v_)); lab.append(names[r]+q)
tmpl=np.array(tmpl)
# per beat chord
ch=[]
for i in range(len(bt)-1):
    m=(tC>=bt[i])&(tC<bt[i+1]); c=C[:,m].mean(1); c=c/ (np.linalg.norm(c)+1e-9)
    s=tmpl@c; ch.append(lab[int(np.argmax(s))])
# vocal pitch
f0,vv,_=librosa.pyin(v,fmin=100,fmax=1100,sr=sr,hop_length=512)
tv=librosa.times_like(f0,sr=sr,hop_length=512)
mid=librosa.hz_to_midi(f0[vv]); print('vocal midi pct 2/10/50/90/98',np.round(np.nanpercentile(mid,[2,10,50,90,98]),1), [librosa.midi_to_note(x) for x in np.nanpercentile(mid,[2,50,98])])
vr=librosa.feature.rms(y=v,hop_length=512)[0]
json.dump(dict(bt=bt.tolist(),ch=ch),open('beats.json','w'))
line=''
for i in range(0,len(ch),4):
    tt=bt[i]; m=(tv>=tt)&(tv<bt[min(i+4,len(bt)-1)])
    voc=20*np.log10(vr[m].mean()+1e-9)
    print(f"{i//4:3d} {tt:6.2f} {' '.join(f'{c:4s}' for c in ch[i:i+4])} voc{voc:5.0f}")
