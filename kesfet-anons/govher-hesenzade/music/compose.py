import pretty_midi as pm, numpy as np, random
random.seed(7); np.random.seed(7)
BP=60/103.359375; OFF=0.5
T=lambda b: OFF+b*BP
N=lambda s: pm.note_name_to_number(s)
def hum(t,amt=0.012): return t+random.uniform(-amt,amt)
piano=pm.PrettyMIDI(initial_tempo=103.359375); orch=pm.PrettyMIDI(initial_tempo=103.359375)
P=pm.Instrument(0,name='piano')
def add(inst,b,l,n,v,legato=0.95,h=0.012):
    s=hum(T(b),h); e=T(b+l*legato)
    inst.notes.append(pm.Note(velocity=int(np.clip(v,1,127)),pitch=N(n) if isinstance(n,str) else n,start=max(0,s),end=e))
# ---------------- melody (RH), my arrangement of the chorus, C minor
mel=[(2,.25,'G4'),(2.25,.75,'Ab4'),(3,.25,'G4'),(3.25,.75,'F4'),
     (4,.5,'G4'),(4.5,.25,'F4'),(4.75,1,'Eb4'),(5.75,.25,'F4'),(6,.5,'F4'),(6.5,1.5,'G4'),
     (8.25,.75,'F4'),(9,.5,'Eb4'),(9.5,.5,'F4'),(10,.25,'D4'),(10.25,.25,'D4'),(10.5,.5,'Eb4'),(11,.25,'D4'),(11.25,.25,'Eb4'),(11.5,.75,'D4'),
     (12.25,.5,'F4'),(12.75,1,'Eb4'),(13.75,.75,'D4'),(14.5,.5,'Eb4'),(15,.25,'C4'),(15.25,.5,'D4'),
     (15.75,2.25,'D5'),   # hook "Pəncərədə" — up an octave
     (18,.25,'Ab5'),(18.25,.5,'Ab5'),(18.75,.25,'Ab5'),(19,1,'G5'),
     (20,.5,'G5'),(20.5,.25,'F5'),(20.75,.5,'Ab5'),(21.25,1,'G5'),(22.25,.5,'F5'),(22.75,.25,'G5'),(23,.5,'Ab5'),(23.5,.5,'G5'),
     (24,2.6,'C5')]
for b,l,n in mel:
    hook=b>=15.75
    lo=n[:-1]+str(int(n[-1])+0) 
    p=N(n) if b<15.75 else N(n)
    if b<15.75: p+=12   # verse melody sits an octave up on piano too (C5-Ab5 range)
    # phrase shaping: soft start, swell into hook
    v=48+ (b/16)*22 if b<15.75 else 84-((b-16)/10)*14
    v+=random.uniform(-5,5)
    add(P,b,l,p,v,legato=1.0)
    if hook: add(P,b+0.01,l,p-12,v-14,legato=1.0)   # octave doubling in the hook
# ---------------- harmony
bars=[('G',['G2','D3','G3','B3','D4']),('Cm',['C3','G3','C4','Eb4','G4']),('Fm',['F2','C3','F3','Ab3','C4']),('Ab',['Ab2','Eb3','Ab3','C4','Eb4']),
      ('G',['G2','D3','G3','B3','D4']),('Cm',['C3','G3','C4','Eb4','G4'])]
pat=[0,1,2,3,4,3,2,1]   # rolling 8ths
for i,(nm,ch) in enumerate(bars):
    b0=i*4
    for k in range(8):
        b=b0+k*0.5
        if b<0.25: b=0.25
        v=(30 if i<2 else 40 if i<4 else 52)+(10 if k==0 else 0)+random.uniform(-4,4)
        add(P,b,0.5,ch[pat[k]],v,legato=1.6)
    # bass octave on downbeat
    add(P,b0+0.02 if b0>0 else 0.27,4,N(ch[0])-12,(38 if i<4 else 60)+random.uniform(-3,3),legato=1.0)
# final chord (bar 6, beat 24) — rolled
fin=['C2','C3','G3','C4','Eb4','G4']
for j,n in enumerate(fin): add(P,24+j*0.06,2.6,n,62-j*3+random.uniform(-3,3),legato=1.0,h=0.004)
# sustain pedal: down just after each bar, up right before next
for i in range(7):
    s=T(i*4)+0.06; e=T(i*4+4)-0.04 if i<6 else T(30)
    P.control_changes+= [pm.ControlChange(64,127,max(0,s)),pm.ControlChange(64,0,e)]
piano.instruments.append(P)
# ---------------- orchestra (GM)
st=pm.Instrument(48,name='strings');vc=pm.Instrument(42,name='cello');cb=pm.Instrument(43,name='bass');hn=pm.Instrument(60,name='horn');tp=pm.Instrument(47,name='timp')
pads=[['G3','B3','D4'],['G3','C4','Eb4'],['F3','Ab3','C4'],['Eb3','Ab3','C4'],['D4','G4','B4'],['Eb4','G4','C5'],['Eb4','G4','C5']]
roots=['G2','C3','F2','Ab2','G2','C3','C2']
for i in range(1,7):
    b0=i*4; l=4 if i<6 else 2.6
    for n in pads[i]: add(st,b0,l,n,70,legato=1.0,h=0.0)
    add(vc,b0,l,roots[i],72,legato=1.0,h=0)
    if i>=3: add(cb,b0,l,N(roots[i])-12,75,legato=1.0,h=0)
    if i>=4: 
        for n in (['G3','D4'] if i==4 else ['G3','Eb4']): add(hn,b0,l,n,70,legato=1.0,h=0)
# expression (CC11) swells — strings creep in, swell to the hook, hold, fade
def expr(inst,pts):
    for (b,v0),(b1,v1) in zip(pts,pts[1:]):
        for x in np.linspace(0,1,24,endpoint=False):
            inst.control_changes.append(pm.ControlChange(11,int(v0+(v1-v0)*x),T(b+(b1-b)*x)))
    inst.control_changes.append(pm.ControlChange(11,int(pts[-1][1]),T(pts[-1][0])))
expr(st,[(4,0),(8,55),(14,80),(15.75,118),(20,105),(24,120),(26.6,60)])
expr(vc,[(4,0),(8,60),(15.75,115),(24,118),(26.6,60)])
expr(cb,[(12,0),(15.75,110),(24,115),(26.6,60)])
expr(hn,[(16,0),(17,90),(23,100),(24,115),(26.6,50)])
# timpani: soft roll into the hook, hit on the hook, and on the final chord
for k in range(12): add(tp,13.75+k*0.165,0.2,'G2',40+k*5,legato=1.0,h=0.004)
add(tp,15.75,1.5,'G2',118,legato=1.0,h=0); add(tp,15.75,1.5,'C3',90,legato=1.0,h=0)
add(tp,24,2,'C2',105,legato=1.0,h=0)
for i_ in (st,vc,cb,hn,tp): orch.instruments.append(i_)
piano.write('piano.mid'); orch.write('orch.mid')
print('ok', T(15.75)-0.64, 'hook video time')
