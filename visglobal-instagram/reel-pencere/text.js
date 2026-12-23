// Mətn qatları (şəffaf PNG, 1080x1920). node text.js -> layers/*.png
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, 'layers');
fs.mkdirSync(OUT, { recursive: true });
const WORD = 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(__dirname, '..', '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-yazi-ag.svg')).toString('base64');

const CSS = `body{margin:0;background:transparent;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:#fff}
.c{position:absolute;left:0;right:0;text-align:center;text-shadow:0 2px 24px rgba(0,0,0,.45)}
.kick{font-size:24px;font-weight:600;letter-spacing:7px;color:rgba(255,255,255,.75)}
.date{font-family:'Inter Display',Inter;font-weight:300;font-size:104px;letter-spacing:1px;margin-top:22px}
.route{font-size:34px;font-weight:500;color:rgba(255,255,255,.9)}
.code{font-size:22px;letter-spacing:6px;color:rgba(255,255,255,.6);margin-top:14px}
.msg{font-size:40px;line-height:1.5;color:rgba(255,255,255,.92)}`;

const layers = {
  date: `<div class="c" style="top:300px"><div class="kick">FACİƏNİN İKİNCİ İLDÖNÜMÜ</div><div class="date">25 dekabr 2024</div></div>`,
  route: `<div class="c" style="top:505px"><div class="route">AZAL-ın Bakı – Qroznı reysi</div><div class="code">J2-8243</div></div>`,
  msg: `<div class="c" style="top:690px"><div class="msg">Həlak olanların xatirəsini<br>ehtiramla yad edirik.</div></div>`,
  mark: `<img src="${WORD}" style="position:absolute;left:50%;transform:translateX(-50%);top:900px;height:30px;opacity:.45">`,
};

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [n, body] of Object.entries(layers)) {
    await pg.setContent(`<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${CSS}</style></head><body>${body}</body></html>`);
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(OUT, n + '.png'), omitBackground: true });
  }
  await b.close();
  console.log('ok');
})();
