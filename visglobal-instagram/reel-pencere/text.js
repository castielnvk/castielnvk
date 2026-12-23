// Mətn qatları (şəffaf PNG, 1080x1920). node text.js -> layers/*.png
// Şriftlər: Cormorant Garamond (fonts/, Google Fonts, OFL) + Inter.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, 'layers');
fs.mkdirSync(OUT, { recursive: true });
const WORD = 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(__dirname, '..', '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-yazi-ag.svg')).toString('base64');
const FONTCSS = fs.readFileSync(path.join(__dirname, 'fonts', 'fonts.css'), 'utf8')
  .replace(/url\((cormorant-[^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64')})`);

const CSS = `${FONTCSS}
body{margin:0;background:transparent;width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff}
.c{position:absolute;left:0;right:0;text-align:center;text-shadow:0 2px 30px rgba(10,8,20,.35)}
.kick{font-family:Inter;font-size:20px;font-weight:500;letter-spacing:9px;color:rgba(255,255,255,.72)}
.date{font-family:'Cormorant Garamond';font-style:italic;font-weight:300;font-size:124px;line-height:1;margin-top:26px;letter-spacing:-1px}
.rule{width:56px;height:1px;background:rgba(255,255,255,.55);margin:0 auto 26px}
.route{font-family:Inter;font-size:19px;font-weight:500;letter-spacing:7px;color:rgba(255,255,255,.78)}
.msg{font-family:'Cormorant Garamond';font-weight:400;font-size:66px;line-height:1.18;color:rgba(255,255,255,.96)}
.msg i{font-weight:300}`;

const layers = {
  date: `<div class="c" style="top:300px"><div class="kick">FACİƏNİN İKİNCİ İLDÖNÜMÜ</div><div class="date">25 dekabr 2024</div></div>`,
  route: `<div class="c" style="top:520px"><div class="rule"></div><div class="route">AZAL · BAKI – QROZNI · J2-8243</div></div>`,
  msg: `<div class="c" style="top:760px"><div class="msg">Həlak olanların<br>xatirəsini <i>ehtiramla</i><br>yad edirik.</div></div>`,
  mark: `<img src="${WORD}" style="position:absolute;left:50%;transform:translateX(-50%);top:1130px;height:28px;opacity:.5">`,
};

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [n, body] of Object.entries(layers)) {
    await pg.setContent(`<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${CSS}</style></head><body>${body}</body></html>`);
    await pg.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.fonts].map(f => f.load().catch(() => {}))); });
    await pg.screenshot({ path: path.join(OUT, n + '.png'), omitBackground: true });
  }
  await b.close();
  console.log('ok');
})();
