import base64,html,os
from PIL import Image
S='/tmp/claude-0/s/941751227324/scratchpad/'
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
Image.open(S+'cover/c_29.6.png').convert('RGB').crop((14,18,706,1248)).save('radio.jpg',quality=92)
Image.open(S+'cover/m_2.4.png').convert('RGB').crop((14,330,706,1000)).save('foto.jpg',quality=92)
L=Image.open(S+'araz2/src/logo.png').convert('RGBA'); L=L.crop(L.getbbox()); L.save('logo_w.png')
K=Image.new('RGBA',L.size,(18,24,31,0)); K.putalpha(L.getchannel('A')); K.save('logo_k.png')
LW='data:image/png;base64,'+b64('logo_w.png'); LK='data:image/png;base64,'+b64('logo_k.png')
FF=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/ttf;base64,{b64(S+'araz2/fonts/'+f)})}}" for n,w,f in [('Osw',600,'Oswald-SemiBold.ttf'),('Osw',400,'Oswald-Regular.ttf'),('Int',400,'Inter-Regular.ttf'),('Int',600,'Inter-SemiBold.ttf')])
# day: (n, weekday, grid label, significance, what we post, format)   format '' = stories only
D=[
(1,'Cümə','Yeni il','Yeni il bayramı, qeyri-iş günü','“İlin ilk salamı”: dinləyicilərin səsli təbrikləri bir videoda, son kadrda Araz FM','Reel'),
(2,'Şənbə','Polad Həşimov','Qeyri-iş günü. General Polad Həşimovun doğum günü (1975)','Sadə, hörmətli xatirə postu. Musiqisiz, həştəqsiz','Post'),
(3,'Bazar','Sorğu','Bayram istirahəti','“2026 sənin üçün hansı mahnı idi?” Cavablar bazar ertəsi efirdə səslənir','Story'),
(4,'B.e.','Brayl günü','Qeyri-iş günü. Dünya Brayl günü. Cəlil Məmmədquluzadənin vəfatının 95 ili','“Gözünü yum, dinlə”: qara ekran, yalnız səslər. Radio gözlə yox, qulaqla görünür','Reel'),
(5,'Ç.a.','Əhməd Ağdamski','Opera müğənnisi Əhməd Ağdamskinin doğum günü (1884)','Səhnədə qadın rollarını oynayan kişi: Ağdamskinin hekayəsi 6 slaydda','Karusel'),
(6,'Çərş.','Mikayıl Müşfiq','Mikayıl Müşfiqin (1938) və bəstəkar Əfrasiyab Bədəlbəylinin (1976) anım günü','Aparıcı studiyada, işıqlar sönük, Müşfiqdən bir bənd oxuyur','Reel'),
(7,'C.a.','Efir arxası','Xüsusi gün yoxdur','“Mikrofon açılmazdan 60 saniyə əvvəl”: studiyada əslində nə baş verir','Reel'),
(8,'Cümə','Salam göndər','Elvis Preslinin (1935) və Devid Bouinin (1947) doğum günü','“Salam göndər” kampaniyasının birinci buraxılışı','Reel'),
(9,'Şənbə','Salatın Əsgərova','Jurnalist Salatın Əsgərovanın (1991) və şair Zəlimxan Yaqubun (2016) anım günü','Həmkardan həmkara: Salatın Əsgərovaya həsr olunmuş xatirə postu','Post'),
(10,'Bazar','Elza İbrahimova','Bəstəkar Elza İbrahimovanın doğum günü (1938). Gecə “Qızıl qlobus” mərasimi','“Bu melodiyanı kim yazıb?” Tanınmış mahnıların arxasındakı ad, efir arxivindən','Karusel'),
(11,'B.e.','Aygün Səmədzadə 60','Bəstəkar Aygün Səmədzadənin 60 illik yubileyi. Filarmoniyada “Əbülfət Əliyev 100”','Yubiley təbriki: bəstəkarla qısa müsahibə və ya aparıcının seçdiyi üç mahnı','Reel'),
(12,'Ç.a.','Bilet uduşu','Şənbə konserti öncəsi','Bilet uduşu: “Kiminlə gedərdin? Şərhdə işarələ”. Tərəfdaşlıq razılaşdırılmalıdır','Post'),
(13,'Çərş.','Köhnə Yeni il','Köhnə Yeni il axşamı','“Yolkanı yığmısan?” Hə / yox sorğusu və dinləyici fotoları','Story'),
(14,'C.a.','3 saniyə','Xüsusi gün yoxdur','“3 saniyəyə tanı”: aparıcılar mahnını ilk 3 saniyədən tapır, izləyici də yarışır','Reel'),
(15,'Cümə','Salam göndər','Nəbi Xəzrinin vəfatının 20 ili','“Salam göndər”, ikinci buraxılış: xaricdə oxuyan tələbələr','Reel'),
(16,'Şənbə','Rafet El Roman','Heydər Əliyev Sarayında Rafet El Roman konserti (16 və 17 yanvar)','Konsertdən canlı kadrlar, zaldan bir sual: “Bu mahnı kimi yadına salır?”','Story'),
(17,'Bazar','Qar günü','Dünya qar günü. “Australian Open” başlayır (17–31 yanvar)','“Pəncərəndən nə görünür?” Bölgələrdən dinləyici fotoları: Şahdağ, Naxçıvan, Lənkəran','Karusel'),
(18,'B.e.','Tahir Əkbər','Heydər Əliyev Sarayında “Tahir Əkbər 80” konserti. Bəstəkar Cövdət Hacıyevin vəfatının 25 ili','Tahir Əkbər mahnıları ilə böyüyənlər: üç nəsil, eyni nəqarat. Hüzn gününə qədər son əyləncəli paylaşım','Reel'),
(19,'Ç.a.','Sakit rejim','20 Yanvar ərəfəsi','Reklam və əyləncə dayanır. Axşam yalnız bir şam və ya qərənfil kadrı','Story'),
(20,'Çərş.','20 YANVAR','Ümumxalq Hüzn Günü, qeyri-iş günü. Faciənin 37-ci ildönümü','Bir post, bir cümlə. Ətraflı qayda 11-ci slayddadır','Post'),
(21,'C.a.','Şəfiqə Axundova','Bəstəkar Şəfiqə Axundovanın (1924) və şair Zəlimxan Yaqubun (1950) doğum günü','Yumşaq qayıdış: “Opera yazan ilk azərbaycanlı qadın” haqqında 5 slayd','Karusel'),
(22,'Cümə','Salam göndər','Aktyor Hacı İsmayılovun doğum günü (1944)','“Salam göndər”, üçüncü buraxılış: əsgərlərə ailələrindən salam','Reel'),
(23,'Şənbə','Nəsimi Məmmədov','Heydər Əliyev Sarayında Nəsimi Məmmədov konserti','Konsert story-ləri. “Darıxdığın adama hansı mahnını göndərərdin?”','Story'),
(24,'Bazar','Qarabağ meydanda','Beynəlxalq təhsil günü. “Qarabağ”ın qış fasiləsindən sonra ilk oyunu gözlənilir','“Sənə radionu kim sevdirib?” Müəllimlərə, babalara, nənələrə təşəkkür','Post'),
(25,'B.e.','Efir arxası','Xüsusi gün yoxdur','“Dinləyici zəng edir”: efirin ən yaddaqalan zəngi, səs dalğası və yazı ilə','Reel'),
(26,'Ç.a.','Aygün Kazımova','Aygün Kazımovanın doğum günü (1971)','“Hansı Aygün dövrü səninkidir?” 90-lar, 2000-lər, bu gün. Səsvermə şərhdə','Karusel'),
(27,'Çərş.','Motsart','Motsartın doğum günü (1756). Holokost qurbanlarının anım günü','“Motsart tarda necə səslənər?” Tarzən məşhur melodiyanı 20 saniyəyə ifa edir','Reel'),
(28,'C.a.','Vaqif Səmədoğlu','Şair Vaqif Səmədoğlunun anım günü (2015)','Bir şeir, bir səs: gecə efirindən oxunuş, ekranda yalnız mətn','Post'),
(29,'Cümə','Salam göndər','Xüsusi gün yoxdur','“Salam göndər”, final: ayın ən təsirli salamı və qovuşma anı','Reel'),
(30,'Şənbə','Gömrük günü','Gömrük əməkdaşlarının peşə bayramı. Böyük çillənin son günü','Təbrik story-si. “Çillə qarpızı kəsmisən?” sorğusu','Story'),
(31,'Bazar','Rəsulzadə','Məhəmməd Əmin Rəsulzadənin doğum günü (1884). Kiçik çillə başlayır','“Bir kərə yüksələn bayraq bir daha enməz!” Sitat postu, sadə tipoqrafika','Post'),
]
assert [d[0] for d in D]==list(range(1,32))
from datetime import date
W=['B.e.','Ç.a.','Çərş.','C.a.','Cümə','Şənbə','Bazar']
for d in D: assert W[date(2027,1,d[0]).weekday()]==d[1],d
from collections import Counter
C=Counter(d[5] for d in D); print(C)
N=[0]
def slide(body,cls='',foot=True):
    N[0]+=1
    f=f'<footer><img src="{LW if "dark" in cls else LK}"><span>SMM təqvimi, yanvar 2027</span><b>{N[0]}</b></footer>' if foot else ''
    return f'<section class="{cls}">{body}{f}</section>'
fm=lambda f:f'<i class="f f-{f}">{f}</i>'
def week(title,sub,a,b):
    r=''.join(f'<div class="r{" mourn" if d[0]==20 else ""}"><div class="d"><b>{d[0]}</b><span>{d[1]}</span></div><div class="s">{d[3]}</div><div class="w">{d[4]}</div>{fm(d[5])}</div>' for d in D[a-1:b])
    return slide(f'<h2>{title}</h2><p class="sub">{sub}</p><div class="rows n{b-a+1}"><div class="r hd"><div>Tarix</div><div>Gün nə ilə önəmlidir</div><div>Nə paylaşırıq</div><div>Format</div></div>{r}</div>')
cells='<div class="c e"></div>'*4+''.join(f'<div class="c c-{d[5]}{" m20" if d[0]==20 else ""}{" off" if d[0] in(1,2,4) else ""}"><b>{d[0]}</b><p>{d[2]}</p>{fm(d[5])}</div>' for d in D)
P=[]
P.append(slide(f'<img class="bg" src="data:image/jpeg;base64,{b64("radio.jpg")}"><div class="cv"><img class="lg" src="{LW}"><h1>Yanvar 2027</h1><p>Sosial media təqvimi</p></div>','dark cover',False))
P.append(slide(f'''<h2>Yanvarda bir iş görürük: insanları bir-birinə qovuşdururuq</h2>
<p class="sub">Devizimiz “qovuşduran radio”dur. Ayın bütün məzmunu bu sözü göstərməlidir, sadəcə deməməlidir.</p>
<div class="ph"><div><h3>1–18 yanvar</h3><h4>İsti başlanğıc</h4><p>Bayram əhvalı, efir arxası, konsertlər. “Salam göndər” kampaniyası 8 yanvarda başlayır.</p></div>
<div class="blk"><h3>19–20 yanvar</h3><h4>Sakitlik</h4><p>Ümumxalq Hüzn Günü. Əyləncə, uduş və reklam yoxdur.</p></div>
<div><h3>21–31 yanvar</h3><h4>Qayıdış və final</h4><p>Musiqi tariximiz, kampaniyanın finalı, fevrala hazırlıq.</p></div></div>
<div class="nums"><div><b>{C["Reel"]}</b>Reel</div><div><b>{C["Karusel"]}</b>karusel</div><div><b>{C["Post"]}</b>tək post</div><div><b>{C["Story"]}</b>yalnız story günü</div><p>Story hər gün paylaşılır. Reel yeni izləyici gətirir, karusel isə saxlanılır və şərh toplayır, ona görə ikisi də var.</p></div>'''))
P.append(slide('<div class="ch"><h2>Ay bir baxışda</h2><p><b>Qırmızı rəqəm</b> qeyri-iş günüdür. Qara xana: Ümumxalq Hüzn Günü</p></div><div class="cal">'+''.join(f'<div class="h">{x}</div>' for x in ['Bazar ertəsi','Çərşənbə axşamı','Çərşənbə','Cümə axşamı','Cümə','Şənbə','Bazar'])+cells+'</div>','calp'))
P.append(slide('''<h2>Beş daimi rubrika</h2><p class="sub">İzləyici rubrikanı tanıyanda onu gözləməyə başlayır. Paylaşımların çoxu bunlardan birinə aiddir.</p>
<table class="t"><tr><th>Rubrika</th><th>Nədir</th><th>Nə vaxt</th><th>Məqsəd</th></tr>
<tr><td>Salam göndər</td><td>Dinləyici uzaqdakı doğmasına səsli mesaj göndərir, biz çatdırırıq</td><td>Cümə, 8 yanvardan</td><td>Paylaşım</td></tr>
<tr><td>Bu gün doğulub</td><td>Bəstəkar, şair və müğənnilərin qısa hekayəsi, efir arxivindən səslə</td><td>Tarixə görə</td><td>Yadda saxlama</td></tr>
<tr><td>Efir arxası</td><td>Aparıcılar, studiya, gülməli və səmimi anlar</td><td>Ayda 2–3 dəfə</td><td>Yaxınlıq</td></tr>
<tr><td>3 saniyəyə tanı</td><td>Mahnını ilk saniyələrdən tapmaq oyunu</td><td>14 yanvar, sonra story</td><td>Şərh</td></tr>
<tr><td>Səndə necədir?</td><td>Bölgələrdən və xaricdən foto, sorğu, cavab</td><td>Bazar</td><td>Story cavabı</td></tr></table>'''))
P.append(week('1–3 yanvar: bayram','Bu üç günün materialı 31 dekabrda hazır olmalıdır, çünki komanda istirahətdədir.',1,3))
P.append(week('4–10 yanvar: işə qayıdış','4 yanvar da qeyri-iş günüdür. Əsas hadisə: 8 yanvarda “Salam göndər” başlayır.',4,10))
P.append(week('11–17 yanvar: musiqi həftəsi','İki yubiley, bir böyük konsert və ayın ən əyləncəli formatları.',11,17))
P.append(week('18–24 yanvar: hüzn və qayıdış','Həftənin ritmi 20 Yanvara tabedir. 19 və 20-də əvvəlcədən planlanmış reklam varsa, dayandırılır.',18,24))
P.append(week('25–31 yanvar: final','Kampaniyanın yekunu və fevrala keçid.',25,31))
P.append(slide(f'''<div class="two"><img src="data:image/jpeg;base64,{b64("foto.jpg")}"><div><h2>Ayın kampaniyası: “Salam göndər”</h2>
<p class="big">Uzaqdakı doğmana səsli salam göndər. Biz onu efirdən çatdıraq.</p>
<ol><li><b>Toplama.</b> Dinləyici 20 saniyəlik səsli mesajı Direct və ya WhatsApp-a göndərir.</li><li><b>Efir.</b> Seçilmiş salam cümə günü canlı yayımda səslənir.</li><li><b>Reel.</b> Salamı alan adamın reaksiyası çəkilir: telefon ekranı, səs dalğası, üz.</li><li><b>Paylaşım.</b> Hər iki tərəf işarələnir, video iki ailənin çevrəsinə yayılır.</li></ol>
<p class="nt"><b>Buraxılışlar:</b> 8 yanvar, 15 yanvar, 22 yanvar, final 29 yanvar. Səsi və görüntünü paylaşmaq üçün hər iki tərəfdən yazılı razılıq alınır.</p></div></div>'''))
P.append(slide('''<h2>20 Yanvar: necə davranırıq</h2>
<div class="cols"><div><h3>Edirik</h3><ul><li>19 yanvar axşamından profil sakit rejimə keçir</li><li>20 yanvarda səhər bir post paylaşılır: qara fon, qərənfil, bir cümlə</li><li>Bir dəqiqəlik sükut rəsmi elan olunan saatda story-də qeyd edilir</li><li>Efirdəki musiqi siyahısı ilə sosial media eyni əhvalda olur</li></ul></div>
<div><h3>Etmirik</h3><ul><li>Reklam, uduş, trend səs, emoji yoxdur</li><li>“Paylaş”, “işarələ” kimi çağırış yoxdur</li><li>AI ilə yaradılmış “arxiv” kadrı istifadə olunmur, yalnız mənbəsi bilinən foto</li><li>Post loqo və ya brend mesajı ilə bitmir</li></ul></div></div>
<div class="qt"><p>20 Yanvar 1990. Unutmuruq.</p><span>Postun mətni. Rəsmi məlumata görə 147 nəfər həlak olub, 744 nəfər yaralanıb. Rəqəm yazılacaqsa, redaksiya təsdiqləyir.</span></div>''','dark'))
caps=[('1 yanvar','İlin ilk salamı sizdən gəldi. ❤️<br>Yeni iliniz mübarək!'),('4 yanvar','Gözünü yum. Nə eşidirsən?'),('6 yanvar','Müşfiqdən bir bənd.<br>Səsi aç.'),('8 yanvar','Kimə salam göndərirsən?<br>Səsini yaz, biz çatdıraq. 📻'),('11 yanvar','Aygün Səmədzadə 60!<br>Sənin sevimli mahnın hansıdır?'),('14 yanvar','3 saniyə. Tapa bildin?'),('17 yanvar','Pəncərəndən nə görünür?<br>Şəklini at.'),('26 yanvar','90-lar, 2000-lər, yoxsa bu gün?<br>Hansı Aygün səninkidir?'),('29 yanvar','Bir salam. İki şəhər.<br>Bir az göz yaşı. ❤️')]
P.append(slide('<h2>Hazır mətnlər</h2><p class="sub">Qısa yazırıq: bir fikir, bir sual. Həştəq dörddən çox olmur: #ArazFM #QovuşduranRadio və mövzuya aid bir-iki söz.</p><div class="caps">'+''.join(f'<div><h4>{a}</h4><p>{b}</p></div>' for a,b in caps)+'</div>'))
P.append(slide('''<h2>Story ritmi: hər gün üç kadr</h2><p class="sub">Story yeni adam gətirmir, mövcud dinləyicini saxlayır. Bir nəfər gündə 15 dəqiqəyə hazırlayır.</p>
<table class="t xl"><tr><th>Vaxt</th><th>Kadr</th><th>Nümunə</th></tr>
<tr><td>Səhər, 08:00</td><td>Aparıcının salamı, studiyadan bir kadr</td><td>“Yoldasan? Hansı mahnını qoyaq?”</td></tr>
<tr><td>Gündüz, 13:00</td><td>Sorğu və ya sual pəncərəsi</td><td>“Çay, yoxsa qəhvə?”, “3 saniyəyə tanı”</td></tr>
<tr><td>Axşam, 19:00</td><td>Efirdə çalınan mahnı və ya dinləyici mesajı</td><td>Mesajın ekran görüntüsü, ad gizlədilir</td></tr></table>
<p class="nt">Saatlar başlanğıc üçündür. İki həftədən sonra Instagram statistikasında izləyicilərin ən aktiv saatına baxıb dəyişirik. 19–20 yanvarda bu ritm dayanır.</p>'''))
P.append(slide('''<h2>Konsertlər: tərəfdaşlıq üçün beş fürsət</h2><p class="sub">Radio efirdə elan verir, təşkilatçı uduş üçün bilet ayırır. Müraciət tədbirdən ən azı bir həftə əvvəl göndərilir.</p>
<table class="t"><tr><th>Tarix</th><th>Tədbir</th><th>Məkan</th><th>Bizim məzmun</th></tr>
<tr><td>6 yanvar</td><td>“Ruhun sonsuz avazı”, muğam gecəsi</td><td>Heydər Əliyev Sarayı</td><td>Story reportaj</td></tr>
<tr><td>11 yanvar</td><td>“Əbülfət Əliyev 100”</td><td>Filarmoniya</td><td>Arxiv səsi ilə karusel</td></tr>
<tr><td>16–17 yanvar</td><td>Rafet El Roman</td><td>Heydər Əliyev Sarayı</td><td>Bilet uduşu, 12 yanvarda elan</td></tr>
<tr><td>18 yanvar</td><td>“Tahir Əkbər 80”</td><td>Heydər Əliyev Sarayı</td><td>Üç nəsil Reel-i</td></tr>
<tr><td>23 yanvar</td><td>Nəsimi Məmmədov, “Darıxma”</td><td>Heydər Əliyev Sarayı</td><td>Story və qısa müsahibə</td></tr></table>
<p class="nt">Tarixlər iTicket siyahısındandır. Elandan əvvəl təşkilatçı ilə təsdiqləyin.</p>'''))
P.append(slide('''<h2>Kim nəyi nə vaxta hazırlayır</h2>
<table class="t"><tr><th>Son tarix</th><th>İş</th><th>Kim</th></tr>
<tr><td>31 dekabr</td><td>1–4 yanvar postları hazır və planlanmış, səsli təbriklər yığılıb</td><td>SMM</td></tr>
<tr><td>5 yanvar</td><td>“Salam göndər” elanı efirdə, WhatsApp nömrəsi və razılıq mətni hazır</td><td>Efir, SMM</td></tr>
<tr><td>8 yanvar</td><td>Rafet El Roman biletləri üçün razılıq</td><td>Marketinq</td></tr>
<tr><td>15 yanvar</td><td>20 Yanvar postu redaksiyada təsdiqlənib</td><td>Redaksiya</td></tr>
<tr><td>18 yanvar</td><td>19–20 yanvar üçün planlanmış reklamlar dayandırılıb</td><td>Marketinq</td></tr>
<tr><td>25 yanvar</td><td>Fevral təqvimi hazır</td><td>SMM</td></tr></table>
<p class="nt"><b>Ay sonunda baxırıq:</b> paylaşım sayı, yadda saxlama, “Salam göndər”ə gələn səsli mesajlar, yeni izləyici. Bəyənmə əsas göstərici deyil.</p>'''))
P.append(slide('''<h2>Fevralı yanvarda hazırlayırıq</h2>
<div class="feb"><div><b>2 fevral</b><p>Gənclər Günü</p></div><div><b>8 fevral</b><p>Ramazan ayının gözlənilən başlanğıcı</p></div><div><b>13 fevral</b><p>Ümumdünya Radio Günü. Bizim ən böyük günümüz</p></div><div><b>14 fevral</b><p>Sevgililər günü. “Salam göndər”in romantik buraxılışı</p></div><div><b>26 fevral</b><p>Xocalı soyqırımının anım günü. 20 Yanvar qaydaları keçərlidir</p></div></div>
<p class="big2">13 fevral üçün video ideyası: Araz FM-i dinləyən bir günün hekayəsi. Səhər taksi, günorta emalatxana, axşam mətbəx, gecə yol. Eyni mahnı, fərqli həyatlar. Çəkiliş yanvarın son həftəsinə planlanmalıdır.</p>
<p class="nt">2027 “İslam Sivilizasiyası İli” elan olunub. İl boyu mədəni irs, memarlıq və muğam mövzularında ayda bir material planlamaq olar.</p>'''))
P.append(slide('''<h2>Paylaşmazdan əvvəl yoxlayın</h2>
<div class="cols lt"><div><h3>Hələ dəqiq deyil</h3><ul><li><b>Merac gecəsi</b> (təxminən 4–6 yanvar) və <b>Bərat gecəsi</b> (təxminən 22–24 yanvar): mənbələr fərqli tarix verir. QMİ-nin elanından sonra story əlavə olunur</li><li><b>“Qarabağ”ın oyunu:</b> bir mənbədə 23, digərində 24 yanvar yazılıb</li><li><b>Konsert tarixləri</b> dəyişə bilər</li><li><b>Kiçik çillə:</b> bəzi mənbələrdə bir gün fərq var</li></ul></div>
<div><h3>Mənbələr</h3><ul><li>Qeyri-iş günləri: Əmək Nazirliyinin 2027 istehsalat təqvimi (lent.az, axar.az, qanunlar.az)</li><li>2027-nin elan olunması: Report, Trend, 29 dekabr 2026</li><li>Doğum və anım günləri: Vikipediya və Wikidata</li><li>20 Yanvar rəqəmləri: Report, XİN</li><li>Konsertlər: iTicket. Futbol: Report, idman.biz</li><li>Format seçimi: Buffer və Metricool Instagram araşdırmaları</li></ul></div></div>'''))
CSS=FF+'''
@page{size:1920px 1080px;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font-family:Int;color:#12181F;-webkit-print-color-adjust:exact}
section{width:1920px;height:1080px;position:relative;overflow:hidden;background:#F5F3EE;padding:76px 96px 110px;page-break-after:always;break-after:page}
section:last-child{page-break-after:auto;break-after:auto}
.dark{background:#12181F;color:#F5F3EE}h1,h2,h3,h4{font-family:Osw;font-weight:600;line-height:1.15}h2{font-size:62px;max-width:1650px;text-wrap:balance}
.sub{font-size:28px;line-height:1.45;margin-top:16px;color:#4B545E;max-width:1560px}
footer{position:absolute;left:96px;right:96px;bottom:40px;display:flex;align-items:center;font-size:20px;color:#69727C}footer img{height:38px;margin-right:24px}footer b{margin-left:auto;font-weight:600}.dark footer{color:#A9B0B7}
.cover{padding:0}.cover .bg{position:absolute;right:0;top:0;width:900px;height:1080px;object-fit:cover;object-position:50% 34%}.cv{position:absolute;left:96px;top:0;width:860px;height:1080px;display:flex;flex-direction:column;justify-content:center}.cv .lg{width:300px;margin-bottom:96px}.cv h1{font-size:150px;line-height:1.05}.cv p{font-size:46px;margin-top:26px;color:#D5D8DB}
.ph{display:grid;grid-template-columns:1.6fr 1fr 1.4fr;gap:20px;margin-top:46px}.ph>div{background:#fff;padding:34px 36px;min-height:340px}.ph .blk{background:#12181F;color:#F5F3EE}.ph h3{font-size:30px;font-weight:400;color:#C93A22}.ph .blk h3{color:#F5F3EE}.ph h4{font-size:54px;margin:6px 0 16px}.ph p{font-size:31px;line-height:1.45}
.nums{display:flex;align-items:center;gap:64px;margin-top:64px;font-size:30px}.nums b{display:block;font-family:Osw;font-size:108px;line-height:1.1}.nums div{white-space:nowrap}.nums p{font-size:28px;line-height:1.5;color:#4B545E}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:10px;margin-top:26px}.cal .h{font-size:22px;color:#4B545E;padding:0 4px}.c{background:#fff;height:151px;padding:10px 16px;position:relative}.c.e{background:none}.c b{font-family:Osw;font-size:34px;line-height:1.1}.c.off b,.m20 b{color:#C93A22}.c p{font-size:24px;line-height:1.2;font-weight:600;margin-top:4px}.c .f{position:absolute;left:16px;bottom:8px;font-size:18px;padding:0;background:none!important;min-width:0;text-align:left}.c.m20{background:#12181F;color:#fff}.c.m20 b{color:#fff}.c.m20 .f{color:#D5D8DB}
.f{font-style:normal;font-weight:600;font-size:23px;padding:8px 0;min-width:124px;text-align:center;border-radius:4px}.f-Reel{background:#FBDDD6;color:#A82B16}.f-Karusel{background:#D8E6F3;color:#1E568C}.f-Post{background:#E3E1DA;color:#3C444C}.f-Story{background:#DCEBDD;color:#2A6637}
.calp{padding-top:52px}.ch{display:flex;align-items:baseline;justify-content:space-between}.ch p{font-size:22px;color:#4B545E}.ch b{color:#C93A22}
.rows{margin-top:24px}.r{display:grid;grid-template-columns:150px 590px 1fr 124px;gap:34px;align-items:center;border-top:1px solid #CFCBC0;padding:0 4px;font-size:24.5px;line-height:1.34}.n7 .r{height:97px}.n3 .r{height:205px;font-size:33px}.r.hd,.n3 .r.hd{height:42px;border:0;font-size:20px;color:#69727C}.d{display:flex;align-items:baseline;gap:12px}.d b{font-family:Osw;font-size:50px;line-height:1}.d span{font-size:22px;color:#4B545E}.s{color:#4B545E}.w{font-weight:600}.mourn{background:#12181F;color:#fff;border:0}.mourn .s,.mourn .d span{color:#D5D8DB}.mourn .d b{padding-left:8px}
.t{border-collapse:collapse;width:100%;margin-top:44px;font-size:32px;line-height:1.35}.t th{text-align:left;font-weight:400;font-size:23px;color:#69727C;padding:0 28px 14px 0}.t td{border-top:1px solid #CFCBC0;padding:27px 28px 27px 0;vertical-align:top}.t td:first-child{font-weight:600;white-space:nowrap}
.xl{font-size:36px}.xl td{padding:42px 28px 42px 0}.nt{font-size:28px;line-height:1.5;color:#4B545E;margin-top:32px;max-width:1600px}
.two{display:grid;grid-template-columns:640px 1fr;gap:72px;margin:-76px 0 0 -96px}.two>img{width:640px;height:1080px;object-fit:cover;object-position:0% 50%}.two>div{padding-top:80px}.two h2{font-size:58px}.big{font-size:42px;line-height:1.4;margin:26px 0 38px}.two ol{padding-left:40px;font-size:32px;line-height:1.45}.two li{margin-bottom:24px;padding-left:8px}.two~footer{left:736px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:80px;margin-top:40px}.cols h3{font-size:44px;margin-bottom:18px}.cols ul{padding-left:34px;font-size:32px;line-height:1.4}.cols li{margin-bottom:18px}.lt ul{font-size:30px}.lt li{margin-bottom:20px}
.qt{margin-top:34px;background:#1E2730;padding:36px 44px}.qt p{font-family:Osw;font-size:52px}.qt span{font-size:24px;line-height:1.5;color:#C3C8CD;display:block;margin-top:12px}
.caps{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:34px}.caps div{background:#fff;padding:30px 34px;height:212px}.caps h4{font-weight:400;font-size:25px;color:#C93A22;margin-bottom:10px}.caps p{font-size:32px;line-height:1.4}
.feb{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;margin-top:44px}.feb div{background:#fff;padding:30px 28px;min-height:310px}.feb b{font-family:Osw;font-size:48px}.feb p{font-size:30px;line-height:1.4;margin-top:12px}.big2{font-size:38px;line-height:1.5;margin-top:48px;max-width:1680px}
'''
open('deck.html','w').write(f'<!doctype html><html lang="az"><meta charset="utf-8"><title>Araz FM, SMM təqvimi, yanvar 2027</title><style>{CSS}</style><body>{"".join(P)}</body></html>')
print('slides',N[0])
