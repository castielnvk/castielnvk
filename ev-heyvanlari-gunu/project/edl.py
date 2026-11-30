import numpy as np, soundfile as sf, json
y,sr=sf.read("work/a44.wav"); m=y.mean(1)
hop=441; e=np.array([np.sqrt(np.mean(m[i:i+hop]**2)) for i in range(0,len(m)-hop,hop)]); db=20*np.log10(e+1e-7)
def snap(t,w=0.05):
    a,b=int((t-w)*100),int((t+w)*100); return (a+np.argmin(db[a:b]))/100
CUT=[(1.00,1.58),(10.40,12.28),(23.44,24.92),(58.40,58.58),(62.60,63.00),(68.62,70.06),(73.04,73.66),(76.64,76.98),(87.28,87.96),(110.28,111.30)]
END=115.70
cuts=[(snap(a),snap(b)) for a,b in CUT]
keep=[];t=0.0
for a,b in cuts: keep.append([t,a]); t=b
keep.append([t,END])
# pause compression
floor=np.percentile(db,12); thr=floor+8
final=[]
for a,b in keep:
    s=int(a*100); e_=int(b*100); seg=db[s:e_]<thr; i=0; cur=a
    while i<len(seg):
        if seg[i]:
            j=i
            while j<len(seg) and seg[j]: j+=1
            if (j-i)>=34 and i>0 and j<len(seg):
                p0=(s+i)/100; p1=(s+j)/100; mid=0.11
                final.append([cur,p0+mid]); cur=p1-mid
            i=j
        else: i+=1
    final.append([cur,b])
final=[[round(a,3),round(b,3)] for a,b in final if b-a>0.05]
json.dump(final,open("work/keep.json","w"))
print(len(final),"segments, total",round(sum(b-a for a,b in final),2),"s; floor",round(floor,1))
print(final)
# build audio with 12ms fades
f=int(0.012*sr); out=[]
for a,b in final:
    c=y[int(a*sr):int(b*sr)].copy(); r=np.linspace(0,1,f)[:,None]; c[:f]*=r; c[-f:]*=r[::-1]; out.append(c)
sf.write("work/cut.wav",np.concatenate(out),sr)
