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

const html = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${FONTCSS}
body{margin:0}
.post{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:Inter,sans-serif;
  background:radial-gradient(80% 60% at 50% 38%,#16306B 0%,#0B1A3E 60%,#070F26 100%)}
.ring{position:absolute;left:50%;top:600px;transform:translate(-50%,-50%);border-radius:50%;border:1px solid rgba(255,255,255,.07)}
.logo{position:absolute;top:96px;left:50%;transform:translateX(-50%);height:64px}
.wrap{position:absolute;left:0;right:0;top:330px;text-align:center}
.flag{display:inline-block;border-radius:4px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.35);line-height:0}
.date{font-size:22px;font-weight:600;letter-spacing:9px;color:rgba(255,255,255,.7);margin-top:52px}
.title{font-size:30px;font-weight:400;color:rgba(255,255,255,.82);margin-top:44px;letter-spacing:.5px}
.name{font-family:'Cormorant Garamond';font-weight:500;font-size:112px;line-height:1.02;margin-top:18px}
.name small{display:block;font-size:52px;font-style:italic;font-weight:300;color:rgba(255,255,255,.85);margin-bottom:8px}
.occ{font-family:'Cormorant Garamond';font-style:italic;font-weight:300;font-size:56px;color:rgba(255,255,255,.92);margin-top:26px}
.rule{width:80px;height:2px;margin:52px auto 0;background:linear-gradient(90deg,${AZB},${AZR},${AZG})}
.wish{font-size:28px;line-height:1.55;color:rgba(255,255,255,.7);margin-top:40px}
.bar{position:absolute;left:0;right:0;bottom:0;height:10px;display:flex}.bar i{flex:1}
</style></head><body><div class="post">
  <div class="ring" style="width:900px;height:900px"></div><div class="ring" style="width:1240px;height:1240px"></div>
  <img class="logo" src="${LOGO}">
  <div class="wrap">
    <div class="flag">${EMBLEM}</div>
    <div class="date">24 DEKABR</div>
    <div class="title">Azərbaycan Respublikasının Prezidenti</div>
    <div class="name"><small>cənab</small>İlham Əliyevi</div>
    <div class="occ">ad günü münasibətilə təbrik edirik!</div>
    <div class="rule"></div>
    <div class="wish">Möhkəm cansağlığı və fəaliyyətində<br>uğurlar arzulayırıq.</div>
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
