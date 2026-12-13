# Fashion / nu-disco house bed for «2026-nın MAQAZİN HÖKMÜ» — A minor, 122 BPM. Drop on the downbeat at video 5.6 s.
import pretty_midi as pm, numpy as np, random
random.seed(5)
BPM=122.0;BP=60/BPM;BAR=4*BP;OFF=0.5
DROP=5.6; B0=DROP-3*BAR                     # video time of bar 0 (≈ -0.30 s)
T=lambda bar,beat=0: OFF+B0+bar*BAR+beat*BP
N=pm.note_name_to_number
def note(inst,t,l,n,v,h=.006): s=max(0,t+random.uniform(-h,h));inst.notes.append(pm.Note(int(np.clip(v,1,127)),N(n) if isinstance(n,str) else n,s,s+l))
dr=pm.PrettyMIDI(initial_tempo=BPM);ba=pm.PrettyMIDI(initial_tempo=BPM);ky=pm.PrettyMIDI(initial_tempo=BPM)
D=pm.Instrument(0,is_drum=True);BASS=pm.Instrument(33);EP=pm.Instrument(4);GT=pm.Instrument(28);PL=pm.Instrument(45);PAD=pm.Instrument(89)
chords=[['A3','C4','E4','G4','B4'],['F3','A3','C4','E4','G4'],['D3','F3','A3','C4','E4'],['E3','G3','B3','D4','F#4']]
roots=['A1','F1','D2','E1']
NB=9   # bars 0..8 cover the whole clip
for bar in range(NB):
    c=chords[bar%4];r=roots[bar%4];drop=bar>=3
    # pad (whole bar) + EP chord stabs (off-beat pushes in the drop)
    for n in c[:4]: note(PAD,T(bar),BAR,n,48 if not drop else 58)
    hits=[0,1.5,2.5,3.5] if drop else [0,2]
    for b in hits:
        for n in c: note(EP,T(bar,b),BP*(0.9 if not drop else .45),n,(55 if not drop else 66)+random.uniform(-6,6))
    if drop:
        # muted-guitar 16th chops on the off-beats (disco)
        for b in np.arange(0,4,.5):
            if b%1==.5: note(GT,T(bar,b),BP*.2,c[1 if b%2 else 2],70+random.uniform(-8,8),h=.004)
        # octave bass
        for b in np.arange(0,4,.5):
            note(BASS,T(bar,b),BP*.42,N(r)+(12 if b%1 else 0),92 if b%1==0 else 76,h=.003)
        # drums: four-on-the-floor, clap on 2 & 4, open hat off-beats, closed hats 16ths
        for b in range(4): note(D,T(bar,b),.1,36,112,h=0)
        for b in (1,3): note(D,T(bar,b),.1,39,92,h=.003)
        for b in np.arange(0,4,.25):
            note(D,T(bar,b),.05,46 if b%1==.5 else 42,(64 if b%1==.5 else 40)+random.uniform(-6,6),h=.003)
    else:
        for b in (1,3): note(D,T(bar,b),.1,39,40 if bar<2 else 62,h=.003)   # claps only (snaps feel)
        for b in np.arange(0,4,.5): note(D,T(bar,b),.05,42,30+bar*8+random.uniform(-4,4),h=.003)
# pluck hook in the drop (A minor pentatonic) — the "verdict" motif
hook=[(0,'E5',.5),(.75,'G5',.25),(1,'A5',.75),(2,'G5',.5),(2.5,'E5',.5),(3,'D5',.5),(3.5,'C5',.5)]
for bar in range(3,NB):
    for b,n,l in hook:
        if bar%2==1 and b>=3: n='E5'
        note(PL,T(bar,b),BP*l*.9,n,84+random.uniform(-6,6),h=.004)
# drop accents: crash + low kick on the drop and on the date bar
for bar in (3,6):
    note(D,T(bar),1.5,49,100,h=0); note(D,T(bar),.2,35,120,h=0)
# snare build into the drop (bar 2)
for k,b in enumerate(np.arange(2,4,.25)): note(D,T(2,b),.08,38,30+k*9,h=.002)
for i in (D,): dr.instruments.append(i)
ba.instruments.append(BASS)
for i in (EP,GT,PL,PAD): ky.instruments.append(i)
dr.write('drums.mid');ba.write('bass.mid');ky.write('keys.mid')
print('bar0 video',B0,'date bar video',B0+6*BAR,'kicks at',[round(B0+k*BP,3) for k in range(12,16)])
