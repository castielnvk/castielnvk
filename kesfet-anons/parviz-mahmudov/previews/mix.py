import numpy as np,librosa,soundfile as sf,sys,subprocess,os
S='/tmp/claude-0/-workspace-castielnvk/43561772-53c0-5d88-b8db-71dfa03327a8/scratchpad/'
SR=48000;DUR=15.04;N=int(SR*DUR)
def load(f,off=0,dur=None):
    y,_=librosa.load(f,sr=SR,mono=False,offset=off,duration=dur)
    if y.ndim==1:y=np.stack([y,y])
    return y
def lowpass(y,fc):
    from scipy.signal import butter,sosfilt
    return sosfilt(butter(4,fc,fs=SR,output='sos'),y,axis=1)
def fade(y,fi=0.01,fo=0.05):
    n=y.shape[1];a=np.ones(n);i=int(fi*SR);o=int(fo*SR)
    if i:a[:i]=np.linspace(0,1,i)
    if o:a[-o:]=np.minimum(a[-o:],np.linspace(1,0,o))
    return y*a
mix=np.zeros((2,N))
def put(y,t,db):
    s=int(t*SR);y=y[:,:max(0,N-s)];mix[:,s:s+y.shape[1]]+=y*10**(db/20)
D=sys.argv[1]
MUS={'1s':('song/song.wav',39.54),'1':('music2/rnb_Dancing_Fool.mp3',3.5),'2':('music2/disco_04.mp3',1.42),'3':('music2/disco_03.mp3',0.46),'4':('music2/disco_01.mp3',0.0),'5':('music2/rnb_Sunglasses.mp3',35.09)}[D]
m=load(S+MUS[0],MUS[1],DUR)
m=fade(m,0.02 if D=='1s' else (0.25 if D in '15' else 0.02),0.25 if D=='1s' else 0.8)
put(m,0,-6)
G=-7 if D=='1s' else 0
sfx=lambda n,**k:load(S+'sfx/'+n+'.wav',**k)
# scene sounds common: pencil while writing, paper lift, hall reveal
put(fade(lowpass(sfx('pencil1',off=0.0,dur=2.6),7000),0.2,0.6),0.0,-8+G)
put(fade(sfx('greatpage'),0.01,0.3),3.05,-9+G)
put(sfx('whoosh3'),3.5-0.34,-12+G)
put(fade(sfx('whoosh4'),0.01,0.2),8.5-0.30,-9+G)
put(fade(lowpass(sfx('paparazzi2',dur=1.9),9000),0.0,0.3),8.43,-3+G)
put(fade(sfx('applause600',off=5.0,dur=6.6),0.9,2.0),8.35,-17+G)
shut=lambda t,db=-4:put(lowpass(sfx('trigger1'),9000),t-0.07,db)
if D in('1','1s'): put(fade(sfx('sign1',dur=1.4),0.01,0.2),0.92,-7+G); shut(4.8,-6+G)
if D=='2': shut(1.0); put(sfx('whoosh8'),8.0-0.35,-13)
if D=='3': put(sfx('whoosh5'),0.0,-12); shut(1.05); put(sfx('whoosh4'),1.05-0.30,-13)
if D=='4': put(sfx('whoosh3'),1.0-0.1,-9); shut(1.7); put(fade(sfx('torn2'),0.0,0.2),4.8,-13)
if D=='5': shut(1.1)
mix=np.tanh(mix*0.9)/0.9
sf.write(S+f'pm/out/a{D}.wav',mix.T,SR,subtype='PCM_24')
