// VISGLOBAL — client presentation (PDF). node presentation.js -> VISGLOBAL-loqo-teqdimati.pdf
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { concepts, lockup } = require('./build.js');

const W = 1600, H = 900;
const INK = '#16213A', MUTED = '#6B7585', PAPER = '#F6F7F9';

const variants = [
  {
    n: 3, title: 'V monoqram',
    idea: '<b>V</b> hərfi təyyarənin qalxış xəttindən yaranır: sol qolu möhkəm dayaq, sağ qolu isə yuxarı qalxan uçuş trayektoriyasıdır. Arxa plandakı incə qlobus xətləri dünyanı, göydən yaşıla keçən qradiyent isə hərəkəti və inkişafı ifadə edir.',
    mood: 'Müasir · dinamik · texnoloji',
    best: 'Sosial media, sayt, mobil tətbiq',
  },
  {
    n: 7, title: 'G-qlobus',
    idea: 'Yer kürəsi «Global» sözünün <b>G</b> hərfinə çevrilir. G-nin orta xətti ekvatordur, təyyarə isə hərfin açıq hissəsindən çıxır. Bu, dünyaya açılan yoldur. Sadə, güclü forma kiçik ölçüdə də aydın oxunur.',
    mood: 'Güclü · korporativ · etibarlı',
    best: 'Ofis lövhəsi, rəsmi sənədlər, vizit kartı',
  },
  {
    n: 8, title: 'Pasport',
    idea: 'Vizanın evi pasportdur. Qlobus gerbli pasportdan havaya qalxan təyyarə müştərinin yolunu göstərir: sənədlər hazırdır, səyahət başlayır. İsti ərik rəngli aksent brendə səmimiyyət qatır.',
    mood: 'Aydın · isti · yaxın',
    best: 'Reklam, Instagram, çap materialları',
  },
  {
    n: 14, title: 'Viza möhürü',
    idea: '<b>VIS</b> hissəsi pasporta yenicə vurulmuş viza möhürü kimi təqdim olunur. Möhür təsdiqin və uğurlu nəticənin simvoludur. Şirkətin müştəriyə verdiyi əsas vəd də budur. Ayrıca işarəyə ehtiyac yoxdur, ideya adın özündədir.',
    mood: 'Yaddaqalan · cəsarətli · fərqli',
    best: 'Brendinq, stikerlər, sosial media',
  },
].map((v, i) => ({ ...v, k: i + 1, c: concepts.find(c => c.n === v.n) }));

const css = `
@page{size:${W}px ${H}px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter;color:${INK};-webkit-print-color-adjust:exact;print-color-adjust:exact}
.slide{width:${W}px;height:${H}px;position:relative;overflow:hidden;page-break-after:always;background:#fff}
.lock{display:flex;align-items:center;gap:.28em}
.wm{line-height:1;white-space:nowrap}
.foot{position:absolute;left:72px;right:72px;bottom:34px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.14em;color:#9AA2AF;font-weight:600;text-transform:uppercase}
.kicker{font-size:14px;letter-spacing:.22em;font-weight:700;color:#8A93A3;text-transform:uppercase}
.tile{border-radius:20px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.cap{position:absolute;left:20px;bottom:14px;font-size:11px;letter-spacing:.12em;color:#7B8494;text-transform:uppercase;font-weight:700}
.app{width:150px;height:150px;border-radius:36px;display:flex;align-items:center;justify-content:center;box-shadow:0 12px 30px #0003}
.chip{width:56px;height:56px;border-radius:50%;box-shadow:inset 0 0 0 1px #0001}
`;

function icon(v, cols, bg, id, box) {
  const c = v.c;
  return `<div style="width:${box}px;height:${box}px">${c.icon(cols, bg, id)}</div>`;
}

function cover() {
  return `<section class="slide" style="background:#0E1B33;color:#fff">
    <div style="position:absolute;right:-220px;top:-220px;width:900px;height:900px;border-radius:50%;border:1px solid #ffffff14"></div>
    <div style="position:absolute;right:-80px;top:-80px;width:620px;height:620px;border-radius:50%;border:1px solid #ffffff14"></div>
    <div style="position:absolute;right:60px;top:60px;width:340px;height:340px;border-radius:50%;border:1px solid #ffffff1f"></div>
    <div style="position:absolute;left:110px;top:270px">
      <div class="kicker" style="color:#7FC8A2">Loqo təqdimatı</div>
      <div style="font-size:128px;font-weight:800;letter-spacing:.02em;margin-top:22px;line-height:1">VISGLOBAL</div>
      <div style="font-size:30px;font-weight:300;margin-top:30px;color:#C9D1DD">4 konsepsiya · seçiminiz üçün</div>
    </div>
    <div style="position:absolute;left:110px;bottom:90px;display:flex;gap:56px;align-items:center;opacity:.95">
      ${variants.map((v, i) => `<div style="display:flex;align-items:center;gap:14px"><span style="font-size:13px;font-weight:700;color:#7FC8A2">0${v.k}</span><span style="font-size:17px;color:#fff">${v.title}</span></div>`).join('')}
    </div>
  </section>`;
}

function overview() {
  return `<section class="slide" style="background:${PAPER}">
    <div style="position:absolute;left:72px;top:60px"><div class="kicker">Ümumi baxış</div>
      <div style="font-size:40px;font-weight:700;margin-top:12px">Dörd fərqli istiqamət</div></div>
    <div style="position:absolute;left:72px;right:72px;top:180px;bottom:90px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:20px">
      ${variants.map(v => `<div class="tile" style="background:#fff;box-shadow:0 1px 0 #E3E6EB">
        <span style="position:absolute;left:26px;top:22px;font-size:14px;font-weight:700;color:#8A93A3;letter-spacing:.08em">VARİANT ${v.k} · ${v.title.toUpperCase()}</span>
        ${lockup(v.c, v.c.light, '#fff', 'ov' + v.n, v.c.htmlIcon ? 66 : 50, 128)}</div>`).join('')}
    </div>
    <div class="foot"><span>VISGLOBAL · loqo təqdimatı</span><span>2</span></div>
  </section>`;
}

function card(v, side) {
  const c = v.c;
  if (side === 'front') {
    return `<div style="width:260px;height:150px;border-radius:12px;background:${c.darkBg};display:flex;align-items:center;justify-content:center;box-shadow:0 18px 36px #0003;transform:rotate(-4deg) translate(-28px,-14px);position:absolute">
      ${lockup(c, c.dark, c.darkCut || c.darkBg, 'cf' + v.n, c.htmlIcon ? 26 : 21, 54)}</div>`;
  }
  return `<div style="width:260px;height:150px;border-radius:12px;background:#fff;box-shadow:0 12px 28px #0002;transform:rotate(3deg) translate(40px,24px);position:absolute;padding:26px 28px;display:flex;flex-direction:column;justify-content:space-between">
    <div style="transform:scale(.9);transform-origin:left top">${lockup(c, c.light, '#fff', 'cb' + v.n, c.htmlIcon ? 20 : 16, 40)}</div>
    <div style="font-size:10px;line-height:1.6;color:#8A93A3">Ad Soyad · Vəzifə<br>Telefon · E-poçt</div></div>`;
}

function variantSlide(v, page) {
  const c = v.c;
  const appCut = c.appCut || c.appBg;
  const sw = c.swatches.map(([n, val]) => `<div style="display:flex;align-items:center;gap:14px"><div class="chip" style="background:${val}"></div>
    <div><div style="font-size:15px;font-weight:600">${n}</div><div style="font-size:13px;color:${MUTED}">${val.startsWith('#') ? val : 'qradiyent'}</div></div></div>`).join('');
  return `<section class="slide" style="background:#fff">
    <div style="position:absolute;left:0;top:0;width:1000px;height:560px;background:${PAPER};display:flex;align-items:center;justify-content:center">
      <span class="kicker" style="position:absolute;left:72px;top:56px">Variant ${v.k}</span>
      ${lockup(c, c.light, PAPER, 'h' + v.n, c.htmlIcon ? 104 : 80, 196)}
    </div>
    <div style="position:absolute;left:1060px;top:56px;width:470px">
      <div class="kicker">Variant ${v.k} / 4</div>
      <div style="font-size:44px;font-weight:800;margin-top:12px">${v.title}</div>
      <p style="font-size:17px;line-height:1.6;color:#3B4556;margin-top:22px">${v.idea}</p>
      <div style="margin-top:28px;display:grid;grid-template-columns:130px 1fr;row-gap:12px;font-size:15px">
        <span style="color:${MUTED}">Xarakter</span><span style="font-weight:600">${v.mood}</span>
        <span style="color:${MUTED}">Ən yaxşı yeri</span><span style="font-weight:600">${v.best}</span>
      </div>
      <div style="margin-top:30px;display:flex;flex-direction:column;gap:12px">${sw}</div>
    </div>
    <div style="position:absolute;left:24px;top:584px;width:952px;height:270px;display:grid;grid-template-columns:1.25fr .8fr 1.15fr;gap:16px">
      <div class="tile" style="background:${c.darkBg}">${lockup(c, c.dark, c.darkCut || c.darkBg, 'd' + v.n, c.htmlIcon ? 42 : 34, 86)}<span class="cap" style="color:#ffffffb0">Tünd fonda</span></div>
      <div class="tile" style="background:#E9ECF0"><div class="app" style="background:${c.appBg}">${icon(v, { ...c.dark, ...c.app }, appCut, 'a' + v.n, c.htmlIcon ? 130 : 118)}</div><span class="cap">İkon · avatar</span></div>
      <div class="tile" style="background:#DDE2E8">${card(v, 'back')}${card(v, 'front')}<span class="cap">Vizit kartı</span></div>
    </div>
    <div class="foot" style="left:1060px"><span>VISGLOBAL · loqo təqdimatı</span><span>${page}</span></div>
  </section>`;
}

function closing(page) {
  return `<section class="slide" style="background:#0E1B33;color:#fff">
    <div style="position:absolute;left:110px;top:110px;width:760px">
      <div class="kicker" style="color:#7FC8A2">Növbəti addım</div>
      <div style="font-size:60px;font-weight:800;margin-top:18px;line-height:1.1">Hansı variant sizə daha yaxındır?</div>
      <p style="font-size:20px;line-height:1.6;color:#C9D1DD;margin-top:28px">Bəyəndiyiniz variantın nömrəsini bildirin. Rəng, yazı və ya detallarla bağlı istəkləriniz varsa, onları da qeyd edin. Seçilən loqonu sizin rəyinizə uyğun olaraq son formaya salacağıq.</p>
    </div>
    <div style="position:absolute;left:110px;bottom:110px;display:grid;grid-template-columns:repeat(4,250px);gap:20px">
      ${variants.map(v => `<div style="border:1px solid #ffffff2a;border-radius:16px;padding:20px 22px"><div style="font-size:13px;color:#7FC8A2;font-weight:700;letter-spacing:.14em">VARİANT ${v.k}</div><div style="font-size:20px;font-weight:600;margin-top:6px">${v.title}</div></div>`).join('')}
    </div>
    <div style="position:absolute;right:110px;top:120px;width:470px;border-left:1px solid #ffffff2a;padding-left:40px">
      <div class="kicker" style="color:#9AA2AF">Seçimdən sonra təhvil veriləcək</div>
      <ul style="list-style:none;margin-top:20px;font-size:18px;line-height:2.1;color:#E4E9F0">
        <li>— Vektor fayllar (SVG, PDF)</li><li>— PNG: rəngli, ağ və qara variantlar</li>
        <li>— Şaquli və üfüqi versiyalar, ayrıca ikon</li><li>— Sosial media avatarı</li>
        <li>— Rəng palitrası və şrift təlimatı</li></ul>
    </div>
    <div class="foot" style="color:#ffffff66"><span>VISGLOBAL · loqo təqdimatı</span><span>${page}</span></div>
  </section>`;
}

const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>
${cover()}${overview()}${variants.map((v, i) => variantSlide(v, i + 3)).join('')}${closing(variants.length + 3)}</body></html>`;

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.setContent(html);
  await pg.evaluate(() => document.fonts.ready);
  const out = path.join(__dirname, 'VISGLOBAL-loqo-teqdimati.pdf');
  await pg.pdf({ path: out, width: W + 'px', height: H + 'px', printBackground: true, preferCSSPageSize: true });
  await b.close();
  console.log(out);
})();
