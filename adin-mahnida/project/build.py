"""Build the 10-slide «Adın mahnıdadırsa» panorama (10800x1350)."""
import sys

S = 1080
X = lambda n: (n - 1) * S

L = [  # name, song, credit lines, verified lyric (or None), note (or None), cta, ink colour of the name
 ("Reyhan", "Dağlar qızı Reyhan", ["Musiqi: Fikrət Əmirov", "İfa: Rəşid Behbudov"], "«Dağlar qızı Reyhan, Reyhan…»",
  "Mahnı xaçmazlı gəlin Reyhanın həqiqi hekayəsindən doğub.", "Reyhanı tanıyırsan? Etiketlə 💌", "#b3262e"),
 ("Sara", "Apardı sellər Saranı", ["Azərbaycan xalq mahnısı", "İfa: Qədir Rüstəmov"], "«Apardı sellər Saranı,<br>Bir ala gözlü balanı…»",
  None, "Saranı tanıyırsan? Etiketlə 💌", "#0e5c68"),
 ("Leyla", "Leyla", ["Azərbaycan xalq mahnısı", "Saksofon versiyası"], None,
  "Leylalar üçün xalqın öz mahnısı.", "Leylanı tanıyırsan? Etiketlə 💌", "#7a3b8f"),
 ("Sevil", "Sevil", ["Fikrət Əmirovun «Sevil» operasından", "Balaşın ariyası · İfa: Rəşid Behbudov"], None,
  "Burada Rəşid Behbudov özü «ah, Sevil» oxuyur.", "Sevili tanıyırsan? Etiketlə 💌", "#b3262e"),
 ("Zibeydə", "Zibeydə", ["Musiqi: Tofiq Quliyev", "Söz: Zeynal Cabbarzadə"], None,
  "Bu mahnı rus dilində də oxunub.", "Zibeydəni tanıyırsan? Etiketlə 💌", "#0e5c68"),
 ("Sona", "Sona bülbüllər", ["Azərbaycan xalq mahnısı", "İfa: Qədir Rüstəmov"], None,
  "Sonalar, bu mahnı sizin üçündür.", "Sonanı tanıyırsan? Etiketlə 💌", "#7a3b8f"),
 ("Ceyran", "Məktub (Ceyranım)", ["İfa: Hüseyn Dərya"], None,
  "Bu mahnı elə özü bir məktubdur 😉", "Ceyranı tanıyırsan? Etiketlə 💌", "#c0612b"),
]

def env(x, y, rot, name, z=2, w=420, h=270):
    return (f'<div class="env" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<div class="flap"></div><div class="stp"></div><div class="to"><small>Kimə:</small>{name}</div></div>')

def letter(n, d):
    name, song, credits, lyric, note, cta, col = d
    x0 = X(n)
    rot = [-1.5, 1.2, -0.8, 1.6, -1.2, 0.9, -1.6, 1.1][(n - 2) % 8]
    body = ""
    top = 280
    if lyric:
        body += f'<div class="ly" style="top:{top}px">{lyric}</div>'
        top += 150 if "<br>" in lyric else 125
    else:
        body += f'<div class="ly" style="top:{top}px;font-size:76px">«{song}»</div>'
        top += 130
    body += (f'<div class="cr" style="top:{top}px"><b>«{song}»</b><br>' + "<br>".join(credits) + '</div>')
    top += 50 + 38 * (len(credits) + 1)
    if note:
        body += f'<div class="nt" style="top:{top}px">{note}</div>'
    return f'''
<div class="a k" style="left:{x0 + 76}px;top:84px">Məktub №{n - 1}</div>
<img class="a" src="logo_white.png" style="left:{x0 + 832}px;top:62px;width:176px">
<div class="back" style="left:{x0 + 170}px;top:640px"></div>
<div class="sheet" data-rot="{rot}" style="left:{x0 + 200}px;top:170px;transform:rotate({rot}deg)">
 <div class="kime">Kimə:</div><div class="nm" style="color:{col}">{name}</div>{body}</div>
<div class="pocket" style="left:{x0 + 170}px;top:840px"></div>
<div class="seal" style="left:{x0 + 492}px;top:915px;z-index:4">103.3<br>FM</div>
<div class="a cta" style="left:{x0}px;top:1190px;width:{S}px">{cta.split("?")[0] + "?" if "?" in cta else ""}<span style="color:var(--gold)">{cta.split("?")[1] if "?" in cta else cta}</span></div>'''

html = f'''<!doctype html><html lang="az"><head><meta charset="utf-8"><title>Mahnı məktubu</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400..900;1,400..900&family=Inter:wght@300..800&family=Caveat:wght@500..700&display=swap" rel="stylesheet">
<style>
:root{{--t1:#0e5c68;--paper:#f6eedd;--ink:#1d2b2f;--wax:#b3262e;--gold:#e2bd72}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#000}}
#p{{position:relative;width:{9 * S}px;height:1350px;overflow:hidden;font-family:Inter;color:var(--paper);
 background:{",".join(f"radial-gradient(800px 650px at {X(i) + (420 if i % 2 else 660)}px {420 if i % 2 else 600}px,#137080,transparent 70%)" for i in range(1, 10))},linear-gradient(180deg,#0a4a54,#052a30)}}
#p::after{{content:"";position:absolute;inset:0;opacity:.16;mix-blend-mode:overlay;pointer-events:none;z-index:99;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
.a{{position:absolute}}
.env{{position:absolute;background:var(--paper);border-radius:10px;box-shadow:0 22px 40px rgba(0,0,0,.35);overflow:hidden}}
.env::before{{content:"";position:absolute;inset:0;background:linear-gradient(to bottom right,transparent 49.6%,rgba(29,43,47,.13) 50%,transparent 50.6%),linear-gradient(to bottom left,transparent 49.6%,rgba(29,43,47,.13) 50%,transparent 50.6%)}}
.env .flap{{position:absolute;left:0;top:0;width:100%;height:58%;background:#efe4cd;clip-path:polygon(0 0,100% 0,50% 100%)}}
.env .to{{position:absolute;left:36px;bottom:28px;font:700 50px/1 Caveat;color:var(--ink)}}
.env .to small{{display:block;font:500 25px/1 Caveat;color:#5d6a6d;margin-bottom:4px}}
.env .stp{{position:absolute;right:22px;top:20px;width:60px;height:74px;background:repeating-linear-gradient(45deg,#e2bd72 0 6px,#d7ad5c 6px 12px);outline:3px dotted var(--paper);outline-offset:-3px}}
.seal{{position:absolute;width:96px;height:96px;border-radius:50%;background:radial-gradient(circle at 38% 32%,#d8474e,#b3262e 55%,#7d141b);box-shadow:0 6px 12px rgba(0,0,0,.35),inset 0 0 0 7px rgba(0,0,0,.08);
 display:flex;align-items:center;justify-content:center;font:800 18px/1 Inter;color:rgba(255,230,220,.9);text-align:center}}
.k{{font:600 20px/1 Inter;letter-spacing:.32em;text-transform:uppercase;color:var(--gold)}}
.back{{position:absolute;width:740px;height:500px;background:#e9dcc1;border-radius:14px;box-shadow:0 30px 60px rgba(0,0,0,.4);z-index:1}}
.pocket{{position:absolute;width:740px;height:300px;background:var(--paper);border-radius:0 0 14px 14px;z-index:3;box-shadow:0 -6px 16px rgba(0,0,0,.12);clip-path:polygon(0 0,50% 42%,100% 0,100% 100%,0 100%)}}
.sheet{{position:absolute;width:680px;height:780px;background:var(--paper);border-radius:6px;box-shadow:0 18px 40px rgba(0,0,0,.3);z-index:2;
 background-image:repeating-linear-gradient(180deg,transparent 0 55px,rgba(14,92,104,.14) 55px 57px)}}
.sheet .kime{{position:absolute;left:50px;top:44px;font:600 30px/1 Caveat;color:#5d6a6d}}
.sheet .nm{{position:absolute;left:46px;top:74px;font:700 150px/1 Caveat;white-space:nowrap}}
.sheet .ly{{position:absolute;left:52px;right:44px;font:italic 600 46px/1.15 'Playfair Display';color:var(--ink)}}
.sheet .cr{{position:absolute;left:52px;right:44px;font:500 24px/1.55 Inter;color:#3a4a4e}}
.sheet .cr b{{color:var(--t1)}}
.sheet .nt{{position:absolute;left:52px;right:44px;font:600 34px/1.25 Caveat;color:var(--ink)}}
.cta{{text-align:center;z-index:5;font:600 30px/1 Inter;color:var(--paper)}}
</style></head><body><div id="p">

<!-- S1 cover -->
<div class="a k" style="left:76px;top:84px">Araz FM · Mahnı poçtu</div>
<img class="a" src="logo_white.png" style="left:832px;top:62px;width:176px">
{env(60, 170, -8, "Reyhan")}{env(500, 200, 6, "Sevil")}{env(250, 440, -2, "Leyla", 3)}{env(640, 470, 9, "Ceyran", 2)}
<div class="seal" style="left:575px;top:430px;z-index:4">103.3<br>FM</div>
<div class="a" style="left:76px;top:860px;width:930px;z-index:5">
 <div style="font:800 82px/1.02 'Playfair Display'">Adın mahnıdadırsa,<br><span style="font-style:italic;color:var(--gold)">sənə məktub var</span> 💌</div>
 <div style="font:500 28px/1.4 Inter;margin-top:24px;color:rgba(246,238,221,.85)">7 ad, 7 mahnı. Səsi aç 🔊, sürüşdür, adını tap, dostunu etiketlə →</div>
</div>
{"".join(letter(i + 2, d) for i, d in enumerate(L))}

<!-- S10 closing -->
<div class="a k" style="left:{X(9) + 76}px;top:84px">Son məktub</div>
<img class="a" src="logo_white.png" style="left:{X(9) + 832}px;top:62px;width:176px">
{env(X(9) + 330, 230, -4, "Sən?", 2, 460, 296)}
<div class="seal" style="left:{X(9) + 690}px;top:430px;z-index:4">103.3<br>FM</div>
<div class="a" style="left:{X(9) + 76}px;top:700px;width:930px;text-align:center;z-index:5">
 <div style="font:800 70px/1.05 'Playfair Display'">Adını <span style="font-style:italic;color:var(--gold)">tapmadın?</span></div>
 <div style="font:500 32px/1.45 Inter;margin-top:26px;color:rgba(246,238,221,.9)">Şərhdə adını yaz,<br>sənin adına mahnını biz tapaq 📻</div>
 <div style="font:600 24px/1 Inter;letter-spacing:.24em;margin-top:40px;color:var(--gold)">ARAZ FM · 103.3</div>
</div>
</div>
<script>
window.setT=function(t){{const e=1-Math.pow(1-Math.min(1,Math.max(0,(t-0.15)/0.9)),3);
 document.querySelectorAll('.sheet').forEach(el=>{{const ty=(1-e)*420;el.style.transform=`translateY(${{ty}}px) rotate(${{el.dataset.rot*e}}deg)`;el.style.clipPath=`inset(0 0 ${{Math.max(0,ty-185)}}px 0)`}})}};
</script></body></html>'''
open(sys.argv[1], "w").write(html)
