// node story-abs/build.js -> posts/06-abs-viza-444-story.png, posts/highlight-abs.png (1080x1920)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const R = (...p) => path.join(__dirname, '..', ...p);
const b64 = (f, t) => `data:${t};base64,${fs.readFileSync(f).toString('base64')}`;
const LOGO = b64(R('..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-ufuqi-ag.svg'), 'image/svg+xml');
const FLAG = b64(R('reel-abs', 'frames', 'flag', '0055.jpg'), 'image/jpeg');
const BLUE = '#123C8C', GREEN = '#13896F', MINT = '#6FE3C2', INK = '#0E1B3D';
const CHECK = `<svg width="64" height="64" viewBox="-32 -32 64 64"><circle r="30" fill="${MINT}"/><path d="M-13 1 L-3 11 L14 -9" fill="none" stroke="${INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const base = `body{margin:0}*{box-sizing:border-box}.s{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:#fff}`;

const story = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${base}
.bg{position:absolute;inset:0;background:url(${FLAG}) center/cover}
.dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,42,.55) 0%,rgba(6,16,42,.45) 30%,rgba(8,22,60,.88) 52%,rgba(8,22,60,.96) 100%)}
.logo{position:absolute;top:250px;left:50%;transform:translateX(-50%);height:80px}
.top{position:absolute;top:390px;width:100%;text-align:center}
.price{font-family:'Inter Display';font-weight:800;font-size:300px;letter-spacing:-12px;line-height:1;text-shadow:0 20px 70px rgba(5,15,40,.6)}
.price span{color:${MINT};font-size:220px;letter-spacing:0;margin-left:18px}
.t1{font-family:'Inter Display';font-weight:800;font-size:120px;letter-spacing:-3px;line-height:1;margin-top:10px}
.t1 b{color:${MINT}}
.list{position:absolute;top:960px;left:110px;right:110px}
.it{display:flex;align-items:center;gap:30px;padding:22px 0;border-bottom:1px solid rgba(255,255,255,.12)}
.it div{font-family:'Inter Display';font-weight:700;font-size:56px}
.it small{display:block;font-family:Inter;font-weight:500;font-size:32px;color:rgba(255,255,255,.65);margin-top:4px}
.pill{position:absolute;top:1585px;left:50%;transform:translateX(-50%);background:${MINT};color:${INK};font-family:'Inter Display';font-weight:800;font-size:44px;padding:20px 46px;border-radius:60px;white-space:nowrap}
.addr{position:absolute;top:1705px;width:100%;text-align:center;font-size:36px;font-weight:500;color:rgba(220,230,245,.85)}
</style></head><body><div class="s"><div class="bg"></div><div class="dim"></div>
<img class="logo" src="${LOGO}">
<div class="top"><div class="price">444<span>₼</span></div><div class="t1">ABŞ <b>VİZASI</b></div></div>
<div class="list">
${[['Konsultasiya', 'uyğunluğun yoxlanılması'], ['Sənədlərin hazırlanması', ''], ['DS-160 müraciət forması', 'düzgün doldurulur'], ['Konsulluq rüsumu', 'qiymətə daxildir']]
  .map(([a, s]) => `<div class="it">${CHECK}<div>${a}${s ? `<small>${s}</small>` : ''}</div></div>`).join('')}
</div>
<div class="pill">Müraciət üçün Direct-ə yazın</div>
<div class="addr">📍 Çinar Park Biznes Mərkəzi</div>
</div></body></html>`;

// highlight: same system as highlight-unvan (navy, white shape, gradient circle, mint mark)
const STAR = (x, y, r) => { const p = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * .42 : r; p.push(`${(x + rr * Math.cos(a)).toFixed(1)},${(y + rr * Math.sin(a)).toFixed(1)}`); } return `<polygon points="${p.join(' ')}" fill="${MINT}"/>`; };
const hl = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${base}
.s{background:radial-gradient(70% 45% at 50% 50%,#16306B 0%,#0B1A3E 75%)}
.ring{position:absolute;left:50%;top:50%;border-radius:50%;transform:translate(-50%,-50%);border:2px solid rgba(111,227,194,.18)}
.w{position:absolute;left:50%;top:50%;width:640px;height:640px;margin:-320px 0 0 -320px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 30px 80px rgba(0,0,0,.35)}
.g{width:510px;height:510px;border-radius:50%;background:linear-gradient(135deg,${BLUE},${GREEN});display:flex;flex-direction:column;align-items:center;justify-content:center}
.g div{font-family:'Inter Display';font-weight:800;font-size:180px;letter-spacing:-5px;color:${MINT};line-height:1;margin-top:6px}
</style></head><body><div class="s">
<div class="ring" style="width:860px;height:860px"></div><div class="ring" style="width:1060px;height:1060px;opacity:.6"></div>
<div class="w"><div class="g"><svg width="260" height="68" viewBox="0 0 170 44">${STAR(25, 24, 20)}${STAR(85, 22, 22)}${STAR(145, 24, 20)}</svg><div>ABŞ</div></div></div>
</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [html, out] of [[story, 'posts/06-abs-viza-444-story.png'], [hl, 'posts/highlight-abs.png']]) {
    await pg.setContent(html); await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: R(out) });
  }
  await b.close(); console.log('ok');
})();
