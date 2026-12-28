"""Zeyneb Xanlarova birthday Reel for Araz FM: torn-paper collage cut to the narration.  reel.py still t.. | seg k n"""
import p7,p4,json; from p7 import *; from tl import *
N=round(TOTAL*25)
# start (narration time), side the sheet comes from, ground, moving picture, face height, phrases (text, time, size)
RAW=[(-OV,None,"turban","h0",.38,[("Zeynəb|Xanlarova",-9,190)]),
(-.62,"r","teal","z01",.36,[("Bu gün|28 dekabr",.12,170),("sənət yaşının|tarixi olmayan",1.66,112)]),
(3.0,"b","stage","z02",.38,[("Zeynəb|Xanlarova",3.40,150),("doğum günüdür",4.66,118)]),
(5.72,"l","goldp","z03",.34,[("Azərbaycan səhnəsinə",6.68,110),("naz və|hərəkətlilik",7.92,160)]),
(9.42,"b","asli","z05",.38,[("«Çahargah»",9.76,180),("bütöv oxuyan|ilk qadın",10.54,124)]),
(12.82,"r","leyli","z22",.36,[("Söz: Nəriman Həsənzadə",13.16,100),("Bəstə: Emin Sabitoğlu",14.80,100)]),
(16.5,"b","crown","z04",.38,[("«Xoşbəxtlik|nəğməsi»",16.90,150),("onun üçün yazılıb",18.86,108)]),
(19.72,"l","stage","z07",.17,[("ölkələri|gəzdi",22.02,190)]),
(22.56,"b","turban","z09",.34,[("«Sənə qurban»",22.92,146),("Fransada",23.72,150)]),
(25.68,"r","opera","z23",.38,[("Amerikada",25.90,120),("«Reyhan»",27.34,170),("prezident Reyqan",28.12,104)]),
(29.28,"b","teal","y09",0,[("böyük|rəğbətlə",29.58,180)]),
(30.95,"l","leyli","z10",.17,[("Yaponiyada",31.28,160),("ilk azərbaycanlı",32.62,120)]),
(33.88,"b","asli","z11",.35,[("Yəməndə",34.20,150),("50° istidə",35.28,180)]),
(36.08,"r","crown","z16",.38,[("Əfqanıstanda",36.38,150),("tankların|müşayiəti ilə",37.32,122)]),
(39.18,"b","goldp","z24",.46,[("Türkiyədə",39.48,160),("sovet əsgərlərinin|mühasirəsində",40.12,104)]),
(41.46,"l","turban","z13",.36,[("«Çırpınırdı|Qara dəniz»",41.82,150)]),
(43.38,"b","asli","asli",.42,[("Yanvar şəhidlərinə",43.70,110),("bir il susaraq|yas tutdu",45.22,120)]),
(46.6,"r","stage","z15",.18,[("«Yaşa, mənim|xalqım»",46.92,150)]),
(48.76,"b","opera","w08",.38,[("Türkün qolu|bükülməz,",49.10,120),("türkün beli|əyilməz,",50.64,120)]),
(51.8,"l","leyli","y17",0,[("bir kərə qalxan|bayraq",52.14,120),("bir daha enməz",53.78,130)]),
(54.68,"b","crown","z25",.38,[("Zeynəb Xanlarovanın|əlavəsidir",56.16,112)]),
(57.84,"r","teal","w21",.27,[("«Bəs nə deyim»",58.20,112),("«Yaman könlümə|düşmüsən»",59.22,104),("«Unuda bilmirəm»",60.98,108)]),
(63.42,"b","turban","z20",.36,[("Həm səsi,",63.84,130),("həm də bəstələri ilə",64.72,100),("dünyanı gəzən",65.96,120)]),
(66.94,"l","crown","z19",.38,[("Doğum gününüz|mübarək!",67.32,150)])]
SONG=dict(xos=("i3",.36,"«Xoşbəxtlik|nəğməsi»",150),sq=("ic",.42,"«Sənə qurban»",150),rey=("i9",.36,"«Reyhan»",190),yem=("i2",.38,"Yəmən",190),yasa=("ib",.36,"«Yaşa, mənim|xalqım»",150),bes=("i6",.36,"Bəstəkar|Zeynəb Xanlarova",116))
# prints laid around the moving picture; stills of the portraits and of other performances
POOL=[("turban","b"),("teal","c"),("goldp","r"),("leyli","c"),("asli","b"),("opera","r"),("naz","b"),("crown","c"),("stage","b"),("blue","c"),("turban","r"),("beige","c"),("opera","b"),("red","r"),("leyli","r"),("teal","c"),("stage","r"),("goldp","c"),("asli","r"),("hat","c"),("crown","r")]
SAME=dict(z01="hat",z04="blue",z09="blue",z07="stairs",z13="red",w21="blue",h0="",asli="asli",z19="",z02="")
FIX=dict(y17=(1.35,1.35,1.35),w21=(1.10,1.10,1.02),z04=(1.10,1.10,1.02),w08=(1.10,1.10,1.02),i6=(1.10,1.10,1.02),i9=(1.10,1.10,1.02),i2=(1.08,1.0,1.12),ib=(1.14,.98,1.08),ic=(1.2,1.2,1.2),z09=(1.10,1.10,1.02),z11=(1.17,.98,1.03),z13=(1.14,.93,1.12),z03=(1.08,1.0,1.12),z06=(1.08,1.0,1.12),z20=(1.08,1.0,1.12),z22=(1.08,1.0,1.12),z25=(1.08,1.0,1.12))
FT=lambda z: p7.ImageFont.truetype("fonts/NotoSerifDisplay_500Medium.ttf",z)
def fit(s,z,mx=880):
    L=s.split("|")
    while max(FT(z).getlength(q) for q in L)>mx: z-=2
    F=FT(z); B=[F.getbbox(q) for q in L]; x=F.getbbox("x")[3]; hh=(len(L)-1)*z*.9+(B[-1][3]-x)+(x-B[0][1]); return int(max(b[2]-b[0] for b in B)+222),int(max(hh/.72+6,hh+112))
def build():
    out=[]; c=0; last=[]; A=[]
    for t0,d,g,hero,fh,ph in RAW:
        cut=[q for q in INS if abs(t0-q[0])<.75]; T=v(t0)
        if cut: T=max(T,INAT[cut[0][1]]+dur(cut[0])-.20)                       # the next picture waits until the phrase has been sung
        A.append((T,g,hero,fh,[(x,v(max(ts,cut[0][0]+.06) if cut else ts) if ts>-5 else -9,z) for x,ts,z in ph],0))
    for n,(q,(hero,fh,tx,z)) in enumerate((q,SONG[q[1]]) for q in INS): T=INAT[q[1]]-.26; A.append((T,("turban","teal","opera","leyli","stage","asli")[n],hero,fh,[(tx,T+.42,z)],1))
    A.sort(key=lambda q:q[0]); D="rbltrblbrtlb"
    for k,(t0,g,hero,fh,ph,song) in enumerate(A):
        d=None if k==0 else D[k%len(D)]
        s=k%2; y=1160 if song else 1130; bx=[]
        for j,(tx,ts,z) in enumerate(ph):
            w,h=fit(tx,z); left=(j+s)%2==0; hug=j==0; x0=(-12 if hug else 34) if left else (1090 if hug else 1040)-w; x0=(1080-w)//2 if k==0 else x0; bx.append((tx,"RC"[(j+k+1)%2],ts,(x0,y,x0+w,y+h),(1.1 if left else -1.)*(1 if hug else .8))); y+=h-22
        if y>1690: bx=[(a,b_,c_,(q[0],q[1]-(y-1690),q[2],q[3]-(y-1690)),r) for a,b_,c_,q,r in bx]
        bot=lambda a,b_: max([q[3] for *_,q,r in bx if q[0]<b_-120 and q[2]>a+120]+[1330]); yl,yr=[int(np.clip(bot(*e)-95,1400,1640)) for e in((0,520),(560,1080))]
        pr=[]; used=[SAME.get(hero,"")]
        while len(pr)<(2 if hero=="asli" else 4):
            n,tn=POOL[c%len(POOL)]; c+=1
            if n in used or n in last[-4:]: 
                POOL.append(POOL.pop((c-1)%len(POOL))) if 0 else None
                if c%len(POOL)==0: last=[]
                continue
            used.append(n); pr.append((n,"b" if hero=="asli" else tn))
        last=[n for n,_ in pr]; bxs=[p7.TL,p7.TR,(-60,yl,520,yl+500),(560,yr,1140,yr+500)]; rr=[-1.8,1.6,1.5,-1.6]
        out.append((0. if k==0 else t0,d,(g,"rp"[k%2]),(hero,(105,330,975,1320) if song else p7.HB,(-1.1,1.)[k%2],fh),[(n,tn,bxs[q],rr[q]*(1 if s else -1)) for q,(n,tn) in enumerate(pr)],bx))
    return out
SC=build()
@lru_cache(None)
def first(n): return raw(n)[0] if n in p4.PIC else frames(f"work/c9/{n}.mp4",0,1,"scale=1080:1920")[0][14:-14,10:-10]
def box(im,w,h,fh):
    H_,W_=im.shape[:2]; s=540/W_; x,y,q=[z/s for z in p4.face(cv2.resize(im,None,fx=s,fy=s))]; ch=min(q/fh,H_,W_*h/w); cw=ch*w/h; c2=max(min(cw,2*x,2*(W_-x)),cw*.8); ch*=c2/cw; cw=c2
    return int(np.clip(x-cw/2,0,W_-cw)),int(np.clip(y-ch*.46,0,H_-ch)),int(cw),int(ch)
@lru_cache(None)
def still(n,k,w,h,fh=.44): im=first(n); x,y,cw,ch=box(im,w,h,fh); return p4.tone(cv2.resize(im[y:y+ch,x:x+cw].astype(np.float32),(w,h),interpolation=cv2.INTER_LANCZOS4 if cw<w else cv2.INTER_AREA),k)
@lru_cache(3)
def movie(n,w,h,fh):
    if n in p4.PIC: return still(n,"b",w,h,fh)[None]
    if n[0]=="y": return frames(f"work/c9/{n}.mp4",0,110 if n=="y17" else 56,f"scale={w}:{h}")
    x,y,cw,ch=(0,0,1060,1276) if n=="w21" else (0,120,1060,1276) if n=="i2" else box(first(n),w,h,fh); return frames(f"work/c9/{n}.mp4",0,200,f"scale=1080:1920,crop={cw}:{ch}:{x+10}:{y+14},scale={w}:{h}:flags=lanczos".replace("scale=1080:1920,","",1))
p7.ground.cache_clear()
@lru_cache(None)
def ground(n,k): p4.pic.cache_clear(); return p7.ground.__wrapped__(n,k)
def scene(f,k,i,dx=0,dy=0):
    """pieces of one collage; (dx,dy) is where the camera has it, nearer pieces travel a little further"""
    t=i/25; t0,_,g,(n,b,r,fh),pr,ph=SC[k]; u=max(0,t-t0); z=1+.010*u; calm=n=="asli"
    for q,(nm,tn,(x0,y0,x1,y1),ro) in enumerate(pr):
        w,h=x1-x0,y1-y0; a_,b_=poly(w,h,Q[(k+q)%3],70+10*k+q); a=still(nm,tn,w,h)*b_+np.float32([253,249,241])*(1-b_); p=1.04+.05*(q%2)
        lay(f,a,a_,(x0+x1)/2+dx*p,(y0+y1)/2+dy*p-4*u*(1 if q>1 else -1),ro+.2*u,.36)
    x0,y0,x1,y1=b; w,h=x1-x0,y1-y0; S=movie(n,w,h,fh); im=S[min(int(u*25+1e-3),len(S)-1)].astype(np.float32)
    if n not in p4.PIC: im=np.clip(p4.tone(im,"c")*np.float32(FIX.get(n,(1,1,1))),0,255)
    a_,b_=poly(w,h,Q[(k+1)%3],40+k); a=im*b_+np.float32([253,249,241])*(1-b_); m=(int(w*z)//2*2,int(h*z)//2*2); lay(f,cv2.resize(a,m),cv2.resize(a_,m),540+dx*1.16,(y0+y1)/2+dy*1.16,r,.42)
    for j,(s,gr,ts,(x0,y0,x1,y1),r) in enumerate(ph):
        if t<ts-.08: continue
        e=back((t-ts+.12)/.24); a,al=p4.sheet(s,gr,x1-x0,y1-y0,31*k+j+3); c=1+.10*(1-e)      # paper laid down under the word
        if c>1.003: m=(int((x1-x0)*c),int((y1-y0)*c)); a,al=cv2.resize(a,m),cv2.resize(al,m)
        lay(f,a,al*float(min(1,e*1.25)),(x0+x1)/2+dx*1.26,(y0+y1)/2+dy*1.26,r+1.2*(1-e),.42*float(e))
def gr_(k): g=ground(*SC[k][2]); return g*.62 if SC[k][3][0]=="asli" else g
TD=.60
ez=lambda x: (lambda c: 4*c*c*c if c<.5 else 1-(-2*c+2)**3/2)(min(max(x,0),1))
def comp(i):
    """one long wall of paper: the camera glides from collage to collage across a torn seam, with motion blur"""
    t=i/25; k=max(j for j,s in enumerate(SC) if t>=s[0]-1e-3); t0,d=SC[k][:2]; x=(t-t0+.04)/TD
    if k and x<1:
        L=W if d in "rl" else H; e=ez(x); sp=(ez(x+.5*.04/TD)-ez(x-.5*.04/TD))*L; sg=1 if d in "rb" else -1; o=sg*(1-e)*L; p=o-sg*L; D=lambda q:(q,0) if d in "rl" else (0,q)
        A_,B_=[cv2.warpAffine(gr_(z),np.float32([[1,0,D(q)[0]],[0,1,D(q)[1]]]),(W,H),borderMode=cv2.BORDER_REFLECT_101) for z,q in ((k-1,p),(k,o))]
        a,b=lead("r" if d in "rl" else "b",300+k); l=(np.arange(L)[None]-o if sg>0 else (L-1+o)-np.arange(L)[None])                      # distance behind the seam
        m1=np.clip(l-a[:,None]+18,0,1).astype(np.float32); m2=np.clip(l-b[:,None]+18,0,1).astype(np.float32); m1,m2=[(q if d in "rl" else q.T)[...,None] for q in (m1,m2)]
        f=A_*(1-m1)+(B_*m2+np.float32([253,249,241])*(1-m2))*m1; f=f.astype(np.float32); scene(f,k-1,i,*D(p)); scene(f,k,i,*D(o))
        n=int(sp*.55)|1
        if n>1: q=np.hanning(2*(n//2)+5)[1:-1].astype(np.float32); q/=q.sum(); o1=np.ones(1,np.float32); f=cv2.sepFilter2D(f,-1,*((q,o1) if d in "rl" else (o1,q)),borderType=cv2.BORDER_REPLICATE)      # soft shutter: letters smear, never double
    else: f=gr_(k).copy(); scene(f,k,i)
    lay(f,*p4.tag(),540,176,0,.3); f+=GR[...,None]; return f.clip(0,255).astype(np.uint8)
if __name__=="__main__": main(comp,N,"reel" if sys.argv[1]=="seg" else "R"+sys.argv[2])
