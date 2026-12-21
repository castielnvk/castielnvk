// Reel cover concepts for 01-tanitim-reels-stok. node covers/concepts.js -> covers/concepts/*.png + sheet
// 1080x1920; the profile grid shows the centre 1080x1440 band (y 240-1680), so key content stays inside it.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const HERE = __dirname, OUT = path.join(HERE, 'concepts');
fs.mkdirSync(OUT, { recursive: true });
const LOGO = path.join(HERE, '..', '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG');
const logo = (n, w) => fs.readFileSync(path.join(LOGO, n + '.svg'), 'utf8').replace(/width="\d+" height="\d+"/, `width="${w}"`);
const img = n => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(HERE, 'src', n + '.jpg')).toString('base64');
const BLUE = '#123C8C', GREEN = '#13896F', MINT = '#6FE3C2', INK = '#0E1B3D';

// rubber-stamp ink: speckled, slightly rough edges
const inkDefs = [1, 2, 3, 4].map(s => `<filter id="ink${s}" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="${s * 7}" result="w"/>
  <feDisplacementMap in="SourceGraphic" in2="w" scale="5" result="d"/>
  <feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="${s * 13}" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3.2 2.25" result="m"/>
  <feComposite in="d" in2="m" operator="in"/></filter>`).join('');

const ring = (id, r) => `<path id="${id}" d="M0 ${r}a${r} ${r} 0 1 1 0.01 0" fill="none"/>`;
const stamps = {
  abs: c => `<g fill="none" stroke="${c}"><circle r="150" stroke-width="10"/><circle r="128" stroke-width="3"/><circle r="86" stroke-width="3"/></g>
    <defs>${ring('ra', 106)}</defs>
    <text font-family="Inter Display" font-weight="800" font-size="27" letter-spacing="5" fill="${c}"><textPath href="#ra" startOffset="0">VİZA DƏSTƏYİ ★ VISGLOBAL ★ BAKI ★ </textPath></text>
    <text y="24" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="72" fill="${c}">ABŞ</text>`,
  uk: c => `<g fill="none" stroke="${c}"><rect x="-200" y="-112" width="400" height="224" rx="26" stroke-width="10"/><rect x="-182" y="-94" width="364" height="188" rx="14" stroke-width="3"/></g>
    <text y="-44" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="26" letter-spacing="6" fill="${c}">ARRIVAL · GƏLİŞ</text>
    <text y="46" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="104" fill="${c}">UK</text>
    <text y="80" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="22" letter-spacing="4" fill="${c}">LONDON · 2027</text>`,
  sen: c => `<g fill="none" stroke="${c}"><path d="M-170-80 L-110-130 H110 L170-80 V80 L110 130 H-110 L-170 80 Z" stroke-width="10"/></g>
    ${Array.from({ length: 12 }, (_, i) => { const a = i / 12 * Math.PI * 2; return `<text x="${Math.cos(a) * 0}" y="0" transform="translate(${Math.cos(a) * 0},0)"></text>`; }).join('')}
    <text y="-62" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="30" letter-spacing="8" fill="${c}">★ ★ ★ ★ ★</text>
    <text y="28" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="78" letter-spacing="2" fill="${c}">ŞENGEN</text>
    <text y="82" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="24" letter-spacing="6" fill="${c}">SCHENGEN · EU</text>`,
};
const stamp = (k, x, y, rot, s, c, f) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})" filter="url(#ink${f})" opacity=".92">${stamps[k](c)}</g>`;

const base = `*{box-sizing:border-box;margin:0;padding:0}body{font-family:Inter;-webkit-font-smoothing:antialiased}
.c{width:1080px;height:1920px;position:relative;overflow:hidden}.d{font-family:'Inter Display'}.m{font-family:'JetBrains Mono'}
.abs{position:absolute}`;
const page = (body, css = '') => `<!doctype html><html lang="az"><head><meta charset="utf-8"><style>${base}${css}</style></head><body><div class="c">${body}</div></body></html>`;

const C = {};

// A — "Növbəti möhür": window seat photo with stamps slammed on it
C['A-novbeti-mohur'] = page(`
  <img class="abs" src="${img('window')}" style="inset:0;width:100%;height:100%;object-fit:cover">
  <div class="abs" style="inset:0;background:linear-gradient(180deg,#06133466 0%,#0613341a 22%,transparent 40%,transparent 70%,#061334a6 100%)"></div>
  <div class="abs d" style="left:70px;top:300px;color:#fff;font-weight:800;font-size:150px;line-height:.9;letter-spacing:-.035em;text-shadow:0 6px 40px #06133466">Növbəti<br>möhür<br><span style="color:${MINT}">hardan?</span></div>
  <svg class="abs" width="1080" height="1920" style="inset:0;mix-blend-mode:multiply"><defs>${inkDefs}</defs>
    ${stamp('abs', 760, 930, -14, 1.05, BLUE, 1)}${stamp('uk', 380, 1200, 8, 1.0, GREEN, 2)}${stamp('sen', 730, 1430, -6, 1.0, BLUE, 3)}</svg>
  <div class="abs" style="left:70px;top:1585px">${logo('visglobal-ufuqi-tund-fon', 250)}</div>
  <div class="abs m" style="right:70px;top:1606px;color:#fff;font-size:24px;font-weight:700;letter-spacing:.18em">ABŞ · UK · ŞENGEN</div>`);

// B — passport visa page
const guilloche = (() => {
  let p = '';
  for (let k = 0; k < 46; k++) {
    let d = ''; const y0 = 180 + k * 38;
    for (let x = 0; x <= 1080; x += 12) { const y = y0 + Math.sin(x / 70 + k * .5) * 16 + Math.sin(x / 23 + k) * 4; d += (x ? 'L' : 'M') + x + ' ' + y.toFixed(1); }
    p += `<path d="${d}" fill="none" stroke="${k % 2 ? '#13896F' : '#123C8C'}" stroke-opacity=".09" stroke-width="1.6"/>`;
  }
  for (let r = 60; r < 520; r += 26) p += `<circle cx="820" cy="980" r="${r}" fill="none" stroke="#123C8C" stroke-opacity=".05" stroke-width="1.4"/>`;
  return p;
})();
C['B-pasport-sehifesi'] = page(`
  <div class="abs" style="inset:0;background:radial-gradient(80% 60% at 30% 40%,#F4F1E6 0%,#E7E9DF 70%,#DCE2D8 100%)"></div>
  <svg class="abs" width="1080" height="1920" style="inset:0">${guilloche}</svg>
  <div class="abs m" style="left:70px;right:70px;top:290px;display:flex;justify-content:space-between;color:${BLUE};font-size:24px;font-weight:700;letter-spacing:.2em;opacity:.75"><span>VİZALAR · VISAS</span><span>14</span></div>
  <div class="abs" style="left:70px;right:70px;top:330px;border-top:2px solid ${BLUE}33"></div>
  <div class="abs d" style="left:70px;top:390px;color:${INK};font-weight:800;font-size:112px;line-height:.95;letter-spacing:-.03em">Bu səhifə<br>boş qalmasın<span style="color:${GREEN}">.</span></div>
  <svg class="abs" width="1080" height="1920" style="inset:0;mix-blend-mode:multiply"><defs>${inkDefs}</defs>
    ${stamp('abs', 300, 900, -12, 1.1, BLUE, 1)}${stamp('uk', 770, 1010, 9, 1.0, GREEN, 2)}${stamp('sen', 430, 1290, -4, 1.08, '#8A2432', 3)}</svg>
  <div class="abs" style="left:70px;top:1440px;display:flex;align-items:center;gap:24px">${logo('visglobal-ufuqi-reng', 270)}</div>
  <div class="abs" style="left:70px;right:70px;top:1532px;border-top:2px solid ${BLUE}33"></div>
  <div class="abs m" style="left:70px;top:1556px;color:${INK};font-size:31px;font-weight:700;letter-spacing:.06em;line-height:1.5;opacity:.85">V&lt;AZEVISGLOBAL&lt;&lt;ABS&lt;UK&lt;SENGEN&lt;&lt;&lt;&lt;&lt;&lt;&lt;<br>SEYAHET&lt;TEHSIL&lt;BIZNES&lt;&lt;BAKU&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;</div>`);

// C — three cities, one question
const band = (k, y, name, pos) => `<div class="abs" style="left:0;top:${y}px;width:1080px;height:480px;overflow:hidden">
  <img src="${img(k)}" style="width:100%;height:100%;object-fit:cover;object-position:${pos}">
  <div class="abs" style="inset:0;background:linear-gradient(90deg,#061334b3 0%,#06133433 55%,transparent 100%)"></div>
  <div class="abs d" style="left:70px;bottom:40px;color:#fff;font-weight:800;font-size:${name.length > 4 ? 170 : 200}px;line-height:.8;letter-spacing:-.04em">${name}</div></div>`;
C['C-uc-seher'] = page(`
  <div class="abs" style="inset:0;background:${INK}"></div>
  ${band('ny', 240, 'ABŞ', '50% 30%')}${band('london', 720, 'UK', '50% 22%')}${band('paris', 1200, 'ŞENGEN', '50% 36%')}
  <div class="abs" style="left:0;right:0;top:716px;height:8px;background:${MINT}"></div><div class="abs" style="left:0;right:0;top:1196px;height:8px;background:${MINT}"></div>
  <div class="abs" style="right:60px;top:290px;background:${MINT};color:${INK};padding:16px 28px;border-radius:999px" ><span class="d" style="font-size:46px;font-weight:800;letter-spacing:-.01em">Hansı birinə?</span></div>
  <div class="abs" style="left:0;right:0;top:0;height:240px;background:${INK}"></div><div class="abs" style="left:0;right:0;bottom:0;height:240px;background:${INK}"></div>
  <div class="abs" style="right:60px;top:122px">${logo('visglobal-ufuqi-tund-fon', 230)}</div>
  <div class="abs m" style="left:70px;top:150px;color:${MINT};font-size:26px;font-weight:700;letter-spacing:.2em">VİZA DƏSTƏYİ</div>
  <div class="abs m" style="left:70px;top:1740px;color:#ffffff99;font-size:24px;font-weight:700;letter-spacing:.2em">SƏYAHƏT · TƏHSİL · BİZNES</div>`);

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [n, html] of Object.entries(C)) {
    await pg.setContent(html); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(150);
    await pg.screenshot({ path: path.join(OUT, n + '.png') });
    await pg.screenshot({ path: path.join(OUT, n + '-grid.png'), clip: { x: 0, y: 240, width: 1080, height: 1440 } });
  }
  await b.close();
  console.log(Object.keys(C).join(' '));
})();
