import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FB='fonts/fira-sans-condensed/package/900Black_Italic/FiraSansCondensed_900Black_Italic.ttf'
S=2
DARK=(42,10,8,255); CRM_T=(255,244,214); CRM_B=(246,214,160); ORG=(228,86,40,255)
def track_text(txt,f,tr):
    # returns list of (char,x) with tracking tr (px at S scale)
    x=0;out=[]
    for i,ch in enumerate(txt):
        out.append((ch,x)); x+=f.getlength(ch)+tr
        if i+1<len(txt): x+=f.getlength(txt[i:i+2])-f.getlength(ch)-f.getlength(txt[i+1])  # kerning
    return out,x-tr
def fit(txt,maxw,start,tr_em=-0.025):
    s=start
    while True:
        f=ImageFont.truetype(FB,s*S); _,w=track_text(txt,f,tr_em*s*S)
        if w<=maxw*S or s<40: return f,s,w
        s-=2
def text_layer(size,txt,f,tr,x0,y0,fill_grad,stroke,extr,dark=DARK):
    """draw text with extrusion+stroke onto new RGBA layer; fill gradient vertical"""
    W,H=size
    chars,w=track_text(txt,f,tr)
    asc,desc=f.getmetrics()
    sh=Image.new('L',size,0); d=ImageDraw.Draw(sh)
    for k in range(0,extr+1,1):
        for ch,x in chars: d.text((x0+x+k*0.75,y0+k),ch,font=f,fill=255,stroke_width=stroke)
    fillm=Image.new('L',size,0); d2=ImageDraw.Draw(fillm)
    for ch,x in chars: d2.text((x0+x,y0),ch,font=f,fill=255)
    lay=Image.new('RGBA',size,(0,0,0,0))
    lay.paste(Image.new('RGBA',size,dark),(0,0),sh)
    if fill_grad is None: return lay
    top,bot=fill_grad
    g=np.zeros((H,W,4),np.uint8)
    ys=np.clip((np.arange(H)-(y0+asc*0.25))/(asc*0.85),0,1)[:,None]
    for c in range(3): g[...,c]=(top[c]*(1-ys)+bot[c]*ys).astype(np.uint8)
    g[...,3]=255
    lay.paste(Image.fromarray(g),(0,0),fillm)
    return lay
def jag_poly(x0,y0,x1,y1,rng,amp,step):
    pts=[]
    x=x0
    while x<x1: pts.append((x,y0+rng.uniform(-amp,amp))); x+=step*rng.uniform(0.6,1.4)
    y=y0
    while y<y1: pts.append((x1+rng.uniform(-amp,amp),y)); y+=step*rng.uniform(0.6,1.4)
    x=x1
    while x>x0: pts.append((x,y1+rng.uniform(-amp,amp))); x-=step*rng.uniform(0.6,1.4)
    y=y1
    while y>y0: pts.append((x0+rng.uniform(-amp,amp),y)); y-=step*rng.uniform(0.6,1.4)
    return pts
def make_headline(l1,l2,l3,w=1080,h=760,big_fill=None,l3_fill=None,strip_fill=(252,236,206,255),strip_text=(50,14,10,255),burst=ORG,dotc=(150,38,18,255),maxw=840,rot=3.0,show_burst=True):
    big_fill=big_fill or (CRM_T,CRM_B); l3_fill=l3_fill or big_fill
    cx,cy=w//2,h//2
    size=(w*S,h*S); rng=np.random.default_rng(11)
    f1,s1,w1=fit(l1,maxw,170); f3,s3,w3=fit(l3,maxw+20,170); f2,s2,w2=fit(l2,740,130,-0.5/130)
    s_big=min(s1,s3); f1,_,w1=fit(l1,maxw,s_big); f3,_,w3=fit(l3,maxw+20,s_big)
    def ink(f,t):
        b=f.getbbox(t); return b[1]/S,b[3]/S   # top,bottom offsets from draw y (1x px)
    t1,b1=ink(f1,l1); t2,b2=ink(f2,l2); t3,b3=ink(f3,l3)
    gap=-4
    h1=b1-t1; h2=(b2-t2)+30; h3=b3-t3
    total=h1+gap+h2+gap+h3
    top=cy-total/2
    y_l1=top-t1
    sy0=top+h1+gap; sy1=sy0+h2
    y_l2=sy0+15-t2
    y_l3=sy1+gap-t3
    lh=h3; s2=None
    # ---- burst
    im=Image.new('RGBA',size,(0,0,0,0)); dr=ImageDraw.Draw(im)
    rx=max(w1,w3)/S/2+55; ry=total/2+80; bcy=cy
    N=24; pts=[]
    for i in range(N*2):
        ang=2*math.pi*i/(N*2)+rng.uniform(-0.03,0.03)
        k=(1.0+rng.uniform(0.05,0.30)) if i%2==0 else rng.uniform(0.80,0.88)
        pts.append(((cx+math.cos(ang)*rx*k)*S,(bcy+math.sin(ang)*ry*k)*S))
    if not show_burst: pts=[(0,0),(1,0),(1,1)]
    dr.polygon([(x+10*S,y+12*S) for x,y in pts],fill=DARK)
    dr.polygon(pts,fill=burst)
    mask=Image.new('L',size,0); ImageDraw.Draw(mask).polygon(pts,fill=255)
    dots=Image.new('L',size,0); dd=ImageDraw.Draw(dots); step=9*S
    for y in range(0,h*S,step):
        for x in range((y//step%2)*step//2,w*S,step):
            r=2.3*S; dd.ellipse((x-r,y-r,x+r,y+r),fill=170)
    dots=Image.fromarray(np.minimum(np.array(dots),np.array(mask)))
    im.paste(Image.new('RGBA',size,dotc),(0,0),dots)
    dr.polygon(pts,outline=DARK,width=7*S)
    # ---- text group (rotated slightly)
    tl=Image.new('RGBA',size,(0,0,0,0))
    tr1=-0.025*s_big*S
    for txt,f,wd,y in [(l1,f1,w1,y_l1),(l3,f3,w3,y_l3)]:
        lay=text_layer(size,txt,f,tr1,cx*S-wd/2,y*S,(CRM_T,CRM_B),9*S,11*S)
        tl.alpha_composite(lay)
    # strip
    pad=28; bx0=cx-w2/S/2-pad; bx1=cx+w2/S/2+pad; by0=sy0; by1=sy1
    poly=[(x*S,y*S) for x,y in jag_poly(bx0,by0,bx1,by1,rng,4,22)]
    st=Image.new('RGBA',size,(0,0,0,0)); sd=ImageDraw.Draw(st)
    sd.polygon([(x+8*S,y+10*S) for x,y in poly],fill=DARK)
    sd.polygon(poly,fill=strip_fill,outline=DARK,width=6*S)
    st.alpha_composite(text_layer(size,l2,f2,-0.5*S,cx*S-w2/2,y_l2*S,None,0,0,dark=strip_text))
    # z-order: l1 extrusion under strip? ref: strip sits between lines, overlapping l1 bottom slightly
    grp=Image.new('RGBA',size,(0,0,0,0))
    l3lay=text_layer(size,l3,f3,tr1,cx*S-w3/2,y_l3*S,l3_fill,9*S,11*S)
    l1lay=text_layer(size,l1,f1,tr1,cx*S-w1/2,y_l1*S,big_fill,9*S,11*S)
    grp.alpha_composite(l3lay); grp.alpha_composite(st); grp.alpha_composite(l1lay)
    grp=grp.rotate(rot,resample=Image.BICUBIC,center=(cx*S,bcy*S))
    im.alpha_composite(grp)
    im=im.resize((w,h),Image.LANCZOS)
    return np.array(im).astype(np.float32),bcy
if __name__=='__main__':
    a,b=make_headline('Sükan arxasında','kişilər qadınlara qarşı','aqressivdir? Niyə?')
    import cv2
    bg=np.full(a.shape[:2]+(3,),(150,170,200),np.float32); al=a[...,3:]/255
    cv2.imwrite('head_chk.png',(a[...,2::-1]*al+bg*(1-al)).astype(np.uint8)); print(b)
