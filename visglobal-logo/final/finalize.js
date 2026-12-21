// Fit each raw SVG to its painted bounds, then export SVG, PNG (transparent) and PDF.
// node finalize.js   (after python3 make_svgs.py)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const HERE = __dirname;
const RAW = path.join(HERE, 'svg-raw');
const PKG = path.join(HERE, 'VISGLOBAL-loqo');
const dirs = { svg: path.join(PKG, 'SVG'), png: path.join(PKG, 'PNG'), pdf: path.join(PKG, 'PDF'), soc: path.join(PKG, 'Sosial-media') };
Object.values(dirs).forEach(d => fs.mkdirSync(d, { recursive: true }));

const BLUE = '#123C8C', GREEN = '#13896F';

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.setContent('<html><body style="margin:0"></body></html>');

  // painted bounds of an svg string, in its own user units (measured on a raster, so strokes/caps count)
  const measure = svg => pg.evaluate(async svg => {
    const vb = svg.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
    const S = 4, w = vb[2] * S / 2, h = vb[3] * S / 2;
    const img = new Image();
    img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg)));
    await img.decode();
    const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
    const ctx = cv.getContext('2d'); ctx.drawImage(img, 0, 0, w, h);
    const d = ctx.getImageData(0, 0, w, h).data;
    let x0 = w, y0 = h, x1 = 0, y1 = 0;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3] > 8) {
      if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
    }
    const k = vb[2] / w;
    return [vb[0] + x0 * k, vb[1] + y0 * k, (x1 - x0 + 1) * k, (y1 - y0 + 1) * k];
  }, svg);

  const toPng = (svg, W, H, bg) => pg.evaluate(async ({ svg, W, H, bg }) => {
    const img = new Image();
    img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg)));
    await img.decode();
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const ctx = cv.getContext('2d');
    if (bg) { ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H); }
    ctx.drawImage(img, 0, 0, W, H);
    return cv.toDataURL('image/png').split(',')[1];
  }, { svg, W, H, bg });

  const fitted = {};
  for (const f of fs.readdirSync(RAW).filter(f => f.endsWith('.svg')).sort()) {
    const name = f.replace('.svg', '');
    let svg = fs.readFileSync(path.join(RAW, f), 'utf8');
    // big working viewBox so nothing is clipped while measuring
    svg = svg.replace(/viewBox="[^"]+"/, 'viewBox="-300 -300 1600 800"');
    const [x, y, w, h] = await measure(svg);
    const pad = Math.max(w, h) * 0.02;
    const vb = [x - pad, y - pad, w + 2 * pad, h + 2 * pad].map(v => +v.toFixed(2));
    const out = svg.replace(/<svg [^>]+>/, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb.join(' ')}" width="${Math.round(vb[2] * 2)}" height="${Math.round(vb[3] * 2)}">`);
    fs.writeFileSync(path.join(dirs.svg, f), out);
    fitted[name] = { svg: out, ar: vb[2] / vb[3] };

    const isIcon = name.includes('-ikon-');
    const W = isIcon ? 2048 : 3000, H = Math.round(W / (vb[2] / vb[3]));
    fs.writeFileSync(path.join(dirs.png, name + '.png'), Buffer.from(await toPng(out, W, H), 'base64'));

    const pw = 1000, ph = Math.round(pw / (vb[2] / vb[3]));
    const p2 = await b.newPage();
    await p2.setContent(`<html><head><style>@page{size:${pw}px ${ph}px;margin:0}body{margin:0}</style></head><body>${out.replace(/width="\d+" height="\d+"/, `width="${pw}" height="${ph}"`)}</body></html>`);
    await p2.pdf({ path: path.join(dirs.pdf, name + '.pdf'), width: pw + 'px', height: ph + 'px', printBackground: true });
    await p2.close();
    console.log('ok', name, vb.join(' '));
  }

  // social media: square avatar on the brand gradient, white mark; favicon as rounded app tile
  const whiteIcon = fitted['visglobal-ikon-ag'].svg;
  const inner = whiteIcon.replace(/<svg [^>]+>/, '').replace('</svg>', '');
  const ivb = whiteIcon.match(/viewBox="([^"]+)"/)[1].split(' ').map(Number);
  const square = (size, radius) => {
    const s = size * 0.62 / Math.max(ivb[2], ivb[3]);
    const cx = ivb[0] + ivb[2] / 2, cy = ivb[1] + ivb[3] / 2;
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${size} ${size}" width="${size}" height="${size}">
      <defs><linearGradient id="bgG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${BLUE}"/><stop offset="1" stop-color="${GREEN}"/></linearGradient></defs>
      <rect width="${size}" height="${size}" rx="${radius}" fill="url(#bgG)"/>
      <g transform="translate(${size / 2} ${size / 2}) scale(${s}) translate(${-cx} ${-cy})">${inner}</g></svg>`;
  };
  const avatar = square(1080, 0), fav = square(512, 112);
  fs.writeFileSync(path.join(dirs.soc, 'visglobal-avatar-1080.svg'), avatar);
  fs.writeFileSync(path.join(dirs.soc, 'visglobal-avatar-1080.png'), Buffer.from(await toPng(avatar, 1080, 1080), 'base64'));
  fs.writeFileSync(path.join(dirs.soc, 'visglobal-app-ikon-512.png'), Buffer.from(await toPng(fav, 512, 512), 'base64'));
  fs.writeFileSync(path.join(dirs.soc, 'visglobal-favicon-64.png'), Buffer.from(await toPng(square(512, 112), 64, 64), 'base64'));

  await b.close();
})();
