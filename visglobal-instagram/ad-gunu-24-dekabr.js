// 24 dekabr: Prezident İlham Əliyevin ad günü təbriki. node ad-gunu-24-dekabr.js -> posts/05-24-dekabr-tebrik.png (1080x1350)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const LOGO = 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(__dirname, '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-ufuqi-ag.svg')).toString('base64');
const FD = path.join(__dirname, 'reel-pencere', 'fonts');
const FONTCSS = fs.readFileSync(path.join(FD, 'fonts.css'), 'utf8')
  .replace(/url\((cormorant-[^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${fs.readFileSync(path.join(FD, f)).toString('base64')})`);

// Azərbaycan bayrağının rəngləri və aypara-ulduz
const AZB = '#00B5E2', AZR = '#EF3340', AZG = '#509E2F';
const star = (cx, cy, R, r) => {
  const p = []; for (let i = 0; i < 16; i++) { const a = -Math.PI / 2 + i * Math.PI / 8, rr = i % 2 ? r : R; p.push(`${(cx + rr * Math.cos(a)).toFixed(2)},${(cy + rr * Math.sin(a)).toFixed(2)}`); }
  return `<polygon points="${p.join(' ')}" fill="#fff"/>`;
};
const EMBLEM = `<svg width="120" height="80" viewBox="0 0 120 80">
  <rect width="120" height="26.67" fill="${AZB}"/><rect y="26.67" width="120" height="26.67" fill="${AZR}"/><rect y="53.33" width="120" height="26.67" fill="${AZG}"/>
  <circle cx="55" cy="40" r="12" fill="#fff"/><circle cx="58.2" cy="40" r="10" fill="${AZR}"/>${star(70, 40, 6, 3)}</svg>`;

// Foto: rəsmi portret (president.az, Wikimedia Commons, CC BY 4.0)
const PHOTO = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(__dirname, 'src', 'ilham-aliyev-official-portrait.jpg')).toString('base64');
const LOGO_C = 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(__dirname, '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-ufuqi-reng.svg')).toString('base64');
const html = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${FONTCSS}
body{margin:0}
.post{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:Inter,sans-serif;background:#0B1A3E}
.photo{position:absolute;top:0;left:-71px;width:1203px;height:859px;object-fit:cover}
.fade{position:absolute;left:0;right:0;top:560px;height:310px;background:linear-gradient(180deg,rgba(11,26,62,0) 0%,rgba(11,26,62,.75) 55%,#0B1A3E 100%)}
.logo{position:absolute;top:64px;right:64px;height:54px}
.txt{position:absolute;left:0;right:0;top:915px;text-align:center}
.date{font-size:21px;font-weight:600;letter-spacing:8px;color:rgba(255,255,255,.65)}
.cn{font-family:'Cormorant Garamond';font-style:italic;font-weight:400;font-size:56px;margin-top:22px;color:rgba(255,255,255,.92)}
.big{font-family:'Cormorant Garamond';font-weight:600;font-size:96px;line-height:1;margin-top:6px}
.rule{width:90px;height:3px;margin:34px auto 0;display:flex}.rule i{flex:1}
.wish{font-size:26px;line-height:1.5;color:rgba(255,255,255,.78);margin-top:28px}
.bar{position:absolute;left:0;right:0;bottom:0;height:10px;display:flex}.bar i{flex:1}
</style></head><body><div class="post">
  <img class="photo" src="${PHOTO}"><div class="fade"></div>
  <img class="logo" src="${LOGO_C}">
  <div class="txt">
    <div class="date">24 DEKABR</div>
    <div class="cn">Cənab Prezident,</div>
    <div class="big">Ad gününüz mübarək!</div>
    <div class="rule"><i style="background:${AZB}"></i><i style="background:${AZR}"></i><i style="background:${AZG}"></i></div>
    <div class="wish">Sizə möhkəm cansağlığı və fəaliyyətinizdə uğurlar arzulayırıq.</div>
  </div>
  <div class="bar"><i style="background:${AZB}"></i><i style="background:${AZR}"></i><i style="background:${AZG}"></i></div>
</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await pg.setContent(html);
  await pg.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.fonts].map(f => f.load().catch(() => {}))); });
  await pg.screenshot({ path: path.join(__dirname, 'posts', '05-24-dekabr-tebrik.png') });
  await b.close();
  console.log('ok');
})();
