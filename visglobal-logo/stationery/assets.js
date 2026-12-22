// Raster pieces for the letterhead and business cards (300 dpi). node assets.js -> assets/*.png
const { chromium } = require('playwright');
const path = require('path');

const OUT = path.join(__dirname, 'assets');
const BLUE = '#123C8C', GREEN = '#13896F', MINT = '#6FE3C2';
const DPI = 300, mm = v => Math.round(v / 25.4 * DPI);
const GRAD = `linear-gradient(160deg, #0D2A6E 0%, ${BLUE} 45%, #0F6A5E 100%)`;
const PLANE = 'M21 0c0-1.6-1.3-2.6-3-2.6H6L-5-19h-5l5.5 16.4H-12L-16-8h-4l2.5 8-2.5 8h4l4-5.4h7L-10 19h5L6 2.6h12c1.7 0 3-1 3-2.6z';

const globe = (cx, cy, r, stroke, op, sw) => `<g fill="none" stroke="${stroke}" stroke-opacity="${op}" stroke-width="${sw}">
  <circle cx="${cx}" cy="${cy}" r="${r}"/><ellipse cx="${cx}" cy="${cy}" rx="${r * .45}" ry="${r}"/><ellipse cx="${cx}" cy="${cy}" rx="${r * .8}" ry="${r}"/>
  <line x1="${cx - r}" x2="${cx + r}" y1="${cy}" y2="${cy}"/><ellipse cx="${cx}" cy="${cy}" rx="${r}" ry="${r * .38}"/></g>`;

// simple 64x64 line icons, coloured
const ICON = {
  phone: 'M20 8h10l4 12-6 4a32 32 0 0 0 12 12l4-6 12 4v10a4 4 0 0 1-4 4C28 58 6 36 6 12a4 4 0 0 1 4-4z',
  mail: 'M8 16h48v32H8z M8 18l24 18 24-18',
  pin: 'M32 58S12 38 12 26a20 20 0 0 1 40 0c0 12-20 32-20 32z M32 19a7 7 0 1 0 0.01 0',
  insta: 'M20 8h24a12 12 0 0 1 12 12v24a12 12 0 0 1-12 12H20A12 12 0 0 1 8 44V20A12 12 0 0 1 20 8z M32 22a10 10 0 1 0 0.01 0 M46 17v.5',
  web: 'M32 6a26 26 0 1 0 0.01 0 M6 32h52 M32 6c-14 14-14 38 0 52 M32 6c14 14 14 38 0 52',
};
const icon = (k, c) => `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 64 64"><path d="${ICON[k]}" fill="none" stroke="${c}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

const jobs = {
  // letterhead pieces
  'line-gradient': [mm(170), mm(0.8), `<div style="width:100%;height:100%;background:linear-gradient(90deg,${BLUE},${GREEN} 70%,${MINT})"></div>`],
  'globe-corner': [mm(110), mm(110), `<svg width="100%" height="100%" viewBox="0 0 110 110">${globe(78, 78, 70, BLUE, .07, .5)}
     <path d="M8 96 C 30 90, 52 74, 66 52" fill="none" stroke="${GREEN}" stroke-opacity=".25" stroke-width=".7" stroke-dasharray=".3 2.2" stroke-linecap="round"/>
     <path d="${PLANE}" transform="translate(68 49) rotate(-55) scale(.28)" fill="${GREEN}" fill-opacity=".3"/></svg>`],
  'stripe': [mm(7), mm(297), `<div style="width:100%;height:100%;background:linear-gradient(180deg,#0D2A6E 0%,${BLUE} 45%,${GREEN} 85%,${MINT} 100%)"></div>`],
  // business cards: 96 x 56 mm = 90 x 50 trim + 3 mm bleed
  'card-dark': [mm(96), mm(56), `<div style="width:100%;height:100%;background:radial-gradient(90% 90% at 90% 0%,#1A4FB0 0,transparent 60%),${GRAD};position:relative;overflow:hidden">
     <svg style="position:absolute;inset:0" width="100%" height="100%" viewBox="0 0 96 56">${globe(84, 50, 34, '#fff', .09, .3)}</svg></div>`],
  'card-dark-plain': [mm(96), mm(56), `<div style="width:100%;height:100%;background:${GRAD}"></div>`],
  'card-light': [mm(96), mm(56), `<div style="width:100%;height:100%;background:#fff;position:relative;overflow:hidden">
     <svg style="position:absolute;inset:0" width="100%" height="100%" viewBox="0 0 96 56">${globe(86, 52, 30, BLUE, .06, .25)}</svg>
     <div style="position:absolute;left:0;right:0;bottom:0;height:${mm(3) + mm(1.6)}px;background:linear-gradient(90deg,${BLUE},${GREEN} 70%,${MINT})"></div></div>`],
  'card-light-v': [mm(96), mm(56), `<div style="width:100%;height:100%;background:#F3F6FA;position:relative;overflow:hidden">
     <svg style="position:absolute;inset:0" width="100%" height="100%" viewBox="0 0 96 56">${globe(80, 28, 40, BLUE, .07, .3)}
       <path d="M62 50 C 72 44, 80 34, 84 22" fill="none" stroke="${GREEN}" stroke-opacity=".5" stroke-width=".5" stroke-dasharray=".2 1.6" stroke-linecap="round"/>
       <path d="${PLANE}" transform="translate(84.6 19.6) rotate(-68) scale(.09)" fill="${GREEN}" fill-opacity=".6"/></svg></div>`],
};
for (const k of Object.keys(ICON)) { jobs['ic-' + k + '-blue'] = [256, 256, icon(k, BLUE)]; jobs['ic-' + k + '-mint'] = [256, 256, icon(k, MINT)]; }

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  for (const [name, [w, h, body]] of Object.entries(jobs)) {
    await pg.setViewportSize({ width: w, height: h });
    await pg.setContent(`<html><body style="margin:0;background:transparent;width:${w}px;height:${h}px;overflow:hidden">${body}</body></html>`);
    await pg.screenshot({ path: path.join(OUT, name + '.png'), omitBackground: true });
  }
  await b.close();
  console.log(Object.keys(jobs).length, 'assets');
})();
