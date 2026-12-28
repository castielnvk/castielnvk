"""Timeline: eight short facts cut from the narrator's clean voice (source seconds) -> output seconds + captions."""
import numpy as np, soundfile as sf
OFF={5:22.4,55:31,4:15,44:55.2,1:54,2:15,6:9.5}
_v={}
def onset(n,a,b,th=-24):
    if n not in _v: x,sr=sf.read(f"work/sep/voc{n}.wav"); _v[n]=(x.mean(1),sr)
    x,sr=_v[n]; h=int(.01*sr)
    for t in np.arange(a,b,.01):
        i=int((t-OFF[n])*sr)
        if 20*np.log10(np.sqrt((x[i:i+h]**2).mean())+1e-6)>th: return float(t)-.05
GAP=.12; t=.08; P=[]; FS=[]
def add(n,a,b,gap=GAP):
    global t; P.append((n,a,b,t)); FS.append(t); t+=b-a+gap
add(5,22.95,28.03); add(55,31.72,36.30); add(4,onset(4,16.4,17),22.32); add(1,55.30,60.03); add(1,onset(1,68.5,69.2,-22),72.76); add(1,93.68,98.74); add(44,56.12,60.36,0)
QS=t; QL=3.62; t+=QL+.1                         # song break: «Sənə qurban», lip-synced clip
a2=onset(2,18.0,18.6); add(2,a2,23.94,.25); b2=onset(2,32.6,33.0); add(2,b2,38.30,.1); 
f=lambda k:FS[k]-P[k][1]
W_=lambda k,s:s+f(k)
R0=W_(8,36.07); SG=t; S1=(38.38,42.70); S2=(47.36,57.3); HEY=SG+S1[1]-S1[0]; BD=HEY+3.3; a6=onset(6,15.7,17); P.append((6,a6,18.80,BD)); DUR=BD+18.8-a6+2.1
C=[(0,22.95,24.2,"O, Azərbaycan səhnəsinə"),(0,24.2,26.17,"naz və hərəkətlilik gətirən,"),(0,26.2,28.03,"rəqs edən ilk ifaçıdır."),
(1,31.72,32.95,"Azərbaycan səhnəsində"),(1,32.95,34.56,"ən cəsarətli geyimləri də"),(1,34.58,36.3,"ilk olaraq Zeynəb xanım geyinib."),
(2,P[2][1],17.1,"Zeynəb Xanlarova"),(2,17.12,18.28,"«Leyli və Məcnun»,"),(2,18.3,20.12,"«Əsli və Kərəm» operalarında"),(2,20.14,22.32,"Leyli və Əsli obrazlarını yaradıb."),
(3,55.3,57.05,"Zeynəb Xanlarova Yəməndə"),(3,57.08,58.25,"50 dərəcə istidə,"),(3,58.28,60.05,"açıq havada konsert verib."),
(4,P[4][1],70.3,"Əfqanıstanda isə tankların,"),(4,70.34,71.86,"pulemyotların müşayiəti ilə"),(4,71.88,72.76,"konsert keçirib."),
(5,93.68,95.0,"Keçmiş SSRİ-dən,"),(5,95.02,96.2,"eləcə də Azərbaycandan"),(5,96.22,98.75,"Yaponiyada konsert verən ilk müğənnidir."),
(6,56.12,57.2,"«Sənə qurban» mahnısı"),(6,57.22,60.36,"Fransada ən yaxşı mahnı siyahısına salınır."),
(7,a2,19.78,"1989-cu ildə"),(7,19.8,21.84,"Amerikaya qastrol səfəri zamanı"),(7,21.86,23.94,"ifa etdiyi mahnılardan biri də «Reyhan» olur."),
(8,b2,34.12,"Sonra tərcüməçi başa salır ki,"),(8,34.16,36.05,"mahnının Amerika prezidenti"),(8,36.07,36.8,"Reyqanın"),(8,36.82,38.3,"haqqında olduğunu düşünürlər.")]
CAP=[(s+f(k),e+f(k),w) for k,s,e,w in C]
if __name__=="__main__": print([round(x,2) for x in FS],"QS",QS,"R0",R0,"SG",SG,"HEY",HEY,"BD",BD,"DUR",DUR,"on",a2,b2,a6,P[2][1],P[4][1])
