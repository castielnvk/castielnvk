// node story-abs/build.js -> posts/06-abs-viza-444-story.png, posts/highlight-abs.png (1080x1920)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const R = (...p) => path.join(__dirname, '..', ...p);
const b64 = (f, t) => `data:${t};base64,${fs.readFileSync(f).toString('base64')}`;
const LOGO_T = b64(R('reel-saxta-baba', 'logo-ag.svg'), 'image/svg+xml');
const FLAG = b64(R('reel-abs', 'frames', 'flag', '0055.jpg'), 'image/jpeg');
const BLUE = '#123C8C', GREEN = '#13896F', MINT = '#6FE3C2', INK = '#0E1B3D';
const CHECK = `<svg width="64" height="64" viewBox="-32 -32 64 64"><circle r="30" fill="${MINT}"/><path d="M-13 1 L-3 11 L14 -9" fill="none" stroke="${INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const base = `body{margin:0}*{box-sizing:border-box}.s{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:#fff}`;

const F = n => b64(R('reel-abs', 'frames', ...n.split('/')) + '.jpg', 'image/jpeg');
// videodakı dörd səhnə bir şəkildə: [kadr, ad, izah, şəklin fokusu]
const CARDS = [['map/0020', 'Konsultasiya', 'uyğunluğun yoxlanılması', '50% 42%'], ['docs/0020', 'Sənədlər', 'hazırlanması', '50% 28%'],
  ['typing/0020', 'DS-160', 'müraciət forması', '50% 30%'], ['nyc/0015', 'Rüsum', 'konsulluq rüsumu daxildir', '50% 34%']];
const story = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${base}
.bg{position:absolute;inset:0;background:url(${FLAG}) center/cover;filter:saturate(1.5) contrast(1.2) brightness(.92)}
.dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,48,.5) 0%,rgba(6,16,48,.38) 28%,rgba(8,24,70,.9) 46%,#0B2465 100%)}
.logo{position:absolute;top:222px;left:50%;transform:translateX(-50%);height:88px}
.price{position:absolute;top:326px;width:100%;text-align:center;font-family:'Inter Display';font-weight:800;font-size:290px;letter-spacing:-12px;line-height:1;text-shadow:0 20px 70px rgba(5,15,40,.6)}
.price span{color:${MINT};font-size:212px;letter-spacing:0;margin-left:18px}
.t1{position:absolute;top:612px;width:100%;text-align:center;font-family:'Inter Display';font-weight:800;font-size:112px;letter-spacing:-3px;line-height:1;text-shadow:0 10px 40px rgba(5,15,40,.5)}.t1 b{color:${MINT}}
.g4{position:absolute;top:772px;left:70px;right:70px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.c{position:relative;height:348px;border-radius:36px;overflow:hidden;background-size:cover;box-shadow:0 16px 40px rgba(3,10,35,.4)}
.c:before{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,20,58,.05) 20%,rgba(8,20,58,.92) 82%)}
.c svg{position:absolute;right:22px;top:22px}
.c div{position:absolute;left:30px;bottom:26px;right:16px;font-family:'Inter Display';font-weight:800;font-size:56px;letter-spacing:-1px;line-height:1.1}
.c small{display:block;font-family:Inter;font-weight:500;font-size:30px;letter-spacing:0;color:#DCE6F5;margin-top:6px;white-space:nowrap}
.pill{position:absolute;top:1530px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:22px;background:${MINT};color:${INK};font-family:'Inter Display';font-weight:800;font-size:84px;letter-spacing:-1px;line-height:1;padding:24px 54px 24px 46px;border-radius:80px;white-space:nowrap}
.addr{position:absolute;top:1678px;width:100%;text-align:center;font-size:36px;font-weight:500;line-height:1.4;color:#DCE6F5}
</style></head><body><div class="s"><div class="bg"></div><div class="dim"></div>
<img class="logo" src="${LOGO_T}">
<div class="price">444<span>₼</span></div><div class="t1">ABŞ <b>VİZASI</b></div>
<div class="g4">${CARDS.map(([f, a, s, p]) => `<div class="c" style="background-image:url(${F(f)});background-position:${p}">${CHECK}<div>${a}<small>${s}</small></div></div>`).join('')}</div>
<div class="pill"><svg width="76" height="76" viewBox="0 0 24 24"><path fill="${INK}" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>010 123 2027</div>
<div class="addr"><svg width="42" height="42" viewBox="0 0 24 24" style="vertical-align:-9px;margin-right:12px"><path fill="#25D366" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>Zəng edin və ya WhatsApp-a yazın<br>📍 Çinar Park Biznes Mərkəzi</div>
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
