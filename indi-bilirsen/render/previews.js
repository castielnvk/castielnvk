// İlgara Kazımova — «İndi bilirsən»: five cinematic dark-tone look previews (stills only).
// node previews.js OUTDIR
const { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
const fs = require('fs'), path = require('path');
const W = 1920, H = 1080, TAU = Math.PI * 2;
const F = (n) => path.join(__dirname, 'fonts', n + '.ttf');
GlobalFonts.registerFromPath(F('CormorantGaramond_300Light'), 'CorL');
GlobalFonts.registerFromPath(F('CormorantGaramond_300Light_Italic'), 'CorLI');
GlobalFonts.registerFromPath(F('CormorantGaramond_400Regular_Italic'), 'CorI');
GlobalFonts.registerFromPath(F('CormorantGaramond_500Medium_Italic'), 'CorMI');
GlobalFonts.registerFromPath(F('CormorantGaramond_600SemiBold'), 'CorSB');
GlobalFonts.registerFromPath(F('Inter_200ExtraLight'), 'InterXL');
GlobalFonts.registerFromPath(F('Inter_300Light'), 'InterL');
GlobalFonts.registerFromPath(F('Inter_400Regular'), 'Inter');
GlobalFonts.registerFromPath(F('Oswald_200ExtraLight'), 'OswXL');
GlobalFonts.registerFromPath(F('Oswald_500Medium'), 'OswM');
GlobalFonts.registerFromPath(F('PlayfairDisplay_400Regular_Italic'), 'PFI');

function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const up = (s) => s.toLocaleUpperCase('tr-TR');
function rgba(hex, a) { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; }

// ---------- finishing
const GRAIN = (() => { const c = createCanvas(960, 540), x = c.getContext('2d'); const d = x.createImageData(960, 540), r = rng(3); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (r() + r() - 1) * 110; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; })();
function finish(ctx, { bars = 138, vig = 0.7, grain = 0.22 } = {}) {
  const g = ctx.createRadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 1.0);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${vig})`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = grain; ctx.drawImage(GRAIN, 0, 0, W, H); ctx.restore();
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, bars); ctx.fillRect(0, H - bars, W, bars);
}
function credit(ctx, col = '#cfc6b8', y = 108) {
  ctx.save(); ctx.font = '20px InterL'; ctx.fillStyle = col; ctx.globalAlpha = 0.7; ctx.textAlign = 'left';
  ctx.letterSpacing = '6px'; ctx.fillText('İLGARA KAZIMOVA', 120, y); ctx.textAlign = 'right'; ctx.fillText('İNDİ BİLİRSƏN', W - 120, y); ctx.restore();
}
function glowText(ctx, txt, x, y, font, col, glow, blur = 24, align = 'left') {
  ctx.save(); ctx.font = font; ctx.textAlign = align;
  ctx.shadowColor = glow; ctx.shadowBlur = blur; ctx.fillStyle = col; ctx.fillText(txt, x, y);
  ctx.shadowBlur = 0; ctx.fillText(txt, x, y); ctx.restore();
}
function headPath(ctx) {
  ctx.beginPath(); ctx.moveTo(330, 1100);
  ctx.bezierCurveTo(330, 1000, 300, 930, 260, 880); ctx.bezierCurveTo(150, 800, 115, 640, 135, 500);
  ctx.bezierCurveTo(160, 250, 330, 70, 560, 60); ctx.bezierCurveTo(760, 50, 880, 170, 900, 330);
  ctx.bezierCurveTo(905, 380, 900, 410, 915, 440); ctx.bezierCurveTo(940, 480, 975, 540, 985, 580);
  ctx.bezierCurveTo(990, 600, 975, 615, 950, 618); ctx.bezierCurveTo(930, 620, 915, 625, 915, 640);
  ctx.bezierCurveTo(935, 655, 935, 675, 920, 688); ctx.bezierCurveTo(935, 700, 935, 720, 915, 735);
  ctx.bezierCurveTo(905, 745, 905, 760, 915, 775); ctx.bezierCurveTo(925, 820, 890, 860, 830, 870);
  ctx.bezierCurveTo(770, 880, 700, 880, 680, 900); ctx.bezierCurveTo(660, 950, 660, 1030, 670, 1100); ctx.closePath();
}

// ---------- shared scene pieces
function bokeh(ctx, seed, n, cols, yMin, yMax, rMin, rMax, aMax) {
  const r = rng(seed);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < n; k++) {
    const x = r() * W, y = yMin + r() * (yMax - yMin), rad = rMin + Math.pow(r(), 2) * (rMax - rMin), col = cols[Math.floor(r() * cols.length)], a = 0.25 + r() * 0.75;
    const g = ctx.createRadialGradient(x, y, 0, x, y, rad);
    g.addColorStop(0, rgba(col, aMax * a * 0.55)); g.addColorStop(0.82, rgba(col, aMax * a * 0.7)); g.addColorStop(1, rgba(col, 0));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, rad, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
function rainGlass(ctx, seed, n) {
  const r = rng(seed);
  for (let k = 0; k < n; k++) {
    const x = r() * W, y = r() * H, s = 1.5 + Math.pow(r(), 3) * 6;
    if (r() < 0.28) { // running streak
      const L = 40 + r() * 180; const g = ctx.createLinearGradient(x, y - L, x, y);
      g.addColorStop(0, 'rgba(200,220,255,0)'); g.addColorStop(1, 'rgba(200,220,255,0.18)');
      ctx.strokeStyle = g; ctx.lineWidth = s * 0.5; ctx.beginPath(); ctx.moveTo(x + (r() - 0.5) * 6, y - L); ctx.lineTo(x, y); ctx.stroke();
    }
    ctx.fillStyle = 'rgba(5,10,18,0.3)'; ctx.beginPath(); ctx.ellipse(x, y, s, s * 1.15, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = 'rgba(210,230,255,0.35)'; ctx.beginPath(); ctx.arc(x - s * 0.3, y - s * 0.35, s * 0.35, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(180,210,255,0.12)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.ellipse(x, y, s, s * 1.15, 0, 0, TAU); ctx.stroke();
  }
}
function skyline(ctx, seed, baseY, col, winCol, blur) {
  const r = rng(seed); ctx.save(); if (blur) ctx.filter = `blur(${blur}px)`;
  let x = -30;
  while (x < W + 30) {
    const w = 50 + r() * 120, h = 120 + r() * 380;
    ctx.fillStyle = col; ctx.fillRect(x, baseY - h, w, h + 400);
    for (let yy = baseY - h + 16; yy < baseY; yy += 26) for (let xx = x + 8; xx < x + w - 10; xx += 18) if (r() > 0.78) { ctx.fillStyle = rgba(winCol, 0.35 + r() * 0.5); ctx.fillRect(xx, yy, 8, 12); }
    x += w + 3;
  }
  ctx.restore();
}
function cup(ctx, cx, cy, s, light = 1, coffee = true) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  // saucer
  let g = ctx.createLinearGradient(-320, 0, 320, 0); g.addColorStop(0, '#5a524a'); g.addColorStop(0.35, '#d8cec0'); g.addColorStop(1, '#141210');
  ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.beginPath(); ctx.ellipse(30, 238, 340, 62, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, 215, 320, 66, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = 'rgba(0,0,0,0.25)'; ctx.beginPath(); ctx.ellipse(0, 210, 200, 38, 0, 0, TAU); ctx.fill();
  // handle
  ctx.lineWidth = 34; ctx.strokeStyle = '#3a342f'; ctx.beginPath(); ctx.ellipse(205, 20, 70, 85, 0, -1.4, 1.5); ctx.stroke();
  ctx.lineWidth = 10; ctx.strokeStyle = 'rgba(255,240,220,0.18)'; ctx.beginPath(); ctx.ellipse(205, 20, 70, 85, 0, -1.2, 0.2); ctx.stroke();
  // body
  g = ctx.createLinearGradient(-200, 0, 200, 0); g.addColorStop(0, '#6c645b'); g.addColorStop(0.28, '#efe6d8'); g.addColorStop(0.55, '#a59b8e'); g.addColorStop(1, '#1b1815');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-200, -120); ctx.bezierCurveTo(-200, 60, -150, 190, -90, 205); ctx.lineTo(90, 205); ctx.bezierCurveTo(150, 190, 200, 60, 200, -120); ctx.closePath(); ctx.fill();
  // rim
  ctx.fillStyle = '#e9e0d2'; ctx.beginPath(); ctx.ellipse(0, -120, 200, 44, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = '#2a2420'; ctx.beginPath(); ctx.ellipse(0, -118, 184, 36, 0, 0, TAU); ctx.fill();
  if (coffee) {
    g = ctx.createRadialGradient(-50, -112, 5, 0, -110, 170); g.addColorStop(0, '#5a3418'); g.addColorStop(1, '#140a05');
    ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, -108, 176, 30, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = 'rgba(255,210,150,0.25)'; ctx.beginPath(); ctx.ellipse(-70, -112, 40, 6, -0.1, 0, TAU); ctx.fill();
  } else { // empty: dried ring
    ctx.strokeStyle = 'rgba(90,52,24,0.6)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(0, -100, 160, 24, 0, 0, TAU); ctx.stroke();
  }
  ctx.restore();
}
function steam(ctx, cx, cy, h, seed, alpha) {
  const r = rng(seed);
  ctx.save(); ctx.filter = 'blur(10px)'; ctx.lineCap = 'round';
  for (let k = 0; k < 5; k++) {
    const x0 = cx + (r() - 0.5) * 160, amp = 30 + r() * 50, ph = r() * TAU;
    ctx.strokeStyle = `rgba(230,220,205,${alpha * (0.5 + r() * 0.5)})`; ctx.lineWidth = 14 + r() * 20;
    ctx.beginPath(); ctx.moveTo(x0, cy);
    for (let j = 1; j <= 30; j++) { const u = j / 30; ctx.lineTo(x0 + Math.sin(u * 5 + ph) * amp * u + u * 40, cy - u * h); }
    ctx.stroke();
  }
  ctx.restore();
}
function candle(ctx, cx, baseY, w, h, melt, glow = 1) {
  // glow
  const fy = baseY - h - 70;
  let g = ctx.createRadialGradient(cx, fy, 0, cx, fy, 700 * glow);
  g.addColorStop(0, 'rgba(255,170,80,0.42)'); g.addColorStop(0.35, 'rgba(255,120,40,0.12)'); g.addColorStop(1, 'rgba(255,120,40,0)');
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
  // body
  g = ctx.createLinearGradient(cx - w / 2, 0, cx + w / 2, 0); g.addColorStop(0, '#3a2a1c'); g.addColorStop(0.4, '#e8d5b0'); g.addColorStop(1, '#2a1c12');
  ctx.fillStyle = g; ctx.fillRect(cx - w / 2, baseY - h, w, h);
  ctx.fillStyle = '#f3e3c2'; ctx.beginPath(); ctx.ellipse(cx, baseY - h, w / 2, w * 0.12, 0, 0, TAU); ctx.fill();
  // drips
  const r = rng(11);
  for (let k = 0; k < 6; k++) {
    const dx = cx - w / 2 + 8 + r() * (w - 16), L = 30 + r() * 140 * melt, dw = 10 + r() * 14;
    ctx.fillStyle = k % 2 ? '#efdcb7' : '#d9c39a';
    ctx.beginPath(); ctx.moveTo(dx - dw / 2, baseY - h); ctx.lineTo(dx - dw / 2, baseY - h + L); ctx.arc(dx, baseY - h + L, dw / 2, Math.PI, 0, true); ctx.lineTo(dx + dw / 2, baseY - h); ctx.fill();
  }
  // wick + flame
  ctx.strokeStyle = '#1a120c'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(cx, baseY - h); ctx.lineTo(cx + 2, baseY - h - 22); ctx.stroke();
  ctx.save(); ctx.filter = 'blur(2px)';
  g = ctx.createRadialGradient(cx, fy + 30, 2, cx, fy + 10, 60);
  g.addColorStop(0, '#fffbe8'); g.addColorStop(0.4, '#ffd27a'); g.addColorStop(0.8, '#ff8a2a'); g.addColorStop(1, 'rgba(255,100,20,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(cx, fy - 50); ctx.bezierCurveTo(cx + 30, fy, cx + 26, fy + 44, cx, fy + 50); ctx.bezierCurveTo(cx - 26, fy + 44, cx - 30, fy, cx, fy - 50); ctx.fill();
  ctx.restore();
}

// ================= CONCEPT 1: "Gecə şəhəri" — rain on the window, city bokeh, blue-black + amber
function c1(ctx, v) {
  let g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#04060b'); g.addColorStop(1, '#0c1826');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  skyline(ctx, 5, H * 0.86, '#08101b', '#e7a95a', 7);
  ctx.save(); ctx.filter = 'blur(6px)'; bokeh(ctx, v ? 21 : 12, 45, ['#ffb35a', '#ffd9a0', '#e8894a', '#5fb8c0'], H * 0.3, H * 0.95, 20, 130, 0.32); ctx.restore();
  bokeh(ctx, v ? 5 : 6, 30, ['#ffcf8a', '#9fd6ff'], H * 0.4, H * 0.9, 4, 16, 0.5);
  ctx.save(); ctx.filter = 'blur(0.6px)'; rainGlass(ctx, 7, 300); ctx.restore();
  finish(ctx); credit(ctx);
  if (!v) {
    ctx.save(); ctx.font = '26px InterL'; ctx.letterSpacing = '14px'; ctx.fillStyle = 'rgba(230,220,200,0.75)'; ctx.fillText(up('Minlər içində'), 160, 640); ctx.restore();
    glowText(ctx, 'gəzirəm tənha.', 150, 790, '150px CorLI', '#f2e6d2', 'rgba(255,190,110,0.55)', 40);
  } else {
    glowText(ctx, 'Yenə qulağımda', W / 2, 520, '96px CorL', '#e9e2d6', 'rgba(140,190,255,0.5)', 30, 'center');
    glowText(ctx, 'şəhərin səsi.', W / 2, 670, '150px CorLI', '#ffd9a0', 'rgba(255,170,80,0.6)', 44, 'center');
  }
}

// ================= CONCEPT 2: "Soyuyan qəhvə" — chiaroscuro still life, coffee + candle, warm amber on black
function c2(ctx, v) {
  ctx.fillStyle = '#060403'; ctx.fillRect(0, 0, W, H);
  let g = ctx.createRadialGradient(W * 0.32, H * 0.45, 0, W * 0.32, H * 0.45, W * 0.6);
  g.addColorStop(0, 'rgba(120,70,30,0.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // table
  g = ctx.createLinearGradient(0, H * 0.66, 0, H); g.addColorStop(0, '#1d120a'); g.addColorStop(1, '#070403');
  ctx.fillStyle = g; ctx.fillRect(0, H * 0.66, W, H * 0.34);
  const r = rng(4); ctx.strokeStyle = 'rgba(255,200,140,0.04)'; for (let k = 0; k < 40; k++) { ctx.lineWidth = 1 + r() * 2; const y = H * 0.67 + r() * H * 0.33; ctx.beginPath(); ctx.moveTo(0, y); ctx.bezierCurveTo(W * 0.3, y + 4, W * 0.6, y - 4, W, y + 2); ctx.stroke(); }
  if (!v) {
    candle(ctx, 1760, H * 0.8, 100, 300, 0.6, 0.85);
    cup(ctx, 640, 620, 1.05, 1, true);
    steam(ctx, 640, 490, 380, 3, 0.16);
    finish(ctx); credit(ctx, '#d9c6a6');
    glowText(ctx, 'Fincanda', 1140, 360, '92px CorL', '#e9dcc6', 'rgba(255,170,90,0.35)', 24);
    glowText(ctx, 'soyuyur qəhvə,', 1140, 480, '118px CorLI', '#f3c98a', 'rgba(255,150,60,0.5)', 34);
  } else {
    candle(ctx, W / 2 + 330, H * 0.9, 190, 560, 1.0, 1.3);
    cup(ctx, 520, 760, 0.62, 1, true);
    steam(ctx, 520, 680, 220, 8, 0.1);
    finish(ctx); credit(ctx, '#d9c6a6');
    glowText(ctx, 'Vaxt əriyir', 230, 420, '128px CorL', '#f1e2c8', 'rgba(255,160,70,0.45)', 30);
    glowText(ctx, 'şam kimi.', 300, 560, '150px CorLI', '#f5b866', 'rgba(255,140,40,0.6)', 40);
  }
}

// ================= CONCEPT 3: "Göy işıq" — phone glow in the dark, cold cyan monochrome, profile lit by the screen
function phone(ctx, x, y, s, rot, mode) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  const w = 380, h = 780;
  ctx.fillStyle = '#05070a'; ctx.beginPath(); ctx.roundRect(-w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 58); ctx.fill();
  const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#0d4f9e'); g.addColorStop(1, '#06162e');
  ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 46); ctx.fill();
  ctx.fillStyle = '#e8f3ff'; ctx.textAlign = 'center';
  ctx.font = '22px InterL'; ctx.fillText('02:47', 0, -h / 2 + 50);
  if (mode === 'call') {
    ctx.font = '30px InterL'; ctx.globalAlpha = 0.7; ctx.fillText('zəng edir…', 0, -170); ctx.globalAlpha = 1;
    ctx.font = '76px InterXL'; ctx.fillText('Sən', 0, -230);
    ctx.fillStyle = '#ff4d5e'; ctx.beginPath(); ctx.arc(-95, 250, 46, 0, TAU); ctx.fill();
    ctx.fillStyle = '#35d07f'; ctx.beginPath(); ctx.arc(95, 250, 46, 0, TAU); ctx.fill();
    ctx.fillStyle = '#e8f3ff'; ctx.font = '22px InterL'; ctx.fillText('Rədd et', -95, 330); ctx.fillText('Cavab ver', 95, 330);
  } else {
    ctx.textAlign = 'left'; ctx.font = '34px InterL'; ctx.fillText('Buraxılmış zənglər', -w / 2 + 36, -h / 2 + 130);
    for (let k = 0; k < 7; k++) {
      const yy = -h / 2 + 210 + k * 72;
      ctx.fillStyle = k < 5 ? '#ff7a86' : '#cfe3ff'; ctx.font = '30px Inter'; ctx.fillText('Sən', -w / 2 + 36, yy);
      ctx.fillStyle = 'rgba(220,235,255,0.6)'; ctx.font = '20px InterL'; ctx.fillText(['02:41', '02:33', '02:20', '01:58', '01:12', 'dünən', 'dünən'][k], -w / 2 + 36, yy + 28);
      ctx.fillStyle = 'rgba(220,235,255,0.15)'; ctx.fillRect(-w / 2 + 36, yy + 44, w - 72, 1);
    }
  }
  ctx.restore();
}
function c3(ctx, v) {
  ctx.fillStyle = '#020306'; ctx.fillRect(0, 0, W, H);
  const lx = v ? 1460 : 1080, ly = v ? 640 : 640;
  let g = ctx.createRadialGradient(lx, ly, 0, lx, ly, 900);
  g.addColorStop(0, 'rgba(40,120,255,0.38)'); g.addColorStop(0.5, 'rgba(20,70,160,0.1)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // profile lit by the screen (rim light)
  const hx = v ? 120 : 140, hy = 260, hs = 0.74;
  ctx.save(); ctx.translate(hx, hy); ctx.scale(hs, hs);
  headPath(ctx); ctx.fillStyle = '#03050a'; ctx.fill();
  ctx.clip(); ctx.translate(-50, 0); ctx.filter = 'blur(22px)'; ctx.lineWidth = 90; ctx.strokeStyle = 'rgba(60,150,255,0.55)'; headPath(ctx); ctx.stroke();
  ctx.restore();
  ctx.save(); ctx.translate(hx, hy); ctx.scale(hs, hs); ctx.beginPath(); ctx.rect(560, 0, 600, 1200); ctx.clip(); ctx.filter = 'blur(2px)'; headPath(ctx); ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(150,205,255,0.8)'; ctx.stroke(); ctx.restore();
  phone(ctx, lx, ly, v ? 0.9 : 0.78, v ? -0.06 : 0.1, v ? 'missed' : 'call');
  bokeh(ctx, 31, 22, ['#4f8dff', '#7fd0ff'], 150, H - 150, 10, 60, 0.35);
  finish(ctx, { vig: 0.8 }); credit(ctx, '#a9c6ff');
  if (!v) {
    glowText(ctx, 'Telefon üzümə', 1790, 500, '72px InterXL', '#dbe9ff', 'rgba(60,140,255,0.7)', 28, 'right');
    glowText(ctx, 'göy işıq saçır,', 1790, 590, '72px InterL', '#9ccaff', 'rgba(60,140,255,0.9)', 34, 'right');
  } else {
    ctx.save(); ctx.font = '22px InterL'; ctx.letterSpacing = '12px'; ctx.fillStyle = 'rgba(160,200,255,0.75)'; ctx.fillText(up('Zənglərinə'), 780, 470); ctx.restore();
    glowText(ctx, 'dedim mən', 770, 580, '96px CorL', '#e6efff', 'rgba(80,150,255,0.6)', 28);
    glowText(ctx, 'bəsdir.', 770, 700, '150px CorLI', '#ffffff', 'rgba(80,150,255,0.9)', 40);
  }
}

// ================= CONCEPT 4: "Qırılan sap" — minimal black, a single crimson thread that snaps
function thread(ctx, x0, y0, x1, y1, sag, col) {
  ctx.save(); ctx.lineCap = 'round';
  ctx.filter = 'blur(8px)'; ctx.strokeStyle = 'rgba(0,0,0,0.9)'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(x0 + 20, y0 + 40); ctx.quadraticCurveTo((x0 + x1) / 2 + 20, Math.max(y0, y1) + sag + 40, x1 + 20, y1 + 40); ctx.stroke();
  ctx.filter = 'blur(6px)'; ctx.strokeStyle = rgba(col, 0.6); ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo((x0 + x1) / 2, Math.max(y0, y1) + sag, x1, y1); ctx.stroke();
  ctx.filter = 'none'; ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.stroke();
  ctx.strokeStyle = 'rgba(255,200,200,0.4)'; ctx.lineWidth = 1; ctx.stroke();
  ctx.restore();
}
function fray(ctx, x, y, dir, col) {
  const r = rng(Math.round(x));
  ctx.save(); ctx.strokeStyle = col; ctx.lineCap = 'round';
  for (let k = 0; k < 9; k++) { ctx.lineWidth = 1 + r() * 1.5; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + dir * (10 + r() * 20), y + (r() - 0.5) * 30, x + dir * (20 + r() * 40), y + (r() - 0.5) * 50); ctx.stroke(); }
  ctx.restore();
}
function c4(ctx, v) {
  ctx.fillStyle = '#060506'; ctx.fillRect(0, 0, W, H);
  let g = ctx.createRadialGradient(W / 2, H * 0.4, 0, W / 2, H * 0.4, W * 0.55);
  g.addColorStop(0, 'rgba(70,60,62,0.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // dust in the light beam
  const r = rng(9); ctx.fillStyle = 'rgba(255,240,230,0.5)'; for (let k = 0; k < 120; k++) { const x = W * 0.3 + r() * W * 0.4, y = r() * H; ctx.globalAlpha = r() * 0.4; ctx.beginPath(); ctx.arc(x, y, r() * 2, 0, TAU); ctx.fill(); } ctx.globalAlpha = 1;
  const red = '#c3142d';
  if (!v) {
    thread(ctx, -40, 420, 860, 560, 120, red); fray(ctx, 860, 560, 1, red);
    thread(ctx, 1060, 520, W + 40, 380, 140, red); fray(ctx, 1060, 520, -1, red);
    finish(ctx); credit(ctx, '#bdb3b3');
    glowText(ctx, 'Qırıldı eşq', 300, 790, '120px CorL', '#efe7e4', 'rgba(255,60,80,0.25)', 24);
    glowText(ctx, 'sap kimi.', 1080, 790, '120px CorLI', '#ff4a5f', 'rgba(255,40,60,0.6)', 30);
  } else {
    // a slack thread falling, the words lying on it
    thread(ctx, -40, 300, W + 40, 300, 520, red);
    finish(ctx); credit(ctx, '#bdb3b3');
    glowText(ctx, 'Sən dərin-dərin', W / 2, 520, '110px CorL', '#efe7e4', 'rgba(255,255,255,0.2)', 20, 'center');
    glowText(ctx, 'nəfəs al.', W / 2, 670, '160px CorLI', '#ff4a5f', 'rgba(255,40,60,0.55)', 36, 'center');
  }
}

// ================= CONCEPT 5: "Şam kimi əriyən vaxt" — molten gold type, clock, smoke; gold on black
function meltText(ctx, txt, x, y, size, font, seed, amount) {
  const oc = createCanvas(W, H), o = oc.getContext('2d');
  o.font = `${size}px ${font}`; o.textAlign = 'center'; o.fillStyle = '#fff'; o.fillText(txt, x, y);
  const d = o.getImageData(0, 0, W, H).data;
  const r = rng(seed);
  // drips from the bottom edge of the letters
  o.fillStyle = '#fff';
  for (let xx = 0; xx < W; xx += 6) {
    let bottom = -1;
    for (let yy = Math.min(H - 1, y + size * 0.3); yy > y - size; yy--) if (d[(yy * W + xx) * 4 + 3] > 200) { bottom = yy; break; }
    if (bottom > y - size * 0.06 && r() < 0.09) {
      const L = (15 + r() * 120) * amount, dw = 6 + r() * 9;
      o.beginPath(); o.moveTo(xx - dw / 2, bottom - 4); o.lineTo(xx - dw / 2, bottom + L); o.arc(xx, bottom + L, dw / 2, Math.PI, 0, true); o.lineTo(xx + dw / 2, bottom - 4); o.fill();
    }
  }
  // gold fill through the mask
  o.globalCompositeOperation = 'source-in';
  const g = o.createLinearGradient(0, y - size, 0, y + 200);
  g.addColorStop(0, '#fff1c4'); g.addColorStop(0.35, '#e3b157'); g.addColorStop(0.7, '#9b6a1f'); g.addColorStop(1, '#4f330c');
  o.fillStyle = g; o.fillRect(0, 0, W, H);
  ctx.save(); ctx.shadowColor = 'rgba(255,170,60,0.45)'; ctx.shadowBlur = 40; ctx.drawImage(oc, 0, 0); ctx.restore();
}
function clockFace(ctx, cx, cy, R, alpha, hh, mm) {
  ctx.save(); ctx.translate(cx, cy); ctx.globalAlpha = alpha; ctx.strokeStyle = '#d6b26a'; ctx.fillStyle = '#d6b26a';
  ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, R * 0.92, 0, TAU); ctx.stroke();
  const rn = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
  ctx.font = `${R * 0.11}px CorSB`; ctx.textAlign = 'center';
  for (let k = 0; k < 12; k++) { const a = (k / 12) * TAU - Math.PI / 2; ctx.fillText(rn[k], Math.cos(a) * R * 0.8, Math.sin(a) * R * 0.8 + R * 0.04); }
  for (let k = 0; k < 60; k++) { const a = (k / 60) * TAU; ctx.beginPath(); ctx.moveTo(Math.cos(a) * R * 0.92, Math.sin(a) * R * 0.92); ctx.lineTo(Math.cos(a) * R * (k % 5 ? 0.89 : 0.86), Math.sin(a) * R * (k % 5 ? 0.89 : 0.86)); ctx.stroke(); }
  ctx.lineWidth = 6; const ah = (hh / 12) * TAU - Math.PI / 2, am = (mm / 60) * TAU - Math.PI / 2;
  ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(ah) * R * 0.5, Math.sin(ah) * R * 0.5); ctx.stroke();
  ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(am) * R * 0.75, Math.sin(am) * R * 0.75); ctx.stroke();
  ctx.restore();
}
function smoke(ctx, cx, cy, h, seed) {
  const r = rng(seed); ctx.save(); ctx.filter = 'blur(14px)';
  for (let k = 0; k < 4; k++) { ctx.strokeStyle = `rgba(200,190,175,${0.05 + r() * 0.05})`; ctx.lineWidth = 20 + r() * 30; ctx.beginPath(); ctx.moveTo(cx, cy); const ph = r() * 6; for (let j = 1; j <= 30; j++) { const u = j / 30; ctx.lineTo(cx + Math.sin(u * 6 + ph) * 80 * u, cy - u * h); } ctx.stroke(); }
  ctx.restore();
}
function c5(ctx, v) {
  ctx.fillStyle = '#050403'; ctx.fillRect(0, 0, W, H);
  let g = ctx.createRadialGradient(W / 2, H * 0.42, 0, W / 2, H * 0.42, W * 0.5);
  g.addColorStop(0, 'rgba(90,60,25,0.45)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  clockFace(ctx, W / 2, H * 0.47, 430, 0.16, 2, 47);
  if (!v) {
    smoke(ctx, W / 2, 330, 300, 5);
    meltText(ctx, 'Vaxt əriyir', W / 2, 520, 190, 'CorL', 3, 1);
    meltText(ctx, 'şam kimi', W / 2, 760, 190, 'CorLI', 8, 1.4);
    finish(ctx); credit(ctx, '#d6b26a');
  } else {
    cup(ctx, W / 2, 610, 0.85, 1, false);
    finish(ctx); credit(ctx, '#d6b26a');
    meltText(ctx, 'İndi bilirsən', W / 2, 300, 150, 'CorLI', 12, 0.35);
    ctx.save(); ctx.font = '30px InterL'; ctx.letterSpacing = '14px'; ctx.textAlign = 'center'; ctx.fillStyle = 'rgba(230,200,140,0.8)';
    ctx.fillText(up('eşqsiz həyat boş fincana dönür dərhal'), W / 2, 900); ctx.restore();
  }
}

const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const concepts = [c1, c2, c3, c4, c5];
concepts.forEach((fn, i) => [0, 1].forEach((v) => {
  const c = createCanvas(W, H), ctx = c.getContext('2d'); fn(ctx, v);
  fs.writeFileSync(path.join(out, `concept${i + 1}_${v ? 'b' : 'a'}.png`), c.toBuffer('image/png'));
}));
