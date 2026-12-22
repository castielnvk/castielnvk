// 25 dekabr anım postu (AZAL J2-8243, 2024). node anim-25-dekabr.js -> posts/04-25-dekabr-anim.png (1080x1350)
// Foto: Pexels 8160773 (qırmızı qərənfil), pulsuz kommersiya istifadəsi.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const b64 = (p, t) => `data:${t};base64,` + fs.readFileSync(p).toString('base64');
const WORD = b64(path.join(__dirname, '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-yazi-ag.svg'), 'image/svg+xml');
const PHOTO = b64(path.join(__dirname, 'src', 'pexels-8160773-qerenfil.jpg'), 'image/jpeg');

const html = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>
body{margin:0}
.post{width:1080px;height:1350px;position:relative;overflow:hidden;background:#090D18;font-family:Inter,sans-serif;color:#E8ECF3}
.photo{position:absolute;right:-150px;top:-120px;width:1080px;height:1620px;object-fit:cover;filter:saturate(.9) brightness(.85) contrast(1.05)}
.shade{position:absolute;inset:0;background:
  linear-gradient(90deg,#090D18 0%,rgba(9,13,24,.85) 30%,rgba(9,13,24,.15) 62%,rgba(9,13,24,0) 80%),
  linear-gradient(0deg,#090D18 0%,rgba(9,13,24,.9) 22%,rgba(9,13,24,0) 52%),
  linear-gradient(180deg,rgba(9,13,24,.6) 0%,rgba(9,13,24,0) 18%)}
.wrap{position:absolute;left:84px;bottom:120px;width:640px}
.kick{font-size:22px;font-weight:600;letter-spacing:7px;color:rgba(232,236,243,.6);text-transform:uppercase}
.day{font-family:'Inter Display',Inter;font-weight:300;font-size:168px;line-height:.95;letter-spacing:-3px;color:#fff;margin-top:26px}
.year{font-family:'Inter Display',Inter;font-weight:300;font-size:64px;color:rgba(255,255,255,.55);margin-top:8px;letter-spacing:2px}
.line{width:84px;height:2px;background:#C8303C;margin:48px 0 40px}
.route{display:flex;align-items:center;gap:20px;font-size:34px;font-weight:600;color:#fff}
.route svg{flex:none}
.meta{font-size:22px;letter-spacing:5px;color:rgba(232,236,243,.5);margin-top:16px}
.text{font-size:32px;line-height:1.5;color:rgba(232,236,243,.85);margin-top:44px;width:560px}
.mark{position:absolute;top:80px;left:84px;height:28px;opacity:.45}
.credit{position:absolute;right:40px;bottom:30px;font-size:13px;color:rgba(255,255,255,.18)}
</style></head><body><div class="post">
  <img class="photo" src="${PHOTO}">
  <div class="shade"></div>
  <img class="mark" src="${WORD}">
  <div class="wrap">
    <div class="kick">Anım günü</div>
    <div class="day">25 dekabr</div>
    <div class="year">2024</div>
    <div class="line"></div>
    <div class="route">Bakı
      <svg width="120" height="12" viewBox="0 0 120 12"><line x1="2" y1="6" x2="118" y2="6" stroke="rgba(255,255,255,.55)" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/></svg>
      Qroznı</div>
    <div class="meta">AZAL · J2-8243</div>
    <div class="text">Həlak olanların xatirəsini ehtiramla yad edirik.</div>
  </div>
</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await pg.setContent(html);
  await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: path.join(__dirname, 'posts', '04-25-dekabr-anim.png') });
  await b.close();
  console.log('ok');
})();
