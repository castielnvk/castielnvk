# Instrumental arrangement of the chorus of «Bakı adamları» (Sabir Əhmədov) — piano-led, A minor, 143.55 BPM
import pretty_midi as pm, numpy as np, random
random.seed(11)
BPM=143.5546875;BP=60/BPM;OFF=0.5
VID0=3.25                                    # video time of beat 0 (phrase A, mic scene)
T=lambda b: OFF+VID0+b*BP                    # midi time; render is trimmed by OFF later
N=lambda s: pm.note_name_to_number(s) if isinstance(s,str) else s
def hum(t,a=.01): return t+random.uniform(-a,a)
def add(inst,b,l,n,v,leg=.95,h=.01):
    s=max(0,hum(T(b),h));e=T(b+l*leg);inst.notes.append(pm.Note(int(np.clip(v,1,127)),N(n),s,e))
pmid=pm.PrettyMIDI(initial_tempo=BPM);omid=pm.PrettyMIDI(initial_tempo=BPM)
P=pm.Instrument(0,name='piano')
# melody (my clean reading of the chorus), piano right hand
A=[(1,1.5,'C5'),(2.5,.5,'B4'),(3,.5,'C5'),(3.5,.5,'B4'),(4.5,.5,'D5'),(5,.5,'C5'),(5.5,.5,'B4'),(6,.5,'C5'),(6.5,1,'B4'),(7.5,.5,'B4'),
   (8.5,.5,'A4'),(9,.5,'D5'),(9.5,.5,'C5'),(10.5,1.5,'D5')]
B=[(12,.5,'C5'),(12.5,.5,'C5'),(13.5,.5,'C5'),(14,2,'C5'),(16.5,.5,'B4'),(17.5,.5,'B4'),(18.5,1,'A4'),
   (19.5,.5,'B4'),(20,.5,'B4'),(21,.5,'A4'),(22,.5,'G#4'),(22.5,1.5,'A4')]
for b,l,n in A+B:
    v=62+b*1.1+random.uniform(-5,5)
    add(P,b,l,n,v,leg=1.0)
    if b>=12: add(P,b+.008,l,N(n)+12,v-12,leg=1.0)          # octave on the second line
# harmony
bars={-8:('Am',['A2','E3','A3','C4','E4']),-4:('E',['E2','B2','E3','G#3','B3']),0:('Am',['A2','E3','A3','C4','E4']),
      4:('Em',['E2','B2','E3','G3','B3']),8:('Am',['A2','E3','A3','C4','E4']),12:('D',['D2','A2','D3','F#3','A3']),
      16:('E',['E2','B2','E3','G#3','B3']),20:('E7',['E2','B2','D3','G#3','B3'])}
pat=[0,2,1,3,2,4,3,2]
for b0,(nm,ch) in bars.items():
    for k in range(8):
        b=b0+k*.5; v=(34 if b0<0 else 42 if b0<12 else 50)+(8 if k%4==0 else 0)+random.uniform(-4,4)
        add(P,b,.5,ch[pat[k]],v,leg=1.5)
    add(P,b0+.01,4,N(ch[0])-12,40 if b0<12 else 55,leg=1.0)
fin=['A1','A2','E3','A3','C4','E4','A4']
for j,n in enumerate(fin): add(P,24+j*.045,4.5,n,70-j*2,leg=1.0,h=.003)
add(P,24.02,4.5,'C5',72,leg=1.0,h=0); add(P,24.03,4.5,'E5',66,leg=1.0,h=0)
for b0 in list(bars)+[24]:
    s=T(b0)+.05; e=T(b0+4)-.04 if b0<24 else T(30)
    P.control_changes+=[pm.ControlChange(64,127,max(0,s)),pm.ControlChange(64,0,e)]
pmid.instruments.append(P)
# orchestra
st=pm.Instrument(48,name='strings');ba=pm.Instrument(33,name='bass');dr=pm.Instrument(0,is_drum=True,name='drums')
pads={-8:['A3','C4','E4'],-4:['G#3','B3','E4'],0:['A3','C4','E4'],4:['G3','B3','E4'],8:['A3','C4','E4'],12:['F#3','A3','D4'],16:['G#3','B3','E4'],20:['G#3','D4','E4'],24:['A3','C4','E4','A4']}
for b0,ch in pads.items():
    for n in ch: add(st,b0,4 if b0<24 else 4.4,n,72,leg=1.0,h=0)
roots={0:'A1',4:'E1',8:'A1',12:'D2',16:'E1',20:'E1',24:'A1'}
for b0,r in roots.items():                     # bass: root on 1, fifth/octave pulse
    if b0<24:
        for k,(o,l) in enumerate([(0,1.5),(1.5,.5),(2,1),(3,1)]):
            add(ba,b0+o,l,N(r)+(12 if k==3 else 0),78 if k==0 else 64,leg=.9,h=.006)
    else: add(ba,24,4.4,r,86,leg=1.0,h=0)
def expr(i,pts):
    for (b,v0),(b1,v1) in zip(pts,pts[1:]):
        for x in np.linspace(0,1,24,endpoint=False): i.control_changes.append(pm.ControlChange(11,int(v0+(v1-v0)*x),T(b+(b1-b)*x)))
expr(st,[(-8,20),(0,60),(12,85),(16,110),(24,120),(28.4,50)])
expr(ba,[(0,90),(28.4,90)])
# light groove: shaker 8ths from phrase A, kick + rim from phrase B, crash on the final chord
for b in np.arange(0,24,.5): add(dr,b,.25,70,38+(10 if b%1==0 else 0)+random.uniform(-6,6),leg=1,h=.008)   # maracas
for b in np.arange(12,24,1): add(dr,b,.25,36 if b%2==0 else 37,70 if b%2==0 else 52,leg=1,h=.004)
for b in np.arange(-1,0,.25): add(dr,b,.2,38,25+ (b+1)*40,leg=1,h=.003)                                       # snare pickup into phrase A
add(dr,24,2,49,70,leg=1,h=0); add(dr,24,1,36,90,leg=1,h=0)
for b in np.arange(15,16,.125): add(dr,b,.1,38,20+(b-15)*50,leg=1,h=.002)                                     # roll into the E bar (PR scene)
for i in (st,ba,dr): omid.instruments.append(i)
pmid.write('piano.mid');omid.write('orch.mid')
print('final chord video t',VID0+24*BP,'end beat',(15.04-VID0)/BP)
