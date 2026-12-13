# My arrangement of the chorus of «Halay – Xına mahnısı» (Fatimə Fətəliyeva) — F minor/hijaz, 136 BPM
import pretty_midi as pm, numpy as np, random
random.seed(16)
BP=0.4412; BPM=60/BP; OFF=0.5
T=lambda b: OFF+b*BP
N=lambda s: pm.note_name_to_number(s) if isinstance(s,str) else s
def add(i,b,l,n,v,h=.008,leg=1.0):
    s=max(0,T(b)+random.uniform(-h,h));i.notes.append(pm.Note(int(np.clip(v,1,127)),N(n),s,T(b+l*leg)))
piano=pm.PrettyMIDI(initial_tempo=BPM);orch=pm.PrettyMIDI(initial_tempo=BPM)
P=pm.Instrument(0);OB=pm.Instrument(68);ST=pm.Instrument(48);VC=pm.Instrument(42);CB=pm.Instrument(43);BA=pm.Instrument(33);HN=pm.Instrument(60);TP=pm.Instrument(47);D=pm.Instrument(0,is_drum=True)
q=lambda x:round(x*4)/4
# line 1 (video beat = transcription beat + 4), cleaned
L1=[(0.25,'G',.4),(0.75,'F',.75),(2.0,'G',.25),(2.5,'F',.5),(3.5,'F',.25),(4.0,'F',.75),(5.25,'F',.25),(5.75,'G#',.25),(6.25,'F',.25),(6.75,'F',.25),(7.25,'G#',.5),(8.0,'F',.5),(8.75,'E',.25),(9.0,'F',.25),(9.25,'E',.25),(9.5,'F',.75),
    (10.75,'F',.5),(11.5,'G',.5),(12.25,'F',.5),(12.75,'G',.5),(14.25,'F',.25),(14.75,'F',.5),(15.5,'F',.75),(16.5,'G#',.5),(17.0,'F',.5),(17.5,'F',.75),(18.5,'G',.25),(19.0,'F',.75),(19.75,'F',.75)]
# hook (video beat = transcription beat - 9.25)
H=[(33.92,'F',.5),(34.42,'G',.5),(35.11,'F',.5),(35.61,'D#',.25),(36.06,'F',.5),(36.64,'F',.75),(38.08,'F',.75),(39.37,'F',.25),(39.66,'G',.25),(40.14,'F',.25),(40.37,'D#',.25),(40.64,'F',.25),(41.03,'E',.25),(41.35,'F',.25),(41.69,'D#',.25),(42.08,'F',.5)]
for b,n,l in L1:
    vb=q(b+4);oct='5'
    v=72+random.uniform(-6,6)
    if vb<12.25: add(P,vb,l,n+oct,v); add(OB,vb,l*.95,n+'5',v-8)                 # festive: piano + oboe
    else: add(OB,vb,l*1.1,n+'4',64+random.uniform(-4,4))                          # caged: lone oboe, an octave lower
for b,n,l in H:
    vb=q(b-9.25)
    add(P,vb,l,n+'5',86);add(P,vb+.01,l,n+'4',72);add(ST,vb,l,n+'5',96);add(ST,vb,l,n+'4',90);add(HN,vb,l,n+'4',78)
# final: rolled F minor chord + ending
for j,n in enumerate(['F2','C3','F3','G#3','C4','F4','G#4','C5','F5']): add(P,33.25+j*.04,2.2,n,80-j*2,h=.003)
for n in ['F3','G#3','C4','F4']: add(ST,33.25,2.2,n,100)
add(CB,33.25,2.2,'F1',100);add(VC,33.25,2.2,'F2',100);add(HN,33.25,2.2,'C4',80);add(HN,33.25,2.2,'F3',80)
# harmony per bar (4 beats): Fm | Fm | Eb | Db | C | Fm | Fm(hook) | Db-Eb | Fm
bars={0:['F2','C3','F3','G#3'],4:['F2','C3','F3','G#3'],8:['D#2','A#2','D#3','G3'],12:['C#2','G#2','C#3','F3'],16:['C2','G2','C3','E3'],20:['F2','C3','F3','G#3'],24:['F2','C3','F3','G#3'],28:['C#2','G#2','C#3','F3'],30:['D#2','A#2','D#3','G3']}
for b0,ch in bars.items():
    l=2 if b0 in (28,30) else 4
    if b0<12:   # piano off-beat chords (festive)
        for k in np.arange(.5,l,1): 
            for n in ch[1:]: add(P,b0+k,.35,N(n)+12,52+random.uniform(-5,5),leg=1)
        add(BA,b0,1,ch[0],90);add(BA,b0+2,1,ch[0],84)
    elif b0<24: # caged: low strings sustain, cello/bass drone
        for n in ch[1:]: add(ST,b0,l,n,70,h=0)
        add(VC,b0,l,ch[0],86,h=0);add(CB,b0,l,N(ch[0])-12,80,h=0)
    else:       # tutti
        for n in ch[1:]: add(ST,b0,l,N(n)+12,84,h=0)
        add(VC,b0,l,ch[0],96,h=0);add(CB,b0,l,N(ch[0])-12,92,h=0)
        for k in range(0,l,2): add(BA,b0+k,1,ch[0],96);add(BA,b0+k+1,1,N(ch[0])+12,80)
# halay davul groove: festive bars 0-12 and tutti 24.67-33.25 (boom on 1 & 3, "tek" on the and, claps on 2 & 4)
def groove(b0,b1,big=False):
    b=b0
    while b<b1-1e-6:
        beat=b%4
        if beat in (0,2): add(D,b,.2,43,112 if big else 100,h=0);add(D,b,.2,36,96,h=0)
        if beat in (1,3): add(D,b,.15,39,90 if big else 78,h=.004)
        if beat%1==.5: add(D,b,.1,41,60,h=.004)
        add(D,b,.1,54,40+random.uniform(-6,6),h=.004)                               # tambourine 8ths
        b+=.5
groove(0,12.25);groove(24.75,33.25,True)
for k in range(8): add(D,11.0+k*.15,.12,43,40+k*9,h=0)                              # davul roll into the cage
add(TP,12.25,2,'F2',110,h=0);add(D,12.25,1.5,49,70,h=0)                              # cage drops
for b in np.arange(12.25,24.5,2): add(D,b,.2,43,38,h=0)                               # heartbeat davul inside the cage
for k in range(12): add(TP,23.0+k*.14,.15,'C2',40+k*5,h=0)                           # timpani roll into the release
add(TP,24.67,1.5,'F2',120,h=0);add(D,24.67,1.5,49,96,h=0)                            # bars lift
add(TP,33.25,2,'F2',115,h=0);add(D,33.25,2,49,90,h=0);add(D,33.25,.2,36,120,h=0)
for ins in (OB,ST,VC,CB,BA,HN,TP,D): orch.instruments.append(ins)
piano.instruments.append(P)
def expr(i,pts):
    for (b,v0),(b1,v1) in zip(pts,pts[1:]):
        for x in np.linspace(0,1,20,endpoint=False): i.control_changes.append(pm.ControlChange(11,int(v0+(v1-v0)*x),T(b+(b1-b)*x)))
expr(ST,[(0,90),(12.25,70),(23,105),(24.7,120),(35,110)]);expr(OB,[(0,90),(12,105),(24,100)])
for b0 in (0,4,8,12,16,20,24,28,33.25):
    P.control_changes+=[pm.ControlChange(64,127,T(b0)+.04),pm.ControlChange(64,0,T(b0+4)-.03 if b0<33 else T(40))]
piano.write('piano.mid');orch.write('orch.mid')
print('cage beat',5.4/BP,'release',10.9/BP,'end',15.04/BP)
