// VISGLOBAL Instagram posts. node build.js -> posts/*.png (1080x1350)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, 'posts');
fs.mkdirSync(OUT, { recursive: true });
const LOGO = path.join(__dirname, '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG');
const logo = (n, w) => fs.readFileSync(path.join(LOGO, n + '.svg'), 'utf8').replace(/width="\d+" height="\d+"/, `width="${w}"`);

const BLUE = '#123C8C', GREEN = '#13896F', MINT = '#6FE3C2', INK = '#0E1B3D', PAPER = '#F3F6FA';
const DARK_BG = `radial-gradient(120% 80% at 85% 10%, #1A4FB0 0%, transparent 60%), linear-gradient(160deg, #0D2A6E 0%, ${BLUE} 45%, #0F6A5E 100%)`;
const PLANE = 'M21 0c0-1.6-1.3-2.6-3-2.6H6L-5-19h-5l5.5 16.4H-12L-16-8h-4l2.5 8-2.5 8h4l4-5.4h7L-10 19h5L6 2.6h12c1.7 0 3-1 3-2.6z';

// decorative globe + flight path, drawn behind content
function deco({ cx = 880, cy = 1130, r = 520, stroke = '#fff', op = 0.1, path: p = 'M560 1215 C 740 1180, 880 1110, 985 1020', plane = [996, 1010, -42], col = MINT } = {}) {
  return `<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0" xmlns="http://www.w3.org/2000/svg">
    <g fill="none" stroke="${stroke}" stroke-opacity="${op}" stroke-width="2">
      <circle cx="${cx}" cy="${cy}" r="${r}"/><ellipse cx="${cx}" cy="${cy}" rx="${r * 0.45}" ry="${r}"/><ellipse cx="${cx}" cy="${cy}" rx="${r * 0.8}" ry="${r}"/>
      <line x1="${cx - r}" x2="${cx + r}" y1="${cy}" y2="${cy}"/><ellipse cx="${cx}" cy="${cy}" rx="${r}" ry="${r * 0.38}"/>
    </g>
    <path d="${p}" fill="none" stroke="${col}" stroke-width="4" stroke-dasharray="2 16" stroke-linecap="round" opacity=".9"/>
    <path d="${PLANE}" transform="translate(${plane[0]} ${plane[1]}) rotate(${plane[2]}) scale(2.2)" fill="${col}"/>
  </svg>`;
}

const css = `*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter;-webkit-font-smoothing:antialiased}
.post{width:1080px;height:1350px;position:relative;overflow:hidden}
.d{font-family:'Inter Display'}
.kick{font-size:26px;letter-spacing:.24em;font-weight:700;text-transform:uppercase}
.chip{display:inline-flex;align-items:center;height:64px;padding:0 30px;border-radius:32px;font-size:30px;font-weight:600}
.foot{position:absolute;left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-size:26px}
.pin{display:inline-flex;align-items:center;gap:12px}
.dots{display:flex;gap:10px}.dots i{width:12px;height:12px;border-radius:50%;background:currentColor;opacity:.3}.dots i.on{opacity:1}`;

const pinIcon = c => `<svg width="26" height="32" viewBox="0 0 26 32"><path d="M13 31C13 31 1 19 1 12a12 12 0 0 1 24 0c0 7-12 19-12 19z" fill="none" stroke="${c}" stroke-width="2.6"/><circle cx="13" cy="12" r="4.2" fill="${c}"/></svg>`;
const ADDRESS = 'Çinar Park Biznes Mərkəzi';
const dots = (n, i) => `<div class="dots">${Array.from({ length: n }, (_, k) => `<i class="${k === i ? 'on' : ''}"></i>`).join('')}</div>`;

// line icons (64x64)
const ico = {
  check: c => `<svg width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="${c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10 14h36a6 6 0 0 1 6 6v18a6 6 0 0 1-6 6H28l-10 9v-9h-8a6 6 0 0 1-6-6V20a6 6 0 0 1 6-6z"/><path d="M20 29l7 7 13-13"/></svg>`,
  form: c => `<svg width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="${c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M16 6h22l12 12v36a4 4 0 0 1-4 4H16a4 4 0 0 1-4-4V10a4 4 0 0 1 4-4z"/><path d="M38 6v12h12M21 30h22M21 39h22M21 48h12"/></svg>`,
  book: c => `<svg width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="${c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 54V26l14-8 14 8v28M6 54h52M14 34h4M22 34h4M14 43h4M22 43h4"/><path d="${PLANE}" transform="translate(46 20) rotate(-35) scale(.62)" fill="${c}" stroke="none"/></svg>`,
  cal: c => `<svg width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="${c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="12" width="48" height="44" rx="6"/><path d="M8 24h48M20 6v12M44 6v12"/><path d="M23 40l6 6 12-12"/></svg>`,
};

const posts = {};

// ---------- 1. Launch ----------
posts['01-tanitim'] = `<div class="post" style="background:${DARK_BG};color:#fff">
  ${deco()}
  <div style="position:absolute;left:80px;top:80px">${logo('visglobal-ufuqi-tund-fon', 330)}</div>
  <div style="position:absolute;left:80px;top:330px;width:900px">
    <div class="kick" style="color:${MINT}">Yeni · fəaliyyətə başladıq</div>
    <div class="d" style="font-size:112px;font-weight:800;line-height:1.02;letter-spacing:-.02em;margin-top:34px">Vizaya gedən<br>yolda yanınızdayıq</div>
    <div style="font-size:36px;line-height:1.45;margin-top:40px;color:#DCE6F5;width:800px">ABŞ, Böyük Britaniya və Şengen vizaları üçün peşəkar dəstək</div>
    <div style="display:flex;gap:14px;margin-top:50px">
      ${['ABŞ', 'Böyük Britaniya', 'Şengen'].map(t => `<span class="chip" style="background:#ffffff1f;border:1.5px solid #ffffff40">${t}</span>`).join('')}
    </div>
  </div>
  <div class="foot" style="color:#DCE6F5"><span class="pin">${pinIcon(MINT)} ${ADDRESS}</span><span style="font-weight:600">Direct-ə yazın →</span></div>
</div>`;

// ---------- 2. Services carousel ----------
posts['02-xidmetler-1'] = `<div class="post" style="background:${DARK_BG};color:#fff">
  ${deco({ cx: 540, cy: 1250, r: 600, path: 'M560 1215 C 740 1180, 880 1110, 985 1020', plane: [996, 1010, -42] })}
  <div style="position:absolute;left:80px;top:80px">${logo('visglobal-ufuqi-tund-fon', 300)}</div>
  <div style="position:absolute;left:80px;top:360px;width:920px">
    <div class="kick" style="color:${MINT}">Xidmətlərimiz</div>
    <div class="d" style="font-size:120px;font-weight:800;line-height:1;letter-spacing:-.02em;margin-top:34px">Müraciətdən<br>görüş gününə<br>qədər</div>
    <div style="font-size:36px;line-height:1.45;margin-top:40px;color:#DCE6F5">Viza prosesinin hər mərhələsində sizə dəstək oluruq.</div>
  </div>
  <div class="foot" style="color:#fff">${dots(4, 0)}<span style="font-weight:600;font-size:28px">Sürüşdürün →</span></div>
</div>`;

const card = (title, sub, c1) => `<div style="background:#fff;border-radius:28px;padding:34px 36px;box-shadow:0 1px 0 #DCE3EC">
  <div class="d" style="font-size:44px;font-weight:700;color:${INK}">${title}</div><div style="font-size:26px;color:#5B6678;margin-top:8px">${sub}</div></div>`;
posts['02-xidmetler-2'] = `<div class="post" style="background:${PAPER};color:${INK}">
  ${deco({ stroke: BLUE, op: 0.06, cx: 980, cy: 200, r: 420, path: 'M660 330 C 780 280, 880 190, 975 90', plane: [984, 80, -48], col: GREEN })}
  <div style="position:absolute;left:80px;top:120px;width:920px">
    <div class="kick" style="color:${GREEN}">Hansı vizalar?</div>
    <div class="d" style="font-size:84px;font-weight:800;line-height:1.05;letter-spacing:-.02em;margin-top:26px">3 istiqamət,<br>3 viza növü</div>
  </div>
  <div style="position:absolute;left:80px;right:80px;top:470px">
    <div style="font-size:24px;letter-spacing:.18em;font-weight:700;color:#8A93A3">ÖLKƏLƏR</div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;margin-top:20px">
      ${[['ABŞ', 'Amerika Birləşmiş Ştatları'], ['UK', 'Böyük Britaniya'], ['Şengen', 'Avropanın Şengen zonası']].map(([a, b]) => `<div style="background:${BLUE};color:#fff;border-radius:28px;padding:34px 30px;height:200px;display:flex;flex-direction:column;justify-content:space-between">
        <div class="d" style="font-size:56px;font-weight:800">${a}</div><div style="font-size:24px;color:#C9D6EE;line-height:1.3">${b}</div></div>`).join('')}
    </div>
    <div style="font-size:24px;letter-spacing:.18em;font-weight:700;color:#8A93A3;margin-top:56px">VİZA NÖVLƏRİ</div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;margin-top:20px">
      ${card('Səyahət', 'turizm, qonaq', GREEN)}${card('Təhsil', 'tələbə vizası', GREEN)}${card('Biznes', 'iş səfərləri', GREEN)}
    </div>
  </div>
  <div class="foot" style="color:${BLUE}">${dots(4, 1)}<span style="font-size:24px;color:#8A93A3;font-weight:600">@visglobal.azerbaijan</span></div>
</div>`;

const svc = [['check', 'Konsultasiya', 'və uyğunluğun yoxlanılması'], ['form', 'Müraciət forması', 'düzgün və diqqətlə doldurulur'],
  ['book', 'Otel və aviabilet', 'bronlarının hazırlanması'], ['cal', 'Görüş günü', 'konsulluqdan randevunun götürülməsi']];
posts['02-xidmetler-3'] = `<div class="post" style="background:${PAPER};color:${INK}">
  <div style="position:absolute;left:80px;top:120px;width:920px">
    <div class="kick" style="color:${GREEN}">Nə edirik?</div>
    <div class="d" style="font-size:84px;font-weight:800;line-height:1.05;letter-spacing:-.02em;margin-top:26px">Sənədləri biz<br>hazırlayırıq</div>
  </div>
  <div style="position:absolute;left:80px;right:80px;top:450px;display:flex;flex-direction:column;gap:20px">
    ${svc.map(([i, t, s], k) => `<div style="background:#fff;border-radius:28px;padding:30px 36px;display:flex;align-items:center;gap:34px;box-shadow:0 1px 0 #DCE3EC">
      <div style="width:104px;height:104px;border-radius:26px;background:linear-gradient(135deg,${BLUE},${GREEN});display:flex;align-items:center;justify-content:center;flex:none">${ico[i]('#fff')}</div>
      <div style="flex:1"><div class="d" style="font-size:44px;font-weight:700">${t}</div><div style="font-size:28px;color:#5B6678;margin-top:6px">${s}</div></div>
      <div class="d" style="font-size:40px;font-weight:700;color:#C3CBD7">0${k + 1}</div></div>`).join('')}
  </div>
  <div class="foot" style="color:${BLUE}">${dots(4, 2)}<span style="font-size:24px;color:#8A93A3;font-weight:600">@visglobal.azerbaijan</span></div>
</div>`;

posts['02-xidmetler-4'] = `<div class="post" style="background:${DARK_BG};color:#fff">
  ${deco({ cx: 200, cy: 1200, r: 560, path: 'M560 1215 C 740 1180, 880 1110, 985 1020', plane: [996, 1010, -42] })}
  <div style="position:absolute;left:0;right:0;top:250px;display:flex;flex-direction:column;align-items:center;text-align:center">
    ${logo('visglobal-ikon-tund-fon', 220)}
    <div class="d" style="font-size:96px;font-weight:800;line-height:1.05;letter-spacing:-.02em;margin-top:56px">Səfərinizi<br>planlayırsınız?</div>
    <div style="font-size:38px;line-height:1.45;margin-top:36px;color:#DCE6F5;width:780px">Konsultasiya üçün bizə yazın, sizin üçün uyğun yolu birlikdə müəyyən edək.</div>
    <div style="margin-top:56px;background:#fff;color:${BLUE};border-radius:44px;height:88px;padding:0 54px;display:flex;align-items:center;font-size:34px;font-weight:700">Direct-ə yazın</div>
  </div>
  <div class="foot" style="color:#DCE6F5">${dots(4, 3)}<span class="pin">${pinIcon(MINT)} ${ADDRESS}</span></div>
</div>`;

// ---------- 3. 31 December: Solidarity Day + New Year ----------
const AZ = ['#00B5E2', '#EF3340', '#509E2F'];
let snow = '';
for (let i = 0; i < 70; i++) {
  const x = (i * 157.3) % 1080, y = (i * 263.7) % 1350, r = 1.5 + (i % 4);
  snow += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="#fff" opacity="${0.15 + (i % 5) * 0.08}"/>`;
}
posts['03-31-dekabr'] = `<div class="post" style="background:radial-gradient(90% 60% at 50% 30%, #1B4AA8 0%, #0B1E4F 70%);color:#fff">
  <svg width="1080" height="1350" style="position:absolute;inset:0">${snow}</svg>
  ${deco({ cx: 540, cy: 1420, r: 640, op: 0.09, path: 'M90 1200 C 380 1130, 700 1130, 960 1185', plane: [978, 1189, 12] })}
  <div style="position:absolute;left:80px;top:80px">${logo('visglobal-ufuqi-tund-fon', 300)}</div>
  <div style="position:absolute;left:0;right:0;top:330px;text-align:center;display:flex;flex-direction:column;align-items:center">
    <div class="d" style="font-size:230px;font-weight:800;letter-spacing:-.03em;line-height:.9">31</div>
    <div class="kick" style="margin-top:14px;font-size:34px;letter-spacing:.4em">DEKABR</div>
    <div style="display:flex;margin-top:50px;border-radius:6px;overflow:hidden">${AZ.map(c => `<div style="width:110px;height:10px;background:${c}"></div>`).join('')}</div>
    <div class="d" style="font-size:58px;font-weight:700;line-height:1.2;margin-top:50px;width:900px">Dünya Azərbaycanlılarının<br>Həmrəyliyi Günü və<br>Yeni iliniz mübarək!</div>
    <div style="font-size:34px;line-height:1.5;color:#DCE6F5;margin-top:40px;width:820px">Yeni ildə arzuladığınız bütün səfərlər və yeni başlanğıclar reallığa çevrilsin.</div>
  </div>
  <div class="foot" style="justify-content:center;flex-direction:column;gap:10px;color:#DCE6F5"><span style="font-size:26px;letter-spacing:.2em;font-weight:600">VISGLOBAL KOMANDASI</span><span style="font-size:24px;opacity:.7">@visglobal.azerbaijan</span></div>
</div>`;

const html = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${css}</style></head><body>${Object.entries(posts).map(([k, v]) => `<section id="p-${k}">${v}</section>`).join('')}</body></html>`;

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await pg.setContent(html);
  await pg.evaluate(() => document.fonts.ready);
  for (const k of Object.keys(posts)) await (await pg.$(`#p-${k} .post`)).screenshot({ path: path.join(OUT, k + '.png') });
  await b.close();
  console.log(fs.readdirSync(OUT));
})();
