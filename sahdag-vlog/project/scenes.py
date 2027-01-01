"""v5: the v1/v2 design with plainer texts, eased shot changes and three meme cutaways"""
from engine import *
import engine
from film import trans
from trend import memeclip,K
import random
R='#E5262B'; GOLD='#F6C453'; ICE='#CFE8F5'
def pov(t,size=54): return text(t,'inter',size,'#111',box='#FFFFFF',lh=1.25)
def meme(t,size=92,col='white'): return text(t,'anton',size,col,stroke=7,lh=1.2)
def stamp(t): return text(t,'mono',38,'#FFFFFF',stroke=4,tr=2)
S=[]
GR['low']=(lut(.12,.56),1.05)     # IMG_9216/17/19 are very dark
EASE={'whip':('push',11),'punch':('zoom',9),None:('dis',10),'cut':('dis',0)}
def eased(s):          # blend from the held last frame of the outgoing shot (durations, and so the sound sync, unchanged)
    prev=None
    def run(only=None):
        last=None; i=0
        for sh in s.shots:
            tr=sh.tr; sh.tr=None; kind,n=EASE[tr]
            for j,fr in enumerate(sh.render()):
                cur=fr.copy()
                if last is not None and j<n and not sh.k.get('rev'): fr=trans(last,fr,kind,(j+1)/(n+1)).copy()
                for o in s.ov: fr=o(fr,i/FPS)
                yield fr
                i+=1
            sh.tr=tr; last=cur
    return run
class Meme:            # full-screen meme cutaway with the Scene interface
    shots=[]
    def __init__(s,name,src,dur,sp=1.,ss=0,z=(1,1.05)): s.name=name; s.dur=round(dur*FPS)/FPS; s.c=K('@'+src,ss,dur,sp=sp); s.z=z
    def render(s):
        n=round(s.dur*FPS)
        for i,fr in enumerate(memeclip(s.c,0,n)): yield zoom(fr,s.z[0]+(s.z[1]-s.z[0])*i/n).copy()
# 1 HOOK ------------------------------------------------------------------
S.append(Scene('hook',[Shot('IMG_9212',11.9,2.4,z=(1.05,1.12),c=(.45,.5),g='party')],[
  spr(pov('Yeni ili Şahdağda\nsakit qarşılayacaqdım'),540,330,-1)]))
# 2 FREEZE ----------------------------------------------------------------
def circle(fr,t):
    u=eo((t-.55)/.35)
    if t<.55: return fr
    o=fr.copy(); cv2.ellipse(o,CIRC[0],CIRC[1],-8,-90,-90+int(375*u),(255,255,255),11,cv2.LINE_AA); return o
CIRC=((408,795),(180,225))
def bw(k=.9):
    def f(fr,t):
        y=cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); return cv2.addWeighted(y,k,fr,1-k,-12)
    return f
S.append(Scene('freeze',[Shot('IMG_9212',14.3,3.3,z=(1.12,1.24),c=(.42,.4),g='party',freeze=True)],[bw(),circle,flash(0,.2),
  spr(text('*record scratch*','mono',40,'#FFFFFF'),540,300,.1),
  spr(meme('YEP. THAT’S ME.',120),540,1290,.6,anim='slam',d=.16),
  spr(text('13 saat əvvəl hər şey\nplan üzrə gedirdi','inter',52,'white',stroke=5,lh=1.3),540,1450,1.5)]))
# 3 REWIND ----------------------------------------------------------------
def vhs(fr,t):
    k=int(t*FPS); rng=np.random.default_rng(k)
    fr=np.stack([np.roll(fr[...,0],9,1),fr[...,1],np.roll(fr[...,2],-9,1)],2)
    for _ in range(6):
        y=int(rng.integers(0,H-90)); h=int(rng.integers(8,80)); fr[y:y+h]=np.roll(fr[y:y+h],int(rng.integers(-160,160)),1)
    y=int((t*1500)%H); fr[y:y+26]=(fr[y:y+26]*.4+150).clip(0,255).astype(np.uint8); fr[::4]=(fr[::4]*.7).astype(np.uint8)
    return fr
def clock(fr,t):
    m=int(24*60+5-eo(t/1.25)*(24*60+5-648)); s=text(f'{m//60%24:02d}:{m%60:02d}','mono',210,'white',tr=-4); return blit(fr,s,540,960)
S.append(Scene('rewind',[Shot(a,b,.233,2.5,g=g,rev=True) for a,b,g in [('IMG_9211',4.2,'party'),('IMG_9208',4,'party'),('IMG_8541',21.5,'party'),('IMG_9198',2,'nat'),('IMG_9193',3.3,'bright'),('IMG_9190',4,'nat')]],
  [vhs,clock,spr(text('⏪ 13 SAAT ƏVVƏL','mono',58,'white',tr=2),540,1160,-1)]))
# 4 CINEMA ----------------------------------------------------------------
def aftertitle(t): return text(t,'playi',74,'#FFFFFF')
CB=load('cinema.png',900)
S.append(Scene('cinema',[Shot('dam_1051231768C03D5F15',1.2,2.7,z=(1.06,1.14),g='cine'),Shot('IMG_9171',4.6,1.3,z=(1.08,1.1),g='cine'),Shot('IMG_9178',.2,2.7,z=(1.06,1.2),c=(.5,.45),g='cine',freeze=True)],
 [bars(),spr(text('31 DEKABR · 10:48','mono',36,ICE,tr=5),540,770,.25,2.7,'fade',d=.5),
  spr(text('ŞAHDAĞ','play',200,'#FFFFFF',tr=14),540,900,.35,2.7,'drift',d=.6),
  spr(text('bir qış nağılı','playi',66,ICE),540,1040,.9,2.7,'fade',d=.5),
  spr(aftertitle('Sakitlik.'),540,1330,2.8,4.0,'fade'),spr(aftertitle('Hüzur.'),540,1330,4.1,5.2,'fade'),
  flash(5.3,.18),spr(CB,540,900,5.3,99,'slam',d=.16),spr(meme('ABSOLUTE CINEMA',128),540,1310,5.42,99,'slam',d=.16)]))
# 5 REALITY ---------------------------------------------------------------
def win(title,body,b1,b2,hot=False):
    w,h=800,350; im=Image.new('RGBA',(w,h),'#ECE9D8'); d=ImageDraw.Draw(im)
    for i in range(62): d.line((0,i,w,i),fill=(int(10+i*.5),int(80+i*.9),int(225-i*.5)))
    d.rectangle((0,0,w-1,h-1),outline='#0A3FC2',width=5); d.text((22,31),title,font=font('inter',32),fill='white',anchor='lm')
    d.rounded_rectangle((w-58,10,w-14,52),6,fill='#E0462B',outline='white',width=2); d.text((w-36,31),'×',font=font('interx',36),fill='white',anchor='mm')
    d.ellipse((40,106,128,194),fill='#E0362B',outline='white',width=4)
    d.line((64,130,104,170),fill='white',width=11); d.line((104,130,64,170),fill='white',width=11)
    d.multiline_text((158,104),body,font=font('inter',36),fill='#111',spacing=12)
    for i,(x,b) in enumerate([(130,b1),(440,b2)]):
        on=hot and i==1; d.rounded_rectangle((x,258,x+240,318),8,fill='#BFD7FF' if on else '#F7F6F0',outline='#0A3FC2',width=5 if on else 2); d.text((x+120,288),b,font=font('inter',30),fill='#111',anchor='mm')
    return np.array(im)
w1=win('yuxu.exe','Yuxu tapılmadı.\nSon uğurlu yuxu: dünən','Yenidən','Ləğv et'); w2=win('yuxu.exe','Yuxu tapılmadı.\nSon uğurlu yuxu: dünən','Yenidən','Ləğv et',True)
CUR=Image.new('RGBA',(90,120),(0,0,0,0)); ImageDraw.Draw(CUR).polygon([(6,4),(6,92),(28,72),(44,108),(60,100),(44,66),(74,66)],fill='white',outline='black',width=5); CUR=np.array(CUR)
def cursor(fr,t):
    if t<.35: return fr
    u=eo((t-.35)/.5); return blit(fr,CUR,900-u*201,1640-u*249,.85 if .88<t<1.0 else 1)
S.append(Scene('reality',[Shot('IMG_9184',1.0,3.7,1,z=(1.0,1.13),c=(.35,.52),g='bright')],
 [spr(text('REALLIQ','anton',150,'white',stroke=7),540,300,.05,anim='slam',d=.15),spr(stamp('15:33 · OTEL OTAĞI'),540,415,.3,anim='fade'),
  spr(w1,480,1225,0,.93,'none',out=.001),spr(w2,480,1225,.93,99,'none'),cursor]+
  [spr(w1,520+i*36,1395+i*62,1.15+i*.13,99,d=.1,sc=.8) for i in range(6)]))
# 6 HAIR ------------------------------------------------------------------
def prog(fr,t):
    if t<.5: return fr
    u=min(.99,eo((t-.5)/.5)*.99 if t<1.0 else .99); x0,y0,w,h=130,1330,820,58
    o=fr.copy(); cv2.rectangle(o,(x0-60,y0-150),(x0+w+60,y0+h+50),(15,15,18),-1); fr=cv2.addWeighted(o,.72,fr,.28,0)
    cv2.rectangle(fr,(x0,y0),(x0+w,y0+h),(255,255,255),5); cv2.rectangle(fr,(x0+11,y0+11),(x0+11+int((w-22)*u),y0+h-11),(255,77,141),-1)
    lab=['5 dəqiqə','40 dəqiqə','2 saat','∞'][min(3,int(max(0,t-1.0)/.38))]
    return blit(fr,text(f'Hazırlıq {int(u*100)}%  ·  qalıb: {lab}','inter',46,'white',shadow=False),540,y0-65)
SK=load('skel.jpg',330,border=12)
S.append(Scene('hair',[Shot('IMG_9185',.2,2.7,z=(1.02,1.1),c=(.5,.5),g='bright',tr='whip')],
 [spr(pov('“5 dəqiqəyə hazırıq”'),540,330,.05),prog]))
S.append(Meme('eternity','hours_0',1.8))
# 7 MUD -------------------------------------------------------------------
PK=load('pika.jpg',470,crop=(0,760,1893,1893),border=12)
def shift(f,d): return lambda fr,t: f(fr,t+d)
def panelstats(fr,t):
    if t<3.75 or t>=5.55: return fr
    u=eo((t-3.75)/.2); x=int(60-(1-u)*900); y=1130
    im=CARD(t-3.75); return blit(fr,im,x+480,y+190)
def CARD(t):
    im=Image.new('RGBA',(960,430),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((3,3,957,427),26,fill=(22,14,26,232),outline=GOLD,width=6)
    d.text((40,62),'GECƏYƏ HAZIRLIQ',font=font('anton',72),fill='white',anchor='lm'); d.text((920,62),'16:53',font=font('osw',46),fill=GOLD,anchor='rm')
    for i,(n,v,c) in enumerate([('Saç',100,'#FF4D8D'),('Əhval',60,'#6FD3FF'),('Ayaqqabı',2,'#9B6A3C')]):
        y=158+i*88; d.text((40,y),n,font=font('inter',40),fill='white',anchor='lm'); u=eo((t-.2-i*.15)/.35)
        d.rounded_rectangle((400,y-18,800,y+18),9,fill='#3A2D40'); d.rounded_rectangle((400,y-18,400+max(20,int(400*v/100*u)),y+18),9,fill=c); d.text((920,y),f'{int(v*u)}',font=font('interx',42),fill='white',anchor='rm')
    return np.array(im)
def bolt(fr,t):
    for a in (5.75,5.95):
        if a<=t<a+.1: fr=cv2.addWeighted(fr,.45,np.full_like(fr,(225,235,255)),.55,0)
    return fr
S.append(Scene('mud',[Shot('IMG_9189',2.75,1.5,z=(1,1.05),g='nat',tr='whip'),Shot('IMG_9190',.95,1.9,.75,z=(1,1.1),c=(.5,.7),g='nat',tr='punch')],
 [spr(pov('Qar gözləyirdim'),540,300,.05,1.5),
  spr(text('PALÇIQ','anton',230,'#8A5A2B',stroke=12,scol='white'),540,370,1.6,99,'slam',d=.15,rot=3),spr(text('QAR ƏVƏZİNƏ','anton',100,'white',stroke=8),540,590,1.85,99,'slam',d=.15,rot=3)]))
S.append(Meme('huhcat','huhA',1.6))
S.append(Scene('mud2',[Shot('IMG_9190',3.6,.35,g='nat',tr='whip'),Shot('IMG_9190',4.75,1.8,.55,z=(1,1.06),c=(.5,.3),g='nat'),Shot('IMG_9190',8.3,2.0,.8,z=(1,1.08),c=(.5,.35),g='nat',tr='punch')],
 [shift(panelstats,3.4),shift(bolt,3.4),spr(text('THOR','anton',230,'#F2F5FA',stroke=6,scol='#27364A',tr=18),540,1370,2.35,99,'slam',d=.16),spr(text('ÇƏKİC EVDƏ QALIB','anton',92,GOLD,stroke=6),540,1555,2.65,99,'slam',d=.16)]))
# 8 HORROR ----------------------------------------------------------------
S.append(Scene('horror',[Shot('dam_16591060BF955CEC96',4.4,2.5,z=(1.05,1.12),g='horror'),Shot('dam_16591060BF955CEC96',9.55,.9,z=(1.1,1.35),c=(.52,.5),g='face')],
 [bars(230,0,.01),bar_scrim(620,1240,.6,.2,2.5),spr(text('REAL HADİSƏLƏR ƏSASINDA','mono',34,'#D8DEE2',tr=4),540,760,.2,2.4,'fade',d=.4),
  spr(text('AVTOBUSU\nGÖZLƏYƏNLƏR','play',118,'#FF3038',tr=4),540,930,.7,2.45,'drift',d=.5),
  spr(text('Orda kimsə var?..','playi',66,'#E8E8E8'),540,1470,2.55,99,'fade')]))
# 9 BUS -------------------------------------------------------------------
TF=load('fine.jpg',640,crop=(0,0,580,282),border=12)
S.append(Scene('bus',[Shot('IMG_9192',2.25,2.9,z=(1,1.1),c=(.45,.35),g='bright',tr='punch'),Shot('IMG_9193',2.35,2.2,z=(1,1.06),g='bright',tr='whip')],
 [spr(pov('Avtobus gəldi.\nBizimkilər, sanki təyyarə enib:'),540,300,.05,2.9)]+
  [spr(text('👏','inter',170),x,y,a,2.9,rot=r,wob=9) for x,y,a,r in [(200,1380,.5,14),(520,1470,.85,-8),(840,1370,1.2,10)]]+
 [spr(meme('EVERYTHING IS FINE',104),540,235,2.95,99,'slam',d=.15),spr(TF,540,1560,3.2,99,'up',rot=-3)]))
S.append(Scene('ride',[Shot('IMG_9194',5.55,1.6,z=(1.04,1.1),g='nat')],[spr(pov('Ekskursiya daxildir'),540,300,.1),spr(stamp('17:06 · MƏNZƏRƏ'),540,425,.25,anim='fade')]))
# 10 GLOW UP --------------------------------------------------------------
PO=load('pooh.png',860,border=12)
PD=Image.fromarray(PO); _d=ImageDraw.Draw(PD); _d.multiline_text((625,170),'16:53\npalçıqda',font=font('interx',62),fill='#111',anchor='mm',align='center'); _d.multiline_text((625,475),'19:03\nsmokinqdə',font=font('interx',62),fill='#111',anchor='mm',align='center'); PO=np.array(PD)
S.append(Scene('glow',[Shot('IMG_9197',.05,1.6,.85,z=(1.22,1.27),c=(.45,.1),g='nat',tr='punch'),Shot('IMG_9198',1.2,2.5,.8,z=(1.12,1.3),c=(.5,.06),g='cine',tr='punch'),Shot('IMG_9198',4.0,1.7,1,z=(1.28,1.33),c=(.5,.06),g='nat',tr='whip')],
 [flash(0,.3),spr(meme('2 SAAT SONRA',150),540,265,.1,1.6,'slam',d=.15),
  bar_scrim(1290,1660,.65,1.6,4.1),bars(200,1.6,.2,4.1),spr(text('PEAKY BLINDERS','play',104,'#FFFFFF',tr=6),540,1420,1.8,4.1,'fade'),spr(text('QUSAR FİLİALI','mono',52,GOLD,tr=10),540,1545,2.3,4.1,'fade'),
  spr(PO,540,1480,4.15,99,'up',sc=.92)]))
# 11 STAGE ----------------------------------------------------------------
def boss(fr,t):
    if t<2.3: return fr
    u=eo((t-2.3)/.35); x0,x1,y=130,950,1500
    cv2.rectangle(fr,(x0-6,y-6),(x1+6,y+40),(240,225,190),-1); cv2.rectangle(fr,(x0,y),(x1,y+34),(25,8,8),-1); u*=1-.9*min(1,max(0,t-2.7)/1.6); cv2.rectangle(fr,(x0,y),(x0+int((x1-x0)*u),y+34),(190,20,28),-1)
    return blit(fr,text('SƏS TELLƏRİ','play',62,'#F3E6C8',tr=3),540,y-70)
S.append(Scene('stage',[Shot('IMG_8541',10.0,2.3,z=(1.1,1.2),c=(.5,.4),g='party',tr='whip'),Shot('IMG_8541',21.6,2.4,z=(1,1.08),c=(.5,.4),g='party',tr='punch')],
 [spr(pov('Anam: “oğlum həkim olacaq”'),540,300,.05,2.3),spr(meme('OĞLU:',130),540,450,.8,2.3,'slam',d=.15),spr(stamp('22:48 · SƏHNƏ'),540,290,2.4,99,'fade'),boss]))
# 12 MIDNIGHT -------------------------------------------------------------
CD=[spr(text(n,'anton',620,'white',stroke=10),540,960,i*.5,i*.5+.5,'slam',d=.14,out=.05) for i,n in enumerate('321')]
def notif(t,s,ic,col):
    im=Image.new('RGBA',(960,170),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,959,169),42,fill=(245,245,248,240)); d.rounded_rectangle((28,32,134,138),26,fill=col)
    g=emoji(ic,70); im.alpha_composite(g,(81-g.width//2,50)); im=np.array(im)
    im=blit_rgba(im,text(t,'interx',42,'#111',shadow=False,align='l'),160-30,14); return blit_rgba(im,text(s,'inter',37,'#444',shadow=False,align='l'),160-30,76)
def blit_rgba(a,b,x,y):
    A=Image.fromarray(a); t=Image.new('RGBA',A.size,(0,0,0,0)); t.paste(Image.fromarray(b),(x,y-18)); return np.array(Image.alpha_composite(A,t))
N=[notif('Xalam','14 buraxılmış zəng','📞','#34C759'),notif('AİLƏ 🌹🌹🌹','87 yeni mesaj (hamısı gül şəkli)','💬','#25B35A'),notif('Naməlum nömrə','Yeni ilin mübarək! (bu kimdir?)','❓','#8E8E93')]
S.append(Scene('midnight',[Shot('IMG_9210',7.4,1.5,1,z=(1,1.12),c=(.55,.55),g='party'),Shot('IMG_9209',.55,2.2,1,z=(1.1,1.2),c=(.5,.55),g='dark'),Shot('IMG_9208',3.0,2.8,1,z=(1.25,1.3),c=(.75,.5),g='party',tr='whip'),Shot('IMG_9210',10.35,2.3,.95,z=(1,1.08),c=(.3,.6),g='party',tr='punch')],
 CD+[flash(1.5,.35),spr(text('2027','play',300,GOLD,tr=6),540,520,1.55,3.7,'drift',d=.25),spr(text('Yeni iliniz mübarək!','playi',84,'#FFFFFF'),540,725,1.8,3.7,'fade'),
  spr(pov('00:01. Bütün nəsil eyni anda:'),540,290,3.75,6.5)]+[spr(n,540,1300+i*188,4.15+i*.42,6.5,'up',sc=.98) for i,n in enumerate(N)]+
 [spr(meme('2027-DƏ HƏR ŞEY DƏYİŞƏCƏK',88),540,300,6.55,99,'slam',d=.15),spr(text('bazar ertəsindən','inter',54,'white',stroke=5,lh=1.28),540,1560,7.0)]))
S.append(Scene('floor',[Shot('IMG_9213',2.3,1.5,z=(1,1.07),c=(.6,.6),g='party')],[spr(stamp('00:06 · RƏQS MEYDANÇASI'),540,290,.15,99,'fade')]))
# 13 DANCE ----------------------------------------------------------------
def aura(fr,t):
    if not 2.6<=t<4.7: return fr
    v=int(eo((t-2.6)/1.5)*10000); return blit(fr,text(f'AURA +{v}','anton',150,'#7CFFB2',stroke=8),540,330,1+.04*math.sin(t*20))
MP=load('monkey.jpg',620,crop=(10,285,915,765),border=12)
def gta(fr,t):
    if t<7.3: return fr
    y=cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); return cv2.addWeighted(y,.45,fr,.55,-8)
# one real take, kept in sync; reframes sit on the beat of the live song (.445 s), jumps join at the same song phase
d9=lambda ss,n,z,c,tr='cut': Shot('IMG_9212',ss,n/30,z=z,c=c,g='party',tr=tr)
S.append(Scene('dance',[d9(17.35,67,(1,1.06),(.55,.3)),d9(23.12,80,(1,1.07),(.4,.5),'punch'),d9(25.79,80,(1.3,1.37),(.45,.45)),d9(28.457,54,(1.03,1.09),(.45,.5)),d9(30.257,53,(1.24,1.32),(.4,.35)),
  d9(32.023,40,(1.55,1.62),(.95,.5)),d9(33.357,40,(1,1.05),(.5,.5)),d9(34.69,66,(1,1.2),(.85,.35)),d9(37.79,80,(1.06,1.14),(.45,.5),'punch'),d9(40.457,67,(1,1.04),(.5,.3)),
  Shot('IMG_9211',4.4,2.3,.75,z=(1,1.1),c=(.5,.4),g='party',tr='punch')],
 [spr(pov('“Yox, mən toyda oynamıram”'),540,290,.05,4.85),spr(meme('MƏN:',140),540,445,1.0,4.85,'slam',d=.15),
  spr(meme('3 DƏQİQƏ SONRA',130),540,300,4.95,7.5,'slam',d=.15),spr(meme('HƏLƏ DƏ OYNAYIR',130),540,300,9.4,11.1,'slam',d=.15),
  spr(pov('Şahidlər:'),540,290,11.13,13.75),
  spr(meme('I DON’T KNOW THIS MAN',96),540,290,13.88,15.95,'slam',d=.15),spr(MP,400,1480,14.2,15.95,'up',rot=3),
  flash(16.0,.15,peak=.6),spr(meme('DAYANMIR',160),540,300,16.05,18.6,'slam',d=.15),spr(meme('SÜBUT SİLİNİR',130),540,300,19.5,20.9,'slam',d=.15),
  lambda fr,t: gta(fr,t-13.8),spr(text('SAĞ ÇIXDIQ','anton',148,'#F5B82E',stroke=9),540,1330,21.4,99,'slam',d=.2),spr(text('HAMIMIZ, TƏXMİNƏN','anton',88,'white',stroke=7),540,1490,21.7,99,'fade')]))
# 14 HOME -----------------------------------------------------------------
def batt():
    im=Image.new('RGBA',(820,370),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,819,369),54,fill=(44,44,48,238))
    d.text((410,78),'Sosial batareya: 1%',font=font('interx',52),fill='white',anchor='mm'); d.text((410,148),'Söhbət rejimi söndürüldü',font=font('inter',36),fill='#C9C9CE',anchor='mm')
    d.rounded_rectangle((300,195,500,265),16,outline='white',width=6); d.rounded_rectangle((506,215,518,245),4,fill='white'); d.rounded_rectangle((311,206,326,254),4,fill='#FF3B30')
    d.text((410,318),'Məni evə aparın',font=font('inter',42),fill='#4DA3FF',anchor='mm'); return np.array(im)
def fade(a,b):
    def f(fr,t): return fr if t<a else (fr*max(0,1-(t-a)/(b-a))).astype(np.uint8)
    return f
S.append(Scene('leave',[Shot('IMG_9217',.8,1.2,.78,z=(1.03,1.08),g='low')],[spr(stamp('01:11 · GECƏ BİTDİ'),540,270,.1,99,'fade')]))
S.append(Scene('night',[Shot('IMG_9216',2.75,2.5,1.1,z=(1,1.06),c=(.55,.6),g='low')],[spr(pov('Komandanın son vəziyyəti:'),540,300,.15)]))
S.append(Scene('batt',[Shot('IMG_9218',.55,2.3,.85,z=(1,1.06),g='dark',tr='punch')],[spr(stamp('01:18 · GERİ YOL'),540,270,.05,99,'fade'),spr(batt(),540,1620,.5,99)]))
S.append(Meme('kitten','tired_0',2.2,1.35,.2))
S.append(Scene('home',[Shot('IMG_9215',.5,2.0,1,z=(1.06,1.1),g='night'),Shot('IMG_9219',3.35,1.8,z=(1.15,1.2),c=(.5,.72),g='low'),Shot('IMG_9227',.6,4.2,1,z=(1.1,1.2),c=(.5,.55),g='night')],
 [bars(230,0,.01),spr(aftertitle('Yeni il.'),540,1330,.2,1.95,'fade'),spr(aftertitle('Yeni yol.'),540,1330,2.15,3.75,'fade'),spr(aftertitle('Yeni mən.'),540,700,3.9,5.4,'fade'),spr(aftertitle('Sabahdan.'),540,700,5.5,7.7,'fade'),
  spr(text('DIRECTED BY','mono',34,ICE,tr=8),540,1290,6.1,7.7,'fade'),spr(text('YUXUSUZLUQ','play',104,'white',tr=8),540,1390,6.2,7.7,'fade'),fade(7.45,7.95)]))
OFF={}; _t=0
for s in S: OFF[s.name]=_t; _t+=s.dur
TOTAL=_t
