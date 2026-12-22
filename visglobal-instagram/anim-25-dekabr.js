// 25 dekabr anım postu (AZAL J2-8243, 2024). node anim-25-dekabr.js -> posts/04-25-dekabr-anim.png (1080x1350)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const WORD = 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(__dirname, '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-yazi-ag.svg')).toString('base64');

const html = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>
body{margin:0}
.post{width:1080px;height:1350px;position:relative;overflow:hidden;background:radial-gradient(70% 55% at 50% 42%,#14213D 0%,#0A1122 70%,#070C18 100%);
  font-family:Inter,sans-serif;color:#E8ECF3;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.date{font-family:'Inter Display',Inter;font-weight:300;font-size:120px;letter-spacing:6px;color:#fff}
.line{width:120px;height:2px;background:rgba(255,255,255,.35);margin:56px 0}
.flight{font-size:38px;font-weight:500;line-height:1.5;color:#E8ECF3}
.flight b{font-weight:600;color:#fff}
.code{font-size:26px;letter-spacing:8px;color:rgba(232,236,243,.55);margin-top:18px}
.text{font-size:34px;line-height:1.55;color:rgba(232,236,243,.8);margin-top:70px;width:760px}
.mark{position:absolute;bottom:72px;left:50%;transform:translateX(-50%);height:30px;opacity:.35}
</style></head><body><div class="post">
  <div class="date">25.12.2024</div>
  <div class="line"></div>
  <div class="flight">AZAL-ın <b>Bakı – Qroznı</b> reysi</div>
  <div class="code">J2-8243</div>
  <div class="text">Həlak olanların xatirəsini ehtiramla yad edirik.</div>
  <img class="mark" src="${WORD}">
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
