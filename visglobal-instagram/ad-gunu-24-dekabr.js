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

const PHOTO = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(__dirname, 'src', 'president-az-ilham-aliyev.jpg')).toString('base64'); // mənbə: president.az bioqrafiya səhifəsi
const html = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${FONTCSS}
body{margin:0}
.post{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:Inter,sans-serif;background:#0B1A3E}
.photo{position:absolute;right:-150px;top:0;height:1350px}
.fade{position:absolute;inset:0;background:
  linear-gradient(90deg,#0B1A3E 0%,#0B1A3E 30%,rgba(11,26,62,.92) 40%,rgba(11,26,62,.35) 56%,rgba(11,26,62,0) 70%),
  linear-gradient(0deg,rgba(11,26,62,.9) 0%,rgba(11,26,62,0) 24%)}
.logo{position:absolute;top:80px;left:84px;height:58px}
.txt{position:absolute;left:84px;top:500px;width:600px}
.date{font-size:22px;font-weight:600;letter-spacing:8px;color:rgba(255,255,255,.7)}
.cn{font-family:'Cormorant Garamond';font-style:italic;font-weight:400;font-size:64px;margin-top:40px;color:rgba(255,255,255,.92)}
.big{font-family:'Cormorant Garamond';font-weight:600;font-size:94px;line-height:1.02;margin-top:14px;white-space:nowrap}
.rule{width:90px;height:3px;margin-top:44px;display:flex}.rule i{flex:1}
.wish{font-size:27px;line-height:1.55;color:rgba(255,255,255,.8);margin-top:36px}
.bar{position:absolute;left:0;right:0;bottom:0;height:10px;display:flex}.bar i{flex:1}
</style></head><body><div class="post">
  <img class="photo" src="${PHOTO}"><div class="fade"></div>
  <img class="logo" src="${LOGO}">
  <div class="txt">
    <div class="date">24 DEKABR</div>
    <div class="cn">Cənab Prezident,</div>
    <div class="big">Ad gününüz<br>mübarək!</div>
    <div class="rule"><i style="background:${AZB}"></i><i style="background:${AZR}"></i><i style="background:${AZG}"></i></div>
    <div class="wish">Sizə möhkəm cansağlığı və<br>fəaliyyətinizdə uğurlar arzulayırıq.</div>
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
