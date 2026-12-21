// VISGLOBAL brand guide (PDF). node guide.js -> VISGLOBAL-loqo/VISGLOBAL-brend-telimati.pdf
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const PKG = path.join(__dirname, 'VISGLOBAL-loqo');
const svg = n => fs.readFileSync(path.join(PKG, 'SVG', n + '.svg'), 'utf8').replace(/width="\d+" height="\d+"/, 'width="100%" height="100%"');
const BLUE = '#123C8C', GREEN = '#13896F', MINT = '#6FE3C2', INK = '#16213A', MUTED = '#6B7585', PAPER = '#F6F7F9';
const GRAD = `linear-gradient(135deg,${BLUE},${GREEN})`;
const W = 1600, H = 900;

function cmyk(hex) {
  const [r, g, b] = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255);
  const k = 1 - Math.max(r, g, b);
  const f = x => Math.round(k === 1 ? 0 : (1 - x - k) / (1 - k) * 100);
  return `${f(r)} ${f(g)} ${f(b)} ${Math.round(k * 100)}`;
}
const rgb = hex => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16)).join(' ');

const box = (inner, w, h, extra = '') => `<div style="width:${w}px;height:${h}px;${extra}">${inner}</div>`;
let page = 0;
const slide = (body, bg = '#fff', dark = false) => {
  page++;
  return `<section class="slide" style="background:${bg}">${body}
  <div class="foot" style="color:${dark ? '#ffffff88' : '#9AA2AF'}"><span>VISGLOBAL · brend təlimatı</span><span>${page}</span></div></section>`;
};
const head = (kicker, title) => `<div style="position:absolute;left:80px;top:64px"><div class="kicker">${kicker}</div><div class="h1">${title}</div></div>`;

const css = `@page{size:${W}px ${H}px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter;color:${INK};-webkit-print-color-adjust:exact;print-color-adjust:exact}
.slide{width:${W}px;height:${H}px;position:relative;overflow:hidden;page-break-after:always}
.kicker{font-size:14px;letter-spacing:.22em;font-weight:700;color:#8A93A3;text-transform:uppercase}
.h1{font-size:42px;font-weight:800;margin-top:12px}
.foot{position:absolute;left:80px;right:80px;bottom:36px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.14em;font-weight:600;text-transform:uppercase}
.tile{border-radius:20px;display:flex;align-items:center;justify-content:center;position:relative}
.cap{position:absolute;left:22px;bottom:16px;font-size:12px;letter-spacing:.1em;font-weight:700;text-transform:uppercase;color:#7B8494}
.note{font-size:17px;line-height:1.6;color:#3B4556}`;

const slides = [];

// 1 cover
slides.push(slide(`
  <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px">
    ${box(svg('visglobal-ufuqi-ag'), 760, 253)}
    <div style="color:#fff;font-size:22px;letter-spacing:.3em;font-weight:600;opacity:.85">BREND TƏLİMATI</div>
  </div>`, GRAD, true));

// 2 versions
slides.push(slide(`${head('Loqo', 'Loqo versiyaları')}
  <div style="position:absolute;left:80px;right:80px;top:200px;bottom:96px;display:grid;grid-template-columns:1.4fr 1fr;grid-template-rows:1fr 1fr;gap:20px">
    <div class="tile" style="background:${PAPER}">${box(svg('visglobal-ufuqi-reng'), 560, 186)}<span class="cap">Əsas · üfüqi</span></div>
    <div class="tile" style="background:${PAPER};grid-row:span 2">${box(svg('visglobal-saquli-reng'), 360, 288)}<span class="cap">Şaquli</span></div>
    <div style="display:grid;grid-template-columns:1fr 1.6fr;gap:20px">
      <div class="tile" style="background:${PAPER}">${box(svg('visglobal-ikon-reng'), 150, 150)}<span class="cap">İkon</span></div>
      <div class="tile" style="background:${PAPER}">${box(svg('visglobal-yazi-reng'), 300, 81)}<span class="cap">Yalnız yazı</span></div>
    </div>
  </div>`));

// 3 colour versions
const cv = [['visglobal-ufuqi-reng', PAPER, 'Rəngli · açıq fon'], ['visglobal-ufuqi-tund-fon', '#0E1B33', 'Rəngli · tünd fon'],
  ['visglobal-ufuqi-ag', GRAD, 'Ağ · rəngli və ya foto fon'], ['visglobal-ufuqi-qara', '#fff', 'Qara · birrəngli çap']];
slides.push(slide(`${head('Loqo', 'Rəng versiyaları')}
  <div style="position:absolute;left:80px;right:80px;top:200px;bottom:96px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:20px">
    ${cv.map(([n, bg, t]) => `<div class="tile" style="background:${bg};${bg === '#fff' ? 'box-shadow:inset 0 0 0 1px #E3E6EB' : ''}">${box(svg(n), 450, 150)}<span class="cap" style="${bg === PAPER || bg === '#fff' ? '' : 'color:#ffffffb0'}">${t}</span></div>`).join('')}
  </div>`));

// 4 clear space & minimum size (clear space = height of the letter "v")
slides.push(slide(`${head('Loqo', 'Qoruyucu sahə və minimum ölçü')}
  <div style="position:absolute;left:80px;top:210px;width:860px;height:560px;background:${PAPER};border-radius:20px;display:flex;align-items:center;justify-content:center">
    <div style="position:relative;padding:50px;border:2px dashed #C3CAD5">
      ${box(svg('visglobal-ufuqi-reng'), 600, 200)}
      ${['top:0;left:50%;transform:translate(-50%,0)', 'bottom:0;left:50%;transform:translate(-50%,0)', 'left:0;top:50%;transform:translate(0,-50%)', 'right:0;top:50%;transform:translate(0,-50%)']
        .map(p => `<div style="position:absolute;${p};width:50px;height:50px;display:flex;align-items:center;justify-content:center;font-family:'Inter Display';font-weight:700;font-size:40px;color:#C3CAD5">x</div>`).join('')}
    </div>
  </div>
  <div style="position:absolute;left:1010px;top:214px;width:510px">
    <div style="font-size:22px;font-weight:700">Qoruyucu sahə</div>
    <p class="note" style="margin-top:10px">Loqonun ətrafında ən azı <b>x</b> qədər boş sahə saxlayın. Burada x yazıdakı «v» hərfinin hündürlüyüdür. Bu sahəyə mətn, şəkil və ya başqa element girməməlidir.</p>
    <div style="font-size:22px;font-weight:700;margin-top:40px">Minimum ölçü</div>
    <div style="margin-top:18px;display:flex;align-items:flex-end;gap:36px">
      <div>${box(svg('visglobal-ufuqi-reng'), 120, 40)}<div style="font-size:14px;color:${MUTED};margin-top:10px">Üfüqi: 120 px · 30 mm</div></div>
      <div>${box(svg('visglobal-ikon-reng'), 24, 24)}<div style="font-size:14px;color:${MUTED};margin-top:10px">İkon: 24 px · 7 mm</div></div>
    </div>
    <p class="note" style="margin-top:22px">Daha kiçik ölçüdə yazı oxunmur. Belə hallarda yalnız ikondan istifadə edin.</p>
  </div>`));

// 5 colours
const cols = [['Royal Blue', BLUE, 'Əsas rəng: «vis» yazısı, ikon'], ['Teal Green', GREEN, 'Əsas rəng: «global» yazısı, təyyarə'], ['Mint', MINT, 'Yalnız tünd fonda aksent']];
slides.push(slide(`${head('Rənglər', 'Rəng palitrası')}
  <div style="position:absolute;left:80px;right:80px;top:200px;height:420px;display:grid;grid-template-columns:1fr 1fr 1fr 1.25fr;gap:20px">
    ${cols.map(([n, h, u]) => `<div style="border-radius:20px;overflow:hidden;box-shadow:inset 0 0 0 1px #E3E6EB;display:flex;flex-direction:column">
      <div style="flex:1;background:${h}"></div>
      <div style="padding:20px 22px;font-size:14px;line-height:1.8;color:#3B4556"><div style="font-size:19px;font-weight:700;color:${INK}">${n}</div>
      HEX ${h}<br>RGB ${rgb(h)}<br>CMYK ${cmyk(h)}</div></div>`).join('')}
    <div style="border-radius:20px;overflow:hidden;box-shadow:inset 0 0 0 1px #E3E6EB;display:flex;flex-direction:column">
      <div style="flex:1;background:${GRAD}"></div>
      <div style="padding:20px 22px;font-size:14px;line-height:1.8;color:#3B4556"><div style="font-size:19px;font-weight:700;color:${INK}">Brend qradiyenti</div>
      135° · ${BLUE} → ${GREEN}<br>İkon, avatar və fonlar üçün</div></div>
  </div>
  <div style="position:absolute;left:80px;top:650px;width:1100px">
    ${cols.map(([n, , u]) => `<p class="note"><b>${n}</b>: ${u.split(': ')[1] || u}</p>`).join('')}
    <p class="note" style="margin-top:8px;color:${MUTED}">CMYK dəyərləri təxminidir. Çapdan əvvəl mətbəədə sınaq çapı ilə yoxlayın.</p>
  </div>`));

// 6 typography
slides.push(slide(`${head('Şrift', 'Tipoqrafiya')}
  <div style="position:absolute;left:80px;top:210px;width:680px;height:560px;background:${PAPER};border-radius:20px;padding:48px">
    <div class="kicker">Başlıqlar və loqo yazısı</div>
    <div style="font-family:'Inter Display';font-weight:700;font-size:96px;letter-spacing:-.02em;margin-top:20px;line-height:1">Inter Display</div>
    <div style="font-family:'Inter Display';font-weight:700;font-size:34px;margin-top:26px;color:#3B4556">Aa Bb Cc Çç Əə Ğğ Iı İi Öö Şş Üü</div>
    <div style="font-family:'Inter Display';font-weight:700;font-size:34px;margin-top:8px;color:#3B4556">0123456789</div>
    <p class="note" style="margin-top:30px">Loqodakı yazı Inter Display Bold ilə qurulub və əyrilərə çevrilib. Başlıqlarda Bold və SemiBold çəkiləri istifadə olunur.</p>
  </div>
  <div style="position:absolute;left:800px;top:210px;width:720px;height:560px;background:${PAPER};border-radius:20px;padding:48px">
    <div class="kicker">Əsas mətn</div>
    <div style="font-family:Inter;font-weight:400;font-size:96px;margin-top:20px;line-height:1">Inter</div>
    <p style="font-size:22px;line-height:1.6;margin-top:26px;color:#3B4556">Viza sənədlərinizi biz hazırlayırıq: müraciətdən təsdiqə qədər hər addımda yanınızdayıq.</p>
    <p class="note" style="margin-top:30px">Mətnlərdə Regular, vurğular üçün SemiBold istifadə olunur. Hər iki şrift pulsuzdur (SIL Open Font License) və Azərbaycan hərflərini tam dəstəkləyir.</p>
  </div>`));

// 7 don'ts
const bad = (inner, t) => `<div style="display:flex;flex-direction:column;gap:14px">
  <div class="tile" style="height:250px;background:${PAPER};overflow:hidden">${inner}
    <div style="position:absolute;right:16px;top:12px;width:36px;height:36px;border-radius:50%;background:#E5484D;color:#fff;font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center">✕</div></div>
  <div style="font-size:16px;color:#3B4556">${t}</div></div>`;
slides.push(slide(`${head('Qaydalar', 'Belə etməyin')}
  <div style="position:absolute;left:80px;right:80px;top:210px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px">
    ${bad(box(svg('visglobal-ufuqi-reng'), 230, 77, 'transform:scaleX(1.35) scaleY(.75)'), 'Loqonu uzatmayın və sıxmayın')}
    ${bad(box(svg('visglobal-ufuqi-reng'), 300, 100, 'filter:hue-rotate(150deg)'), 'Rəngləri dəyişməyin')}
    ${bad(box(svg('visglobal-ufuqi-reng'), 300, 100, 'transform:rotate(-14deg)'), 'Loqonu döndərməyin')}
    ${bad(`<div style="position:absolute;inset:0;background:repeating-linear-gradient(45deg,#7FA7D9 0 14px,#E9B44C 14px 28px)"></div>${box(svg('visglobal-ufuqi-reng'), 300, 100, 'position:relative')}`, 'Qarışıq fonda rəngli versiyanı qoymayın')}
  </div>
  <p class="note" style="position:absolute;left:80px;top:600px;width:1100px">Loqoya kölgə, kontur və ya effekt əlavə etməyin. İkon ilə yazının yerini və ölçü nisbətini dəyişməyin. Həmişə hazır fayllardan istifadə edin.</p>`));

const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${slides.join('')}</body></html>`;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.setContent(html);
  await pg.evaluate(() => document.fonts.ready);
  const out = path.join(PKG, 'VISGLOBAL-brend-telimati.pdf');
  await pg.pdf({ path: out, width: W + 'px', height: H + 'px', printBackground: true, preferCSSPageSize: true });
  await b.close();
  console.log(out);
})();
