// Reel cover for 01-tanitim-reels-stok. node covers/cover.js
// 1080x1920 (Reels tab); everything that matters sits inside the centre 1080x1440 band (y 240-1680),
// which is what the profile grid shows (3:4). Also writes a grid-crop preview.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const HERE = __dirname, ROOT = path.join(HERE, '..');
const LOGO = path.join(ROOT, '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG');
const logo = (n, w) => fs.readFileSync(path.join(LOGO, n + '.svg'), 'utf8').replace(/width="\d+" height="\d+"/, `width="${w}"`);
const BLUE = '#123C8C', MINT = '#6FE3C2';
const BG = `radial-gradient(110% 60% at 85% 18%, #1A4FB0 0%, transparent 60%), linear-gradient(165deg, #0D2A6E 0%, ${BLUE} 45%, #0F6A5E 100%)`;
const PLANE = 'M21 0c0-1.6-1.3-2.6-3-2.6H6L-5-19h-5l5.5 16.4H-12L-16-8h-4l2.5 8-2.5 8h4l4-5.4h7L-10 19h5L6 2.6h12c1.7 0 3-1 3-2.6z';
const photo = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(HERE, 'src', 'walk.jpg')).toString('base64');

const html = `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter;-webkit-font-smoothing:antialiased}
.c{width:1080px;height:1920px;position:relative;overflow:hidden;background:${BG};color:#fff}
.d{font-family:'Inter Display'}
.kick{font-size:26px;letter-spacing:.24em;font-weight:700;text-transform:uppercase;color:${MINT}}
.chip{display:inline-flex;align-items:center;height:64px;padding:0 30px;border-radius:32px;font-size:30px;font-weight:600;background:#ffffff1f;border:1.5px solid #ffffff40}
</style></head><body><div class="c">
  <svg width="1080" height="1920" style="position:absolute;inset:0">
    <g fill="none" stroke="#fff" stroke-opacity=".09" stroke-width="2">
      <circle cx="900" cy="1700" r="620"/><ellipse cx="900" cy="1700" rx="280" ry="620"/><ellipse cx="900" cy="1700" rx="500" ry="620"/>
      <line x1="280" x2="1520" y1="1700" y2="1700"/><ellipse cx="900" cy="1700" rx="620" ry="235"/>
    </g>
  </svg>
  <div style="position:absolute;left:80px;top:286px">${logo('visglobal-ufuqi-tund-fon', 290)}</div>
  <!-- photo window from the reel -->
  <div style="position:absolute;left:80px;top:400px;width:920px;height:780px;border-radius:40px;overflow:hidden;box-shadow:0 30px 80px #0613344d">
    <img src="${photo}" style="width:100%;height:100%;object-fit:cover;object-position:50% 34%">
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,#0613345e)"></div>
    <div style="position:absolute;left:36px;bottom:34px;width:84px;height:84px;border-radius:50%;background:#ffffffe6;display:flex;align-items:center;justify-content:center">
      <svg width="30" height="34" viewBox="0 0 30 34"><path d="M4 3l24 14L4 31z" fill="${BLUE}" stroke="${BLUE}" stroke-width="4" stroke-linejoin="round"/></svg></div>
  </div>
  <svg width="1080" height="1920" style="position:absolute;inset:0">
    <path d="M830 1236 C 905 1200, 965 1130, 992 1050" fill="none" stroke="${MINT}" stroke-width="4" stroke-dasharray="2 16" stroke-linecap="round"/>
    <path d="${PLANE}" transform="translate(1000 1025) rotate(-62) scale(2.2)" fill="${MINT}"/>
  </svg>
  <div style="position:absolute;left:80px;top:1232px;width:920px">
    <div class="kick">Yeni · Tanıtım</div>
    <div class="d" style="font-size:96px;font-weight:800;line-height:1.02;letter-spacing:-.02em;margin-top:22px">Sənədlər bizdən,<br><span style="color:${MINT}">səyahət sizdən</span></div>
    <div style="font-size:34px;line-height:1.4;margin-top:24px;color:#DCE6F5">ABŞ, UK və Şengen vizaları üçün peşəkar dəstək</div>
    <div style="display:flex;gap:14px;margin-top:30px">${['ABŞ', 'UK', 'Şengen'].map(t => `<span class="chip">${t}</span>`).join('')}</div>
  </div>
</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.setContent(html);
  await pg.evaluate(() => document.fonts.ready);
  const out = path.join(ROOT, 'posts', '01-tanitim-reels-stok-cover.png');
  await pg.screenshot({ path: out });
  await pg.screenshot({ path: path.join(HERE, 'grid-preview-3x4.png'), clip: { x: 0, y: 240, width: 1080, height: 1440 } });
  await b.close();
  console.log('ok', out);
})();
