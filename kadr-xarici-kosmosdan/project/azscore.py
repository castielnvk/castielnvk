"""Original New Year score, 120 BPM, D minor -> F major. Recorded instruments (see score.py) + sub hits and air whooshes."""
import numpy as np, scipy.io.wavfile as wf
import score as S
from score import *
S.rng=rng=np.random.default_rng(7); D=51.5
bx,st,pn,fx=Bus(D),Bus(D),Bus(D),Bus(D)
def boom(t,g=1,f0=95,f1=38,d=1.3): x=np.arange(int(d*SR))/SR; p=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-x*16))/SR; y=np.sin(p)*np.exp(-x*3.4)+.25*lp(rng.normal(0,1,len(x)),420)*np.exp(-x*26); fx.put(np.stack([y,y],1)*.55,t,g)
def whoosh(t,d=.5,g=.3,hi=2600):
    n=int(d*SR); x=np.linspace(0,1,n); a=rng.normal(0,1,(n,2)); a=hp(lp(a,hi),260)*(x**2.2)[:,None]; a[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]; fx.put(a/np.abs(a).max()*.5,t-d,g)
def tick(t,g=.2): n=int(.05*SR); a=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR*130)[:,None]; fx.put(hp(lp(a,5200),1500),t,g)
Ch={'Dm':('D3','A3','F4'),'Bb':('Bb2','F3','D4'),'F':('F3','C4','A4'),'C':('C3','G3','E4'),'Gm':('G2','D3','Bb3'),'A':('A2','E3','Db4')}
def pad(c,t,d,g=.5,cut=1000,att=.5,rel=.7,up=0): st.put(strings([M(x)+up for x in Ch[c]],d,cut,att,rel),t,g)
def pno(n,t,g=.3,d=3): pn.put(felt(M(n) if isinstance(n,str) else n,1,d),t+max(0,rng.normal(.004,.008)),g*rng.uniform(.88,1.1))
# 0-4 midnight over the city
for t,n,g in((0,'A5',.5),(.5,'F5',.38),(1,'D5',.42),(2,'C6',.5),(2.5,'A5',.38),(3,'F5',.42)): bx.put(box(M(n)),t+.02,g,.1)
pad('Dm',0,3.9,.42,620,1.2,.3)
for k in range(8): tick(k*.5,.10+.02*k)
whoosh(4,1.5,.75,3800); boom(4,1.15)
# 4-15 one change = one New Year
seq=['Dm','Bb','F','C','Dm','Bb']; A8=(0,0,7,0,12,0,7,0)
for b,c in enumerate(seq):
    t=4+2*b; L=min(2,16-t); pad(c,t,L,.34+.05*b,800+130*b,.25,.5); r0=M(Ch[c][0]); r0-=12*(r0>50)
    for s in range(int(L*4)):
        tt=t+s*.25
        if tt>=15: continue
        st.put(stab(r0+A8[s%8],.2,900+60*b),max(0,tt+rng.normal(0,.005)),(.34+.03*b)*(1.3 if s%4==0 else .85))
        if tt>=5.5: bx.put(box(M(Ch[c][s%3])+24 if M(Ch[c][s%3])+24<92 else M(Ch[c][s%3])+12),tt,.20+.015*b,.25*(-1)**s); tick(tt,.10+.01*b)
        if s%4==0 and tt>=5.5: pno(Ch[c][0],tt,.5)
    if t>=6: boom(t,.55); boom(t+1,.35)
whoosh(15,1.2,.7); boom(15,1.1); 
for n in('D4','A4','D5','F5'): pno(n,15,.42)
# 16-27 cities: the tune in violins, a chord on every cut
cuts=[16,17,18,19.5,21,22.5,24,25.5,27]; cc=['Bb','C','Dm','Bb','F','C','Gm','Bb']; tune=['D5','E5','F5','D5','C5','E5','G5','F5']
for i,c in enumerate(cc):
    t=cuts[i]; L=cuts[i+1]-t; pad(c,t,L,.58,1400,.06,.5); st.put(strings([M(tune[i])],L,2600,.10,.5),t,.34); boom(t,.72); pno(Ch[c][0],t,.55); r0=M(Ch[c][0]); r0-=12*(r0>50)
    for s in range(int(L*4)): st.put(stab(r0+(0,0,12,0,7,0)[s%6],.2,1200),t+s*.25+abs(rng.normal(0,.004)),.44*(1.25 if s%2==0 else .8)); pno(M(Ch[c][s%3])+12,t+s*.25,.24)
    w=t+L*.36+.13; whoosh(w+.08,.30,.34,3600); bx.put(box(M(tune[i])+12),w,.42,.2); bx.put(box(M(Ch[c][1])+12),w+.06,.3,-.2)
# 27-32.5 dark map, lights come on
boom(27,.8); pad('Dm',27,3.4,.44,560,.9,.9); st.put(strings([26,38],3.2,300,.8,.8),27,.5)
for t,n in((27.5,'A4'),(28.5,'F4'),(29.5,'D4')): pno(n,t,.5)
pad('Bb',30.4,1.1,.5,1100,.9,.5); pad('F',31.4,1.1,.62,1500,.5,.3)
for k,n in enumerate(('F5','A5','C6','D6','F5','A5','C6','F6')): bx.put(box(M(n)),30.5+k*.19,.22+.03*k,.3*(-1)**k)
whoosh(32.5,.9,.5)
# 32.5-37 Agdam, Fuzuli, Susa
for t,c,L,g in((32.5,'F',.834,.55),(33.334,'Dm',.834,.42),(34.168,'Bb',.832,.66),(35,'C',1,.62),(36,'F',1,.66)): pad(c,t,L,g,1300 if c!='Dm' else 650,.05,.45); boom(t,.8 if c!='Dm' else 1.0); pno(Ch[c][0],t,.55); pno(Ch[c][2],t,.4)
for t in(34.168,34.5,34.83,35.5,36.5): bx.put(box(M('C6' if t>35 else 'D6')),t,.34)
# 37-41.5 the sea
pad('Dm',37,2.3,.44,620,.7,.7); pad('Gm',39,1.5,.44,620,.5,.6); pad('A',40.3,1.3,.5,800,.4,.3); st.put(strings([38],4.3,420,.8,.4,.15),37,.45)
for t,n in((37.25,'A5'),(37.75,'F5'),(38.25,'E5'),(38.75,'D5'),(39.5,'Bb5'),(40,'G5'),(40.5,'E5'),(41,'Db5')): bx.put(box(M(n),-5),t,.44,.1)
for k in range(9): tick(37+k*.5,.09)
# countdown and midnight
for k in range(3): boom(41.5+k*.5,.85+.1*k); pno('A3',41.5+k*.5,.7); pno('A4',41.5+k*.5,.45); bx.put(box(M('A5')),41.5+k*.5,.55); tick(41.5+k*.5,.4)
st.put(strings([M('A3'),M('Db4'),M('E4'),M('A4')],1.45,2400,1.4,.05,.45),41.5,.7); whoosh(43,1.4,.8,4200); boom(43,1.3)
for b,(c,L) in enumerate((('F',1.5),('C',1.5),('Bb',1.5),('F',1.5))):
    t=43+1.5*b; pad(c,t,L,.74-.09*b,1900-250*b,.08,.7); st.put(strings([M(('A5','G5','F5','C5')[b])],L,3000,.10,.7),t,.36-.05*b); pno(Ch[c][0],t,.6); pno(Ch[c][1],t+.02,.45)
    if b<2: boom(t,.5*(b>0))
    for s,n in enumerate((('C6','A5','F5'),('G5','C6','G5'),('F5','D6','Bb5'),('A5','F5','C5'))[b]): bx.put(box(M(n)),t+s*.5,.5-.05*b,.15); bx.put(box(M(n)-12),t+s*.5+.25,.22,-.2)
pad('F',49,.6,.34,800,.1,1.7); [bx.put(box(M(n)),t,.42) for t,n in((49.1,'A5'),(49.45,'C6'),(49.9,'F5'))]; pno('F2',49.1,.5,2.4); boom(49.1,.55)
mu=room(bx.a,.34)*1.0+room(st.a,.28)*1.15+room(pn.a,.25)*.9; fxr=room(fx.a,.12); m=mu/np.sqrt((mu**2).mean())*.075; f=fxr/np.sqrt((fxr**2).mean())*.055
T=np.arange(len(m))/SR; e=np.interp(T,[0,3.9,4,15,16,26.9,27,30.4,32.4,37,41.4,43,46.3,49,51.5],[.95,1.1,.9,1.1,1.05,1.1,.85,.85,1.15,.9,1,1.15,1,.95,.95]); o=(m+f)*e[:,None]; k=int(.5*SR); o[-k:]*=np.linspace(1,0,k)[:,None]
import sys; wf.write(sys.argv[1]+'/premix.wav',SR,o.astype(np.float32)); wf.write(sys.argv[1]+'/stem_music.wav',SR,(m*e[:,None]).astype(np.float32)); wf.write(sys.argv[1]+'/stem_sfx.wav',SR,(f*e[:,None]).astype(np.float32))
print('sec:',' '.join(f"{i}:{20*np.log10(np.sqrt((o[i*SR:(i+1)*SR]**2).mean())+1e-9):.0f}" for i in range(51)))
