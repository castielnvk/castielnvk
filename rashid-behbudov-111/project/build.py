"""Generate the seamless 10-slide panorama (10800x1350) as HTML.

render.js screenshots it, and slice.py cuts it into 1080x1350 slides.
"""
import math, sys

W, H, N = 10800, 1350, 10
S = 1080
X = lambda n: (n - 1) * S  # left edge of slide n

TEAL = "#095d6a"; DEEP = "#03181c"; MINT = "#8fe3da"; CREAM = "#f2efe6"; GOLD = "#e8c27d"

# ---------- the connecting sound wave ----------
def wave_path(freq, amp_scale, phase, yoff=0):
    pts = []
    start_x, start_y = 790, 600  # leaves the cover at mouth height
    band = 1120 + yoff
    for x in range(start_x, X(10) + 600, 6):
        # centre line: rises from the portrait down to the band, then stays in the band
        if x < 1160:
            t = (x - start_x) / (1160 - start_x)
            t = t * t * (3 - 2 * t)
            cy = start_y + (band - start_y) * t
        else:
            cy = band
        # envelope: livelier on the cover and on the finale
        env = 26 + 22 * math.exp(-((x - 900) / 500) ** 2) + 30 * math.exp(-((x - X(10) - 300) / 450) ** 2)
        if x > X(10) + 450:
            env *= max(0, 1 - (x - X(10) - 450) / 150)
        y = cy + amp_scale * env * (
            math.sin(x / freq + phase) * 0.6
            + math.sin(x / (freq * 0.37) + phase * 1.7) * 0.3
            + math.sin(x / (freq * 2.3) + phase * 0.5) * 0.4
        )
        pts.append(f"{x},{y:.1f}")
    return "M" + " L".join(pts)

WAVES = [(38, 1.0, 0.0, 3, 0.95), (55, 0.7, 2.1, 2, 0.5), (24, 0.5, 4.0, 1.5, 0.35)]
waves = "".join(
    f'<path class="wv" data-f="{f}" data-a="{a}" data-p="{p}" d="{wave_path(f, a, p)}" fill="none" stroke="url(#wg)" stroke-width="{sw}" opacity="{op}" stroke-linecap="round"/>'
    for f, a, p, sw, op in WAVES
)

# staff (five lines) running under everything
staff = "".join(
    f'<line x1="0" x2="{W}" y1="{1196 + i * 12}" y2="{1196 + i * 12}" stroke="{MINT}" stroke-opacity=".16" stroke-width="1.2"/>'
    for i in range(5)
)
chapters = ["Doğum · 1915", "İlk səhnə · 1933", "Kino · 1945", "Qastrollar · 1942", "Kitab",
            "Mahnılar", "Teatr · 1966", "Mükafatlar", "Yaddaş", "Bu gün · 111"]
notes = ""
for i, ch in enumerate(chapters, 1):
    nx = X(i) + 110
    notes += (f'<ellipse cx="{nx}" cy="{1220}" rx="13" ry="9.5" transform="rotate(-20 {nx} 1220)" fill="{GOLD}"/>'
              f'<line x1="{nx + 12}" y1="1218" x2="{nx + 12}" y2="1150" stroke="{GOLD}" stroke-width="3"/>')
staff_labels = "".join(
    f'<div class="chap" style="left:{X(i) + 76}px">{ch}</div><div class="pg" style="left:{X(i) + 880}px">{i:02d} / 10</div>'
    for i, ch in enumerate(chapters, 1))

# ---------- vinyl (centred on the boundary between slides 5 and 6) ----------
VX, VY, VR = X(6), 560, 470
grooves = "".join(f'<circle cx="{VX}" cy="{VY}" r="{r}" fill="none" stroke="#163a3e" stroke-width="1.3"/>'
                  for r in range(175, VR - 8, 7))
def wedge(a0, a1, op):
    p = lambda a: (VX + VR * math.cos(math.radians(a)), VY + VR * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f'<path d="M{VX},{VY} L{x0:.0f},{y0:.0f} A{VR},{VR} 0 0 1 {x1:.0f},{y1:.0f} Z" fill="#ffffff" opacity="{op}"/>'
vinyl = (f'<circle cx="{VX}" cy="{VY}" r="{VR + 6}" fill="#000" opacity=".45" filter="url(#blur)"/>'
         f'<circle cx="{VX}" cy="{VY}" r="{VR}" fill="#061416"/>' + grooves +
         wedge(-60, -35, .07) + wedge(120, 145, .05) + f'<g id="vin">' +
         f'<circle cx="{VX}" cy="{VY}" r="160" fill="{TEAL}"/>'
         f'<circle cx="{VX}" cy="{VY}" r="150" fill="none" stroke="{CREAM}" stroke-opacity=".5" stroke-width="1.5"/>'
         f'<path id="lbl" d="M{VX - 118},{VY} a118,118 0 1,1 236,0 a118,118 0 1,1 -236,0" fill="none"/>'
         f'<text font-family="Inter" font-weight="600" font-size="21" letter-spacing="6" fill="{CREAM}">'
         f'<textPath href="#lbl">RƏŞİD BEHBUDOV · 14.12.1915 · ARAZ FM · 111 ·</textPath></text>'
         f'<text x="{VX}" y="{VY + 12}" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="700" font-size="40" fill="{GOLD}">A</text>'
         f'</g><circle cx="{VX}" cy="{VY}" r="9" fill="{DEEP}"/>')

# ---------- route of the tours (slide 4 into slide 5, landing on the record) ----------
route_pts = [(X(4) + 720, 390), (X(4) + 900, 240), (X(5) + 170, 300), (X(5) + 370, 200), (X(5) + 560, 290),
             (X(5) + 700, 400)]
def smooth(pts):
    d = f"M{pts[0][0]},{pts[0][1]}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mx = (x0 + x1) / 2
        d += f" C{mx},{y0} {mx},{y1} {x1},{y1}"
    return d
route = f'<path d="{smooth(route_pts)}" fill="none" stroke="{MINT}" stroke-width="3" stroke-dasharray="1 14" stroke-linecap="round"/>'
stops = [("İran", 0), ("Türkiyə", 1), ("Hindistan", 2), ("Çin", 3), ("Misir", 4)]
stop_svg = ""
stop_html = ""
for name, i in stops:
    x, y = route_pts[i]
    stop_svg += f'<circle cx="{x}" cy="{y}" r="11" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{GOLD}" stroke-opacity=".45" stroke-width="2"/>'
    stop_html += f'<div class="stop" style="left:{x - 150}px;top:{y - 70}px">{name}</div>'

# ---------- film strip (slides 3 into 4) ----------
frames = ["1945", "Arşın", "mal", "alan", "Əsgər", "★"]
fx0, fy, fw = X(3) - 120, 440, 1820
frame_html = "".join(f'<div class="fframe">{t}</div>' for t in frames)

html = f"""<!doctype html><html lang="az"><head><meta charset="utf-8"><title>Rəşid Behbudov 111</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400..900;1,400..900&family=Inter:wght@300..800&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#000}}
#pano{{position:relative;width:{W}px;height:{H}px;overflow:hidden;color:{CREAM};font-family:Inter,sans-serif;
 background:
  radial-gradient(700px 600px at {X(1) + 900}px 300px, rgba(9,93,106,.55), transparent 70%),
  radial-gradient(800px 700px at {X(3) + 300}px 500px, rgba(9,93,106,.45), transparent 70%),
  radial-gradient(900px 800px at {X(6)}px 560px, rgba(47,150,150,.35), transparent 70%),
  radial-gradient(700px 600px at {X(8) + 500}px 600px, rgba(9,93,106,.5), transparent 70%),
  radial-gradient(800px 800px at {X(10) + 540}px 470px, rgba(47,170,165,.45), transparent 70%),
  linear-gradient(180deg,#04252b 0%,{DEEP} 70%,#020f12 100%);}}
#pano::after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:.18;mix-blend-mode:overlay;z-index:90;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
.abs{{position:absolute}}
svg.layer{{position:absolute;left:0;top:0;z-index:30;pointer-events:none}}
.logo{{position:absolute;top:66px;width:180px;z-index:80}}
.tag{{position:absolute;top:84px;z-index:80;font:600 21px/1 Inter;letter-spacing:.34em;text-transform:uppercase;color:{MINT}}}
.chap{{position:absolute;top:1282px;z-index:80;font:600 18px/1 Inter;letter-spacing:.22em;text-transform:uppercase;color:{GOLD};padding-left:60px}}
.pg{{position:absolute;top:1282px;z-index:80;font:500 18px/1 Inter;letter-spacing:.25em;color:rgba(242,239,230,.5);width:124px;text-align:right}}
.kicker{{font:600 22px/1 Inter;letter-spacing:.3em;text-transform:uppercase;color:{MINT}}}
.h{{font-family:'Playfair Display',serif;font-weight:800;line-height:.98;color:{CREAM}}}
.i{{font-family:'Playfair Display',serif;font-style:italic;font-weight:600;color:{GOLD}}}
.body{{font:400 30px/1.45 Inter;color:rgba(242,239,230,.86)}}
.body b{{color:{MINT};font-weight:600}}
.arch{{position:absolute;overflow:hidden;border-radius:999px 999px 18px 18px;background-size:cover;background-position:center;
  box-shadow:0 0 0 2px rgba(143,227,218,.5),0 0 0 14px rgba(3,24,28,.9),0 0 0 16px rgba(143,227,218,.25),0 40px 90px rgba(0,0,0,.55)}}
.stop{{position:absolute;width:300px;text-align:center;font:600 24px/1 Inter;color:{CREAM};z-index:40;letter-spacing:.04em}}
.strip{{position:absolute;left:{fx0}px;top:{fy - 135}px;width:{fw}px;height:270px;background:#010809;transform:rotate(-5deg);transform-origin:0 50%;z-index:20;
  display:flex;align-items:center;gap:22px;padding:0 30px;box-shadow:0 30px 80px rgba(0,0,0,.5)}}
.strip::before,.strip::after{{content:"";position:absolute;left:0;right:0;height:22px;
  background:repeating-linear-gradient(90deg,transparent 0 18px,rgba(242,239,230,.85) 18px 40px,transparent 40px 58px)}}
.strip::before{{top:16px}}.strip::after{{bottom:16px}}
.fframe{{flex:0 0 270px;height:170px;border-radius:6px;display:flex;align-items:center;justify-content:center;
  background:linear-gradient(160deg,#0b4d57,#05282e);font:italic 800 64px 'Playfair Display';color:{GOLD};box-shadow:inset 0 0 40px rgba(0,0,0,.5)}}
.medal{{position:absolute;width:300px;height:300px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;
  background:radial-gradient(circle at 35% 30%,#0f6f7d,#06343b 70%);box-shadow:0 0 0 3px {GOLD},0 0 0 12px rgba(3,24,28,.9),0 0 0 14px rgba(232,194,125,.4),0 30px 70px rgba(0,0,0,.5);z-index:40}}
.medal .y{{font:800 78px/1 'Playfair Display';color:{GOLD}}}
.medal .l{{font:500 21px/1.3 Inter;color:{CREAM};margin-top:12px;padding:0 34px}}
.tl{{display:flex;gap:26px;padding:22px 0;border-bottom:1px solid rgba(143,227,218,.22)}}
.tl .y{{font:800 38px/1 'Playfair Display';color:{GOLD};min-width:100px}}
.tl .t{{font:400 27px/1.35 Inter;color:rgba(242,239,230,.88)}}
.tracks li{{list-style:none;font:600 36px/1 'Playfair Display';color:{CREAM};padding:20px 0;border-bottom:1px solid rgba(143,227,218,.22);display:flex;gap:22px;align-items:baseline}}
.tracks li span{{font:600 20px Inter;color:{GOLD};letter-spacing:.1em}}
.outline{{font:900 560px/1 'Playfair Display';color:transparent;-webkit-text-stroke:2.5px rgba(143,227,218,.35);letter-spacing:-.04em}}
</style></head><body><div id="pano">

<!-- S1 cover -->
<div class="abs outline" style="left:{X(1) + 560}px;top:60px;z-index:2">111</div>
<div class="abs" style="left:-40px;top:0;width:840px;height:{H}px;background:url(img/son.png) 50% 15%/cover;z-index:5;
  -webkit-mask-image:linear-gradient(90deg,#000 55%,transparent 100%),linear-gradient(180deg,#000 50%,transparent 92%);-webkit-mask-composite:source-in;mask-composite:intersect"></div>
<div class="abs" style="left:0;top:520px;width:900px;height:640px;z-index:45;background:linear-gradient(180deg,transparent,rgba(3,24,28,.85) 45%,rgba(3,24,28,.95));-webkit-mask-image:linear-gradient(90deg,#000 70%,transparent)"></div>
<div class="abs" style="left:{X(1) + 76}px;top:690px;width:900px;z-index:50">
  <div class="kicker">14 dekabr 1915 · Tiflis</div>
  <div class="h" style="font-size:156px;margin-top:22px;text-shadow:0 6px 40px rgba(0,0,0,.6)">Rəşid<br>Behbudov</div>
  <div class="i" style="font-size:46px;margin-top:22px">111 il əvvəl bir səs doğuldu <span style="color:{MINT}">→</span></div>
</div>

<!-- S2 roots -->
<div class="arch" style="left:{X(2) + 110}px;top:230px;width:400px;height:640px;background-image:url(img/father.png);background-position:50% 18%;z-index:40"></div>
<div class="abs" style="left:{X(2) + 110}px;top:905px;width:400px;text-align:center;font:italic 500 26px 'Playfair Display';color:{MINT};z-index:40">Məcid Behbudov, xanəndə</div>
<div class="abs" style="left:{X(2) + 580}px;top:250px;width:430px;z-index:50">
  <div class="kicker">Köklər</div>
  <div class="h" style="font-size:78px;margin-top:22px">…və o səs<br><span class="i">atadan</span><br>gəlirdi</div>
  <div class="body" style="margin-top:34px;font-size:28px">Atası <b>Şuşa əsilli xanəndə</b> idi. Rəşid məktəb xorunda oxudu, <b>1933-cü ildə</b> isə Tiflis parkındakı yay konsertində ilk dəfə səhnəyə çıxdı.</div>
</div>

<!-- S3–S4 film strip -->
<div class="strip">{frame_html}</div>
<div class="abs" style="left:{X(3) + 76}px;top:600px;width:930px;z-index:50">
  <div class="kicker">Kino · 1945</div>
  <div class="h" style="font-size:190px;margin-top:10px">Əsgər</div>
  <div class="i" style="font-size:44px;margin-top:6px">«Arşın mal alan»ın baş qəhrəmanı</div>
  <div class="body" style="margin-top:26px">Üzeyir Hacıbəyovun operettası əsasında çəkilən filmdə oynadı. Bu rol ona <b>1946-cı ildə Stalin mükafatı</b> gətirdi.</div>
</div>

<!-- S4 tours -->
<div class="abs" style="left:{X(4) + 76}px;top:560px;width:900px;z-index:50">
  <div class="kicker">Qastrollar</div>
  <div class="h" style="font-size:96px;margin-top:22px">Hər ölkədə —<br><span class="i">o xalqın dilində</span></div>
  <div class="body" style="margin-top:30px">Mahnıları çox vaxt getdiyi ölkənin öz dilində oxuyurdu. İlk xarici qastrolu: <b>1942, İran.</b></div>
</div>

<!-- S5 book -->
<div class="abs" style="left:{X(5) + 76}px;top:560px;width:470px;z-index:50">
  <div class="kicker">Kitab</div>
  <div class="h" style="font-size:72px;margin-top:22px">«Uzaq<br><span class="i">Hindistanda»</span></div>
  <div class="body" style="margin-top:28px;font-size:28px">Hindistan səfərini kitaba çevirdi. Yolu Avropadan Latın Amerikasına qədər uzandı.</div>
</div>

<!-- S6 songs -->
<div class="abs" style="left:{X(6) + 540}px;top:150px;width:470px;z-index:50">
  <div class="kicker">A tərəfi</div>
  <div class="h" style="font-size:72px;margin-top:20px">Onun səsi<br>ilə <span class="i">sevildi</span></div>
  <ol class="tracks" style="margin-top:26px">
    <li><span>01</span>Azərbaycan</li><li><span>02</span>Bakı haqqında mahnı</li><li><span>03</span>Neftçinin mahnısı</li>
    <li><span>04</span>Gözəlim sənsən</li><li><span>05</span>Yadıma sən düşərsən</li><li><span>06</span>Küçələrə su səpmişəm</li>
  </ol>
  <div class="body" style="margin-top:22px;font-size:25px">Sizinki hansıdır? <b>Şərhdə yazın 👇</b></div>
</div>

<!-- S7 theatre -->
<div class="abs" style="left:{X(7) + 76}px;top:230px;width:440px;z-index:50">
  <div class="kicker">Teatr · 1966</div>
  <div class="h" style="font-size:86px;margin-top:22px">Mahnının<br><span class="i">öz evi</span></div>
  <div class="body" style="margin-top:30px;font-size:28px">Azərbaycan Dövlət Mahnı Teatrını yaratdı, ömrünün sonuna qədər onun solisti və bədii rəhbəri oldu. Teatr bu gün <b>onun adını daşıyır.</b></div>
</div>
<div class="arch" style="left:{X(7) + 560}px;top:220px;width:430px;height:760px;background-image:url(img/theatre.png);background-position:42% 50%;background-size:auto 100%;z-index:40"></div>
<div class="abs" style="left:{X(7) + 560}px;top:1010px;width:430px;text-align:center;font:400 14px Inter;color:rgba(242,239,230,.5);z-index:40">Foto: Sefer azeri / Wikimedia Commons, CC BY-SA 4.0 (rəngi dəyişdirilib)</div>

<!-- S8 medals -->
<div class="abs" style="left:{X(8) + 76}px;top:150px;width:930px;z-index:50">
  <div class="kicker">Mükafatlar</div>
  <div class="h" style="font-size:80px;margin-top:20px">Xalqın <span class="i">artisti</span></div>
</div>
<div class="medal" style="left:{X(8) + 150}px;top:370px"><div class="y">1946</div><div class="l">Stalin mükafatı</div></div>
<div class="medal" style="left:{X(8) + 630}px;top:370px"><div class="y">1959</div><div class="l">SSRİ xalq artisti</div></div>
<div class="medal" style="left:{X(8) + 150}px;top:720px"><div class="y">1978</div><div class="l">Azərbaycan SSR Dövlət mükafatı</div></div>
<div class="medal" style="left:{X(8) + 630}px;top:720px"><div class="y">1980</div><div class="l">Sosialist Əməyi Qəhrəmanı</div></div>
<div class="abs" style="left:{X(8) + 450}px;top:640px;width:180px;text-align:center;z-index:50">
  <div style="font:800 64px/1 'Playfair Display';color:{CREAM}">56</div><div style="font:500 18px/1.3 Inter;color:{MINT};margin-top:6px">il səhnədə<br>1933–1989</div></div>

<!-- S9 memory -->
<div class="arch" style="left:{X(9) + 90}px;top:220px;width:400px;height:760px;background-image:url(img/statue.png);background-position:50% 30%;z-index:40"></div>
<div class="abs" style="left:{X(9) + 90}px;top:1010px;width:400px;text-align:center;font:400 14px Inter;color:rgba(242,239,230,.5);z-index:40">Foto: Rəcəb Həsənbəyov / Wikimedia Commons, CC BY-SA 4.0 (rəngi dəyişdirilib)</div>
<div class="abs" style="left:{X(9) + 560}px;top:200px;width:450px;z-index:50">
  <div class="kicker">Yaddaş</div>
  <div class="h" style="font-size:80px;margin-top:20px">Bakı onu<br><span class="i">unutmur</span></div>
  <div style="margin-top:26px">
    <div class="tl"><div class="y">1991</div><div class="t">Mərkəzdə küçəyə adı verildi</div></div>
    <div class="tl"><div class="y">2016</div><div class="t">Mahnı Teatrının önündə heykəli ucaldıldı</div></div>
    <div class="tl"><div class="y">2016</div><div class="t">«Rəşid Behbudov» gəmisi suya endi</div></div>
    <div class="tl"><div class="y">2015</div><div class="t">100 illiyinə poçt markası</div></div>
  </div>
</div>

<!-- S10 finale -->
<div class="abs" style="left:{X(10)}px;top:760px;width:{S}px;text-align:center;z-index:50">
  <div class="kicker">14 dekabr · Araz FM efirində</div>
  <div class="h" style="font-size:86px;margin-top:26px;line-height:1.05">Bu gün onun<br><span class="i">mahnıları səslənir</span></div>
  <div class="body" style="margin-top:28px">Ad günün mübarək, böyük sənətkar.</div>
</div>
<img src="logo.png" style="position:absolute;left:{X(10) + 540 - 150}px;top:{470 - 60}px;width:300px;z-index:60">

<svg class="layer" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="wg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">
      <stop offset="0" stop-color="{CREAM}"/><stop offset=".3" stop-color="{MINT}"/><stop offset=".6" stop-color="{GOLD}"/><stop offset="1" stop-color="{MINT}"/>
    </linearGradient>
    <filter id="blur"><feGaussianBlur stdDeviation="22"/></filter>
    <filter id="glow"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  </defs>
  {staff}{notes}
  <g filter="url(#glow)">{waves}</g>
  {route}{stop_svg}
  {"".join(f'<circle class="ring" data-k="{k}" cx="{X(10) + 540}" cy="470" r="{r}" fill="none" stroke="{MINT}" stroke-opacity="{0.55 - k * 0.07:.2f}" stroke-width="{2.5 - k * 0.2:.1f}"/>' for k, r in enumerate(range(200, 560, 55)))}
</svg>
<svg class="layer" width="{W}" height="{H}" style="z-index:35">{vinyl}</svg>
{stop_html}
{staff_labels}
{"".join(f'<img class="logo" src="logo.png" style="left:{X(i) + S - 72 - 180}px">' for i in range(1, 10))}

</div>
<script>
const W={W},S={S},VX={VX},VY={VY},CX={X(10)+540},LOOP=8;
function cy(x){{const sx=790,sy=600,band=1120;if(x<1160){{let t=(x-sx)/(1160-sx);t=t*t*(3-2*t);return sy+(band-sy)*t}}return band}}
function env(x){{let e=26+22*Math.exp(-(((x-900)/500)**2))+30*Math.exp(-(((x-{X(10)}-300)/450)**2));if(x>{X(10)}+450)e*=Math.max(0,1-(x-{X(10)}-450)/150);return e}}
function path(f,a,p,w){{let d=[];for(let x=790;x<{X(10)}+600;x+=6){{const y=cy(x)+a*env(x)*(Math.sin(x/f+p+w)*.6+Math.sin(x/(f*.37)+p*1.7+2*w)*.3+Math.sin(x/(f*2.3)+p*.5-w)*.4);d.push(x+','+y.toFixed(1))}}return 'M'+d.join(' L')}}
window.setT=function(t){{const w=2*Math.PI*t/LOOP;
 document.querySelectorAll('.wv').forEach(e=>e.setAttribute('d',path(+e.dataset.f,+e.dataset.a*(1+.15*Math.sin(w*2)),+e.dataset.p,w)));
 document.getElementById('vin').setAttribute('transform',`rotate(${{360*t/LOOP*2}} ${{VX}} ${{VY}})`);
 document.querySelectorAll('.ring').forEach(e=>{{const k=+e.dataset.k;const r=200+((k*55+55*t/LOOP*7)%385);e.setAttribute('r',r);e.setAttribute('stroke-opacity',Math.max(0,.6*(1-(r-200)/385)).toFixed(3))}});
}};
</script></body></html>"""
open(sys.argv[1], "w").write(html)
