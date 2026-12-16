// Scenes: intro, verse I (two passes), chorus (variant 0 = first chorus, 1 = second chorus).
// Every scene paints the whole frame and returns the lyric layout spec {x, y, align, w, ...}.
const C = require('./core');
const { W, H, TAU, P, clamp, lerp, smooth, eOut, eIn, eIO, eBack, rng, hash, noise1, rgba, beatPulse, bass, treble, loud, canvas,
  glow, beam, dust, bokeh, rainFall, glass, makeSkyline, phone, screenBg, statusBar, litProfile, leaves, heartPath, leafPath } = C;

function bgGrad(ctx, top, bot) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
function fog(ctx, y, h, a, t = 0) {
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.filter = 'blur(40px)';
  for (let k = 0; k < 6; k++) { const x = ((k * 420 + t * 18 * (k % 2 ? 1 : -0.7)) % (W + 800)) - 400; ctx.fillStyle = rgba(P.azure, a * (0.5 + 0.5 * hash(k))); ctx.beginPath(); ctx.ellipse(x, y + Math.sin(k) * h * 0.2, 420, h * 0.5, 0, 0, TAU); ctx.fill(); }
  ctx.restore();
}

// ------------------------------------------------------------------ pre-rendered assets
const SKY_FAR = makeSkyline(11, 3200, 900, '#071a33', ['#3b8cff', '#62d6ff', '#9fc8ff'], 0.12, 160, 560);
const SKY_NEAR = makeSkyline(23, 3400, 980, '#02070f', ['#62d6ff', '#d6efff', '#3b8cff'], 0.2, 90, 420);
const WOOD = (() => {
  const c = canvas(), x = c.getContext('2d'), r = rng(9);
  const g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#071425'); g.addColorStop(1, '#02060d'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  for (let k = 0; k < 140; k++) {
    const y = r() * H; x.strokeStyle = `rgba(120,170,230,${0.015 + r() * 0.035})`; x.lineWidth = 1 + r() * 3;
    x.beginPath(); x.moveTo(-50, y); for (let j = 0; j <= 20; j++) x.lineTo(j * W / 20, y + Math.sin(j * 0.7 + k) * 6 + (r() - 0.5) * 3); x.stroke();
  }
  return c;
})();
const TITLE_PTS = (() => {
  const c = canvas(), x = c.getContext('2d');
  x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = '210px CorLI'; x.fillText('İndi bilirsən', W / 2, 600);
  const d = x.getImageData(0, 0, W, H).data, pts = [], r = rng(4);
  for (let y = 300; y < 700; y += 4) for (let xx = 300; xx < 1620; xx += 4) if (d[(y * W + xx) * 4 + 3] > 120) pts.push([xx, y, r(), r(), r()]);
  return pts;
})();

// ------------------------------------------------------------------ INTRO (0 → 20.6): dark room, phone wakes up, title from light
function lockScreen(t, nNotif, arrive) {
  return (ctx, sw, sh) => {
    screenBg(ctx, sw, sh, 1, '#0b3c86', '#020a1a');
    glow(ctx, sw * 0.7, sh * 0.25, 380, P.cyan, 0.25);
    statusBar(ctx, sw, '');
    ctx.fillStyle = '#eef6ff'; ctx.textAlign = 'center'; ctx.font = '22px InterL'; ctx.fillText('Cümə, 16 dekabr', sw / 2, 128);
    ctx.font = '118px InterXL'; ctx.fillText('03:14', sw / 2, 245);
    for (let k = 0; k < nNotif; k++) {
      const age = t - arrive[k], p = eBack(age / 0.45), y = 300 + (nNotif - 1 - k) * 92;
      ctx.save(); ctx.globalAlpha = clamp(age / 0.3); ctx.translate(sw / 2, y + 40); ctx.scale(lerp(0.85, 1, p), lerp(0.85, 1, p));
      ctx.fillStyle = 'rgba(200,225,255,0.16)'; ctx.beginPath(); ctx.roundRect(-sw / 2 + 22, -38, sw - 44, 78, 20); ctx.fill();
      ctx.fillStyle = P.red; ctx.beginPath(); ctx.arc(-sw / 2 + 58, 0, 17, 0, TAU); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.font = '19px Inter'; ctx.textAlign = 'left'; ctx.fillText('Sən', -sw / 2 + 88, -6);
      ctx.fillStyle = 'rgba(230,240,255,0.7)'; ctx.font = '16px InterL'; ctx.fillText('Buraxılmış zəng', -sw / 2 + 88, 18);
      ctx.textAlign = 'right'; ctx.fillText(`03:${String(2 + k * 2).padStart(2, '0')}`, sw / 2 - 40, -6);
      ctx.restore();
    }
  };
}
const NOTIF_T = [6.2, 7.9, 9.5, 11.0, 12.4];
function intro(ctx, s) {
  const t = s.t;
  ctx.fillStyle = P.black; ctx.fillRect(0, 0, W, H);
  const wake = smooth(2.5, 5.5, t), titleP = smooth(12.5, 15.5, t), out = smooth(18.4, 20.4, t);
  // window behind: far city bokeh through rain
  ctx.save(); ctx.globalAlpha = 0.25 + 0.6 * wake;
  ctx.filter = 'blur(16px)'; ctx.drawImage(SKY_FAR, -200 - t * 6, -260); ctx.filter = 'none';
  bokeh(ctx, t, 3, 40, [P.azure, P.cyan, P.ice], 200, 800, 14, 90, 0.35 * wake, 8);
  ctx.restore();
  glass(ctx, t, 0.35 + 0.5 * wake);
  ctx.fillStyle = 'rgba(1,3,8,0.55)'; ctx.fillRect(0, 0, W, H);
  // table plane
  const tg = ctx.createLinearGradient(0, 640, 0, H); tg.addColorStop(0, '#030b18'); tg.addColorStop(1, '#010306');
  ctx.fillStyle = tg; ctx.beginPath(); ctx.moveTo(0, 700); ctx.lineTo(W, 660); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill();
  // phone lying on the table (fake perspective) — vibrates on each notification
  let jit = 0; NOTIF_T.forEach((nt) => { const a = t - nt; if (a > 0 && a < 0.5) jit += Math.sin(a * 90) * 4 * (1 - a / 0.5); });
  const n = NOTIF_T.filter((nt) => t >= nt).length;
  const cx = 960 + jit, cy = 790, push = 1 + 0.08 * smooth(0, 20, t);
  glow(ctx, cx, cy - 20, 900 * push, P.blue, 0.35 * wake * (1 - 0.6 * titleP));
  ctx.save(); ctx.translate(cx, cy); ctx.scale(push, push * 0.42); ctx.rotate(-0.32);
  ctx.globalAlpha = 1;
  phone(ctx, 0, 0, 0.62, 0, (c, sw, sh) => { lockScreen(t, n, NOTIF_T)(c, sw, sh); c.fillStyle = `rgba(0,0,0,${1 - wake})`; c.fillRect(0, 0, sw, sh); }, { emit: 0 });
  ctx.restore();
  // light spill on the table
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.filter = 'blur(50px)'; ctx.fillStyle = rgba(P.blue, 0.22 * wake); ctx.beginPath(); ctx.ellipse(cx, cy + 40, 520, 120, -0.1, 0, TAU); ctx.fill(); ctx.restore();
  dust(ctx, t, 8, 160, 300, 150, 1700, 900, P.ice, 0.35 * wake);
  // title assembling out of light particles
  if (titleP > 0) {
    ctx.fillStyle = `rgba(0,2,8,${0.55 * titleP})`; ctx.fillRect(0, 0, W, H);
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (const [x, y, a, b, c] of TITLE_PTS) {
      const p = eIO(clamp((t - 12.3 - c * 2.2) / 1.8));
      const sx = W / 2 + (a - 0.5) * 2600, sy = 900 + (b - 0.5) * 700;
      const o = eIn(clamp((t - 18.4 - a * 1.2) / 1.4));
      const px = lerp(sx, x, p) + o * (a - 0.5) * 300, py = lerp(sy, y, p) - o * (220 + b * 300);
      const al = (0.25 + 0.75 * p) * (1 - o);
      if (al <= 0.01) continue;
      ctx.fillStyle = rgba(p > 0.98 ? P.white : P.cyan, al * 0.9); ctx.fillRect(px, py, 3.2, 3.2);
    }
    ctx.restore();
    const ta = smooth(14.5, 16, t) * (1 - out);
    ctx.save(); ctx.globalAlpha = ta; ctx.filter = 'blur(14px)'; ctx.globalCompositeOperation = 'lighter';
    ctx.fillStyle = rgba(P.azure, 0.7); ctx.textAlign = 'center'; ctx.font = '210px CorLI'; ctx.fillText('İndi bilirsən', W / 2, 600); ctx.restore();
    ctx.save(); ctx.globalAlpha = smooth(15, 16.5, t) * (1 - out); ctx.fillStyle = P.ice; ctx.textAlign = 'center'; ctx.font = '26px InterL'; ctx.letterSpacing = '18px';
    ctx.fillText('İLGARA KAZIMOVA', W / 2 + 9, 380); ctx.letterSpacing = '8px'; ctx.font = '18px InterL'; ctx.globalAlpha *= 0.7; ctx.fillText('SÖZLƏR: CEYHUN MƏMMƏDOV   ·   MUSİQİ: AYTƏN ƏLİYEVA', W / 2 + 4, 700); ctx.restore();
  }
  return null;
}

// ------------------------------------------------------------------ V1 L0: «Yenə qulağımda şəhərin səsi» — the city's sound waves travel to her ear
function citySound(ctx, s) {
  const t = s.t, lt = s.lt;
  bgGrad(ctx, '#020814', '#071a35');
  glow(ctx, 520, 360, 900, P.navy, 0.6);
  ctx.save(); ctx.filter = 'blur(3px)'; ctx.drawImage(SKY_FAR, -300 - lt * 14, -120); ctx.restore();
  fog(ctx, 820, 160, 0.06, t);
  ctx.drawImage(SKY_NEAR, -200 - lt * 26, 30);
  bokeh(ctx, t, 41, 30, [P.cyan, P.ice], 760, 1000, 3, 10, 0.6, 30);
  rainFall(ctx, t, 3, 260, 0.16);
  // sound rings from the city towards the ear
  const ex = 1240, ey = 470;
  const src = [[240, 640], [520, 560], [760, 700], [380, 760], [900, 610]];
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  src.forEach(([sx, sy], i) => {
    for (let k = 0; k < 5; k++) {
      const ph = ((lt * 0.45 + k / 5 + i * 0.13) % 1);
      const R = ph * 900, a = (1 - ph) * 0.35 * (0.6 + bass(t) * 0.8);
      const ang = Math.atan2(ey - sy, ex - sx);
      ctx.strokeStyle = rgba(P.cyan, a); ctx.lineWidth = 1.5 + (1 - ph) * 2;
      ctx.beginPath(); ctx.arc(sx, sy, R, ang - 0.5, ang + 0.5); ctx.stroke();
    }
    glow(ctx, sx, sy, 60, P.cyan, 0.4 + beatPulse(t + i * 0.1) * 0.4);
  });
  ctx.restore();
  // audio scope ribbon flowing into the ear
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let layer = 0; layer < 3; layer++) {
    ctx.beginPath();
    for (let k = 0; k <= 120; k++) {
      const u = k / 120, x = lerp(80, ex, u), amp = loud(t - (1 - u) * 1.6) * 120 * (0.4 + u * 0.6);
      const y = lerp(560, ey, eIO(u)) + Math.sin(u * 40 - t * 9 + layer * 1.7) * amp * (0.35 + 0.3 * layer) * Math.sin(u * Math.PI);
      k ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.strokeStyle = rgba(layer ? P.azure : P.ice, layer ? 0.25 : 0.6); ctx.lineWidth = layer ? 3 : 1.4; ctx.stroke();
  }
  ctx.restore();
  litProfile(ctx, 2120, 40, 0.98, t, 0.9 + bass(t) * 0.4, true);
  glow(ctx, ex, ey, 160, P.cyan, 0.25 + loud(t) * 0.3);
  return { x: 150, y: 300, align: 'left', w: 900 };
}

// ------------------------------------------------------------------ V1 L4: «Yenə qulağımda şəhərin səsi» — equaliser skyline on a wet street
function eqCity(ctx, s) {
  const t = s.t, lt = s.lt;
  bgGrad(ctx, '#01050d', '#06142a');
  ctx.save(); ctx.filter = 'blur(10px)'; ctx.globalAlpha = 0.7; ctx.drawImage(SKY_FAR, -500 + lt * 10, -200); ctx.restore();
  const base = 700, n = 46, bw = W / n;
  const EQ = eqCity.buf || (eqCity.buf = canvas()), ex = EQ.getContext('2d'); ex.clearRect(0, 0, W, H);
  { const ctx = ex;
    ctx.save();
    for (let k = 0; k < n; k++) {
      const f = k / n, e = lerp(bass(t - f * 0.15), treble(t - (1 - f) * 0.15), f) * 0.7 + loud(t) * 0.3;
      const h = 110 + hash(k) * 220 + e * 330 * (0.4 + noise1(k * 0.7 + t * 2, 3));
      const x = k * bw + 2;
      const g = ctx.createLinearGradient(0, base - h, 0, base); g.addColorStop(0, '#0d2f5c'); g.addColorStop(1, '#030a16');
      ctx.fillStyle = g; ctx.fillRect(x, base - h, bw - 4, h);
      const r = rng(k * 31);
      for (let yy = base - h + 10; yy < base - 6; yy += 16) for (let xx = x + 5; xx < x + bw - 10; xx += 11) if (r() < 0.3) { ctx.fillStyle = rgba(r() < 0.5 ? P.cyan : P.ice, 0.25 + r() * 0.5); ctx.fillRect(xx, yy, 5, 8); }
      ctx.fillStyle = rgba(P.cyan, 0.9); ctx.fillRect(x, base - h - 3, bw - 4, 2);
      glow(ctx, x + bw / 2, base - h, 40, P.cyan, 0.25 * e);
    }
    ctx.restore();
  }
  ctx.drawImage(EQ, 0, 0);
  ctx.save(); ctx.translate(0, base * 2); ctx.scale(1, -1); ctx.globalAlpha = 0.35; ctx.filter = 'blur(6px)'; ctx.drawImage(EQ, 0, 0); ctx.restore();
  // wet street with headlight streaks
  ctx.fillStyle = 'rgba(1,4,10,0.55)'; ctx.fillRect(0, base, W, H - base);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 14; k++) {
    const sp = 500 + hash(k) * 700, y = base + 40 + hash(k + 9) * 300, dir = k % 2 ? 1 : -1;
    const x = dir > 0 ? ((t * sp + hash(k + 3) * 3000) % 3000) - 500 : W + 500 - ((t * sp + hash(k + 3) * 3000) % 3000);
    const g = ctx.createLinearGradient(x - 300 * dir, 0, x, 0); g.addColorStop(0, rgba(P.azure, 0)); g.addColorStop(1, rgba(k % 3 ? P.ice : P.cyan, 0.5));
    ctx.fillStyle = g; ctx.fillRect(Math.min(x, x - 300 * dir), y, 300, 2 + hash(k) * 3);
  }
  ctx.restore();
  glass(ctx, t, 0.55);
  return { x: 960, y: 300, align: 'center', w: 1300 };
}

// ------------------------------------------------------------------ V1 L1: «Zənglərinə dedim mən bəsdir» — incoming call, declined on «bəsdir»
function callDecline(ctx, s) {
  const t = s.t, lt = s.lt, wl = s.w.length - 1, dt = t - s.w[wl].t, declined = dt >= 0;
  bgGrad(ctx, '#010309', '#030b18');
  ctx.save(); ctx.filter = 'blur(20px)'; ctx.globalAlpha = 0.5; ctx.drawImage(SKY_FAR, -900, -150); ctx.restore();
  glass(ctx, t, 0.45);
  const ring = declined ? 0 : 1, px = 1340, py = 560;
  const vib = declined ? 0 : Math.sin(t * 70) * 3 * (Math.sin(t * 5) > 0 ? 1 : 0);
  // ripple rings
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 6; k++) {
    const ph = (lt * 0.7 + k / 6) % 1, a = (1 - ph) * 0.3 * ring;
    ctx.strokeStyle = rgba(P.cyan, a); ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(px - 190 - ph * 420, py - 390 - ph * 420, 380 + ph * 840, 780 + ph * 840, 70 + ph * 200); ctx.stroke();
  }
  ctx.restore();
  const flash = declined ? Math.exp(-dt * 6) : 0;
  phone(ctx, px + vib, py, 0.92, 0.04, (c, sw, sh) => {
    screenBg(c, sw, sh, 1, declined ? '#3a0d1d' : '#0e4ea6', '#030b18');
    statusBar(c, sw, '03:14');
    c.textAlign = 'center'; c.fillStyle = '#eef6ff';
    if (!declined || dt < 0.25) {
      const pul = 1 + 0.06 * Math.sin(t * 6);
      c.fillStyle = 'rgba(220,235,255,0.12)'; c.beginPath(); c.arc(sw / 2, 230, 74 * pul, 0, TAU); c.fill();
      c.fillStyle = 'rgba(220,235,255,0.25)'; c.beginPath(); c.arc(sw / 2, 230, 58, 0, TAU); c.fill();
      c.fillStyle = '#fff'; c.font = '54px InterXL'; c.fillText('S', sw / 2, 249);
      c.font = '62px InterXL'; c.fillText('Sən', sw / 2, 380);
      c.font = '22px InterL'; c.globalAlpha = 0.6 + 0.4 * Math.sin(t * 4); c.fillText('zəng edir…', sw / 2, 420); c.globalAlpha = 1;
      const press = declined ? eOut(dt / 0.25) : 0;
      c.fillStyle = P.red; c.beginPath(); c.arc(sw / 2 - 100, 680, 44 * (1 - 0.2 * press), 0, TAU); c.fill();
      c.fillStyle = '#35d07f'; c.beginPath(); c.arc(sw / 2 + 100, 680, 44, 0, TAU); c.fill();
      c.fillStyle = '#fff'; c.font = '18px InterL'; c.fillText('Rədd et', sw / 2 - 100, 755); c.fillText('Cavab ver', sw / 2 + 100, 755);
    } else {
      c.font = '46px InterXL'; c.fillText('Sən', sw / 2, 340);
      c.font = '24px InterL'; c.fillStyle = '#ffb3c0'; c.fillText('Zəng rədd edildi', sw / 2, 390);
      c.fillStyle = 'rgba(255,255,255,0.5)'; c.font = '18px InterL'; c.fillText('03:14', sw / 2, 425);
    }
    if (flash > 0) { c.fillStyle = `rgba(255,255,255,${flash * 0.6})`; c.fillRect(0, 0, sw, sh); }
  }, { emit: declined ? 0.5 : 1 });
  if (declined) {
    // shock ring + cracks from the decline button
    const bx = px - 92 + 0.04 * 0, by = py + 110;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = rgba(P.red, 0.6 * Math.exp(-dt * 3)); ctx.lineWidth = 3;
    ctx.beginPath(); ctx.arc(bx, by, 40 + dt * 900, 0, TAU); ctx.stroke(); ctx.restore();
    const r = rng(5), cp = eOut(dt / 0.35);
    ctx.save(); ctx.strokeStyle = 'rgba(220,240,255,0.55)'; ctx.lineWidth = 1.3;
    for (let k = 0; k < 9; k++) {
      let x = bx, y = by, a = r() * TAU; ctx.beginPath(); ctx.moveTo(x, y);
      for (let j = 0; j < 6; j++) { a += (r() - 0.5) * 0.8; const L = (30 + r() * 60) * cp; x += Math.cos(a) * L; y += Math.sin(a) * L; ctx.lineTo(x, y); }
      ctx.stroke();
    }
    ctx.restore();
    glow(ctx, bx, by, 500, P.red, 0.25 * Math.exp(-dt * 2.5));
  }
  dust(ctx, t, 12, 90, 900, 150, 1800, 950, P.ice, 0.3);
  return { x: 140, y: 380, align: 'left', w: 820 };
}

// ------------------------------------------------------------------ V1 L5: «Zənglərinə dedim mən bəsdir» — avalanche of missed calls, swiped away
function missedStack(ctx, s) {
  const t = s.t, lt = s.lt, wl = s.w.length - 1, dt = t - s.w[wl].t;
  bgGrad(ctx, '#01040b', '#040f20');
  const sw = dt > 0 ? eIn(dt / 0.5) : 0;
  const count = Math.min(47, Math.floor(12 + lt * 9));
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 30; k++) {
    const z = ((k / 30 + lt * 0.08) % 1), sc = lerp(0.35, 1.25, z), a = smooth(0, 0.2, z) * (1 - smooth(0.85, 1, z));
    const x = 1240 + (hash(k) - 0.5) * 900 * sc + sw * (1400 + hash(k + 4) * 900), y = 540 + (hash(k + 1) - 0.5) * 640 * sc;
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.rotate((hash(k + 2) - 0.5) * 0.25);
    ctx.globalAlpha = a * (1 - sw * 0.6);
    ctx.fillStyle = 'rgba(40,90,170,0.35)'; ctx.beginPath(); ctx.roundRect(-210, -44, 420, 88, 22); ctx.fill();
    ctx.strokeStyle = 'rgba(160,210,255,0.35)'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.fillStyle = P.red; ctx.beginPath(); ctx.arc(-168, 0, 18, 0, TAU); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = '22px Inter'; ctx.textAlign = 'left'; ctx.fillText('Sən', -134, -6);
    ctx.fillStyle = 'rgba(220,235,255,0.75)'; ctx.font = '17px InterL'; ctx.fillText('Buraxılmış zəng', -134, 20);
    ctx.textAlign = 'right'; ctx.fillText(`03:${String(Math.floor(hash(k + 7) * 14)).padStart(2, '0')}`, 190, -6);
    if (sw > 0) { ctx.fillStyle = `rgba(98,214,255,${0.15 * sw})`; ctx.fillRect(-210 - sw * 400, -44, sw * 400, 88); }
    ctx.restore();
  }
  ctx.restore();
  // counter
  ctx.save(); ctx.textAlign = 'right'; ctx.globalAlpha = 1 - sw;
  ctx.fillStyle = P.red; ctx.font = '150px InterXL'; ctx.shadowColor = rgba(P.red, 0.6); ctx.shadowBlur = 40; ctx.fillText(String(count), 1780, 330);
  ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(220,235,255,0.7)'; ctx.font = '20px InterL'; ctx.letterSpacing = '8px'; ctx.fillText('BURAXILMIŞ ZƏNG', 1780, 375); ctx.restore();
  if (dt > 0.35) { ctx.save(); ctx.globalAlpha = smooth(0.35, 0.9, dt) * 0.8; ctx.fillStyle = P.ice; ctx.font = '24px InterL'; ctx.letterSpacing = '10px'; ctx.textAlign = 'center'; ctx.fillText('BİLDİRİŞ YOXDUR', 1300, 560); ctx.restore(); }
  if (dt > 0) glow(ctx, 1300, 540, 1100, P.cyan, 0.3 * Math.exp(-dt * 4));
  dust(ctx, t, 19, 120, 0, 150, W, 950, P.ice, 0.25);
  return { x: 140, y: 380, align: 'left', w: 820 };
}

// ------------------------------------------------------------------ V1 L2: «Minlər içində gəzirəm tənha» — top-down crowd of umbrellas, one lit
function umbrella(ctx, x, y, r, rot, lit, a) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha = a;
  ctx.fillStyle = 'rgba(0,0,0,0.5)'; ctx.beginPath(); ctx.arc(10, 14, r, 0, TAU); ctx.fill();
  const g = ctx.createRadialGradient(-r * 0.3, -r * 0.3, 2, 0, 0, r);
  if (lit) { g.addColorStop(0, '#e9f7ff'); g.addColorStop(0.5, '#62d6ff'); g.addColorStop(1, '#1d63d6'); } else { g.addColorStop(0, '#16314f'); g.addColorStop(1, '#050c18'); }
  ctx.fillStyle = g; ctx.beginPath();
  for (let k = 0; k <= 8; k++) { const an = (k / 8) * TAU, an2 = ((k + 0.5) / 8) * TAU; ctx.lineTo(Math.cos(an) * r, Math.sin(an) * r); ctx.quadraticCurveTo(Math.cos(an2) * r * 0.86, Math.sin(an2) * r * 0.86, Math.cos(((k + 1) / 8) * TAU) * r, Math.sin(((k + 1) / 8) * TAU) * r); }
  ctx.fill();
  ctx.strokeStyle = lit ? 'rgba(255,255,255,0.5)' : 'rgba(120,170,230,0.15)'; ctx.lineWidth = 1;
  for (let k = 0; k < 8; k++) { const an = (k / 8) * TAU; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(an) * r, Math.sin(an) * r); ctx.stroke(); }
  ctx.restore();
}
function crowdUmbrellas(ctx, s) {
  const t = s.t, lt = s.lt;
  ctx.fillStyle = '#02060d'; ctx.fillRect(0, 0, W, H);
  // wet asphalt + crosswalk
  ctx.save(); ctx.globalAlpha = 0.6; ctx.drawImage(WOOD, 0, 0); ctx.restore();
  for (let k = 0; k < 9; k++) { ctx.fillStyle = 'rgba(150,200,255,0.07)'; ctx.fillRect(260 + k * 160, 0, 90, H); }
  // rain splashes
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 70; k++) { const ph = (t * 1.3 + hash(k)) % 1, x = hash(k + 100 + Math.floor(t * 1.3 + hash(k)) * 7) * W, y = hash(k + 300 + Math.floor(t * 1.3 + hash(k)) * 3) * H; ctx.strokeStyle = rgba(P.ice, (1 - ph) * 0.25); ctx.lineWidth = 1; ctx.beginPath(); ctx.ellipse(x, y, ph * 26, ph * 26, 0, 0, TAU); ctx.stroke(); }
  ctx.restore();
  const r = rng(17);
  for (let k = 0; k < 150; k++) {
    const lane = r() < 0.5 ? 1 : -1, sp = (40 + r() * 70) * lane, y = r() * (H + 100) - 50, rr = 34 + r() * 22;
    const x = (((r() * (W + 300) + t * sp) % (W + 300)) + (W + 300)) % (W + 300) - 150;
    if (Math.hypot(x - 960, y - 470) < 150) continue;
    umbrella(ctx, x, y, rr, r() * TAU + t * 0.1 * lane, false, 0.95);
  }
  // the lone lit umbrella
  const lx = 960 + Math.sin(lt * 0.4) * 14, ly = 470 - lt * 6;
  glow(ctx, lx, ly, 520, P.cyan, 0.32 + bass(t) * 0.25);
  umbrella(ctx, lx, ly, 70, lt * 0.15, true, 1);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = rgba(P.cyan, 0.25); ctx.lineWidth = 1.5;
  for (let k = 0; k < 3; k++) { const ph = (lt * 0.5 + k / 3) % 1; ctx.globalAlpha = 1 - ph; ctx.beginPath(); ctx.arc(lx, ly, 90 + ph * 260, 0, TAU); ctx.stroke(); }
  ctx.restore();
  rainFall(ctx, t, 8, 200, 0.12, 40, 0.05, 1400);
  return { x: 960, y: 760, align: 'center', w: 1400, plate: 0.5 };
}

// ------------------------------------------------------------------ V1 L6: «Minlər içində gəzirəm tənha» — perspective plaza of thousands, one in a spotlight
function plaza(ctx, s) {
  const t = s.t, lt = s.lt, hz = 380;
  bgGrad(ctx, '#01040a', '#071730');
  fog(ctx, hz + 40, 140, 0.08, t);
  // ground grid
  ctx.save(); ctx.strokeStyle = 'rgba(98,214,255,0.08)'; ctx.lineWidth = 1;
  for (let k = -30; k <= 30; k++) { ctx.beginPath(); ctx.moveTo(960 + k * 20, hz); ctx.lineTo(960 + k * 260, H); ctx.stroke(); }
  for (let k = 1; k < 22; k++) { const y = hz + Math.pow(k / 22, 2.2) * (H - hz); ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
  ctx.restore();
  const r = rng(29);
  const figs = [];
  for (let k = 0; k < 1300; k++) {
    const z = r(), y = hz + Math.pow(z, 2.2) * (H - hz + 120), sc = 0.08 + Math.pow(z, 2.2) * 1.1;
    const sp = (r() - 0.5) * 140 * sc, x = (((r() * 2600 + t * sp) % 2600) + 2600) % 2600 - 340;
    figs.push([x, y, sc, r()]);
  }
  figs.sort((a, b) => a[1] - b[1]);
  const sx = 960, sy = hz + Math.pow(0.8, 2.2) * (H - hz + 120);
  for (const [x, y, sc, c] of figs) {
    if (Math.abs(x - sx) < 110 && Math.abs(y - sy) < 60) continue;
    ctx.fillStyle = `rgba(${10 + c * 20},${25 + c * 30},${50 + c * 40},${0.9})`;
    ctx.beginPath(); ctx.ellipse(x, y - 34 * sc, 9 * sc, 30 * sc, 0, 0, TAU); ctx.fill();
    ctx.beginPath(); ctx.arc(x, y - 72 * sc, 8 * sc, 0, TAU); ctx.fill();
  }
  // spotlight
  beam(ctx, sx, -50, Math.PI / 2, 0.11, sy + 80, P.ice, 0.35 + bass(t) * 0.15);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = rgba(P.cyan, 0.35); ctx.filter = 'blur(12px)'; ctx.beginPath(); ctx.ellipse(sx, sy, 120, 28, 0, 0, TAU); ctx.fill(); ctx.restore();
  const sc = 0.08 + Math.pow(0.8, 2.2) * 1.1;
  ctx.fillStyle = '#dff4ff'; ctx.shadowColor = P.cyan; ctx.shadowBlur = 30;
  ctx.beginPath(); ctx.ellipse(sx, sy - 34 * sc, 9 * sc, 30 * sc, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.arc(sx, sy - 72 * sc, 8 * sc, 0, TAU); ctx.fill(); ctx.shadowBlur = 0;
  dust(ctx, t, 31, 140, sx - 220, 0, sx + 220, sy, P.ice, 0.4, 1.6);
  return { x: 150, y: 300, align: 'left', w: 760 };
}

// ------------------------------------------------------------------ V1 L3: «Qəmli gəldi eşqimin son fəsli» — moon, bare branch, falling leaves
const MOON = (() => {
  const c = canvas(900, 900), x = c.getContext('2d'), r = rng(2);
  const g = x.createRadialGradient(380, 360, 40, 450, 450, 420); g.addColorStop(0, '#eaf6ff'); g.addColorStop(0.7, '#9cc4ea'); g.addColorStop(1, '#4f7cae');
  x.fillStyle = g; x.beginPath(); x.arc(450, 450, 420, 0, TAU); x.fill();
  x.save(); x.beginPath(); x.arc(450, 450, 420, 0, TAU); x.clip();
  for (let k = 0; k < 90; k++) { const cx = r() * 900, cy = r() * 900, rr = 6 + Math.pow(r(), 3) * 90; x.fillStyle = `rgba(30,60,110,${0.05 + r() * 0.12})`; x.beginPath(); x.arc(cx, cy, rr, 0, TAU); x.fill(); x.strokeStyle = 'rgba(255,255,255,0.08)'; x.beginPath(); x.arc(cx - 2, cy - 2, rr, 0, TAU); x.stroke(); }
  x.filter = 'blur(30px)'; x.fillStyle = 'rgba(20,40,80,0.5)'; x.beginPath(); x.arc(620, 560, 360, 0, TAU); x.fill();
  x.restore(); return c;
})();
function branch(ctx, x, y, ang, len, w, depth, r) {
  if (depth <= 0 || len < 8) return;
  const x2 = x + Math.cos(ang) * len, y2 = y + Math.sin(ang) * len;
  ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo((x + x2) / 2 + (r() - 0.5) * len * 0.3, (y + y2) / 2 + (r() - 0.5) * len * 0.3, x2, y2); ctx.stroke();
  const n = 2 + (r() < 0.4 ? 1 : 0);
  for (let k = 0; k < n; k++) branch(ctx, x2, y2, ang + (r() - 0.5) * 1.3, len * (0.6 + r() * 0.2), w * 0.66, depth - 1, r);
}
const BRANCH = (() => { const c = canvas(), x = c.getContext('2d'); x.strokeStyle = '#010309'; x.lineCap = 'round'; branch(x, W + 40, 120, Math.PI * 0.93, 420, 34, 8, rng(8)); branch(x, W + 40, 360, Math.PI * 1.02, 300, 20, 7, rng(3)); return c; })();
function moonLeaves(ctx, s) {
  const t = s.t, lt = s.lt, wl = s.w.length - 1, gust = smooth(0, 0.6, t - s.w[wl].t);
  bgGrad(ctx, '#02060f', '#08203d');
  glow(ctx, 1240, 440, 1100, P.navy, 0.6);
  ctx.save(); ctx.globalAlpha = 0.95; ctx.drawImage(MOON, 1240 - 330 - lt * 4, 440 - 330, 660, 660); ctx.restore();
  glow(ctx, 1240 - lt * 4, 440, 520, P.ice, 0.18);
  fog(ctx, 900, 200, 0.07, t);
  ctx.save(); ctx.translate(Math.sin(t * 0.7) * 6, 0); ctx.drawImage(BRANCH, 0, 0); ctx.restore();
  leaves(ctx, t, 5, 26 + Math.floor(gust * 30), 300, 1900, 0.9, 1 + gust * 1.6, 22);
  ctx.fillStyle = '#010308'; ctx.beginPath(); ctx.moveTo(0, 990); for (let x = 0; x <= W; x += 60) ctx.lineTo(x, 975 + Math.sin(x * 0.01) * 12); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill();
  dust(ctx, t, 44, 80, 0, 150, W, 950, P.ice, 0.25);
  return { x: 150, y: 420, align: 'left', w: 820 };
}

// ------------------------------------------------------------------ V1 L7: «Qəmli gəldi eşqimin son fəsli» — book of the story turning to its last chapter
function bookChapter(ctx, s) {
  const t = s.t, lt = s.lt;
  bgGrad(ctx, '#010309', '#05101f');
  // window-frame moon shadow
  beam(ctx, 1900, 80, Math.PI * 0.8, 0.28, 1700, P.azure, 0.18);
  ctx.save(); ctx.translate(960, 760); ctx.scale(1, 0.5);
  // book base
  ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.filter = 'blur(20px)'; ctx.fillRect(-720, -300, 1440, 640); ctx.filter = 'none';
  const pg = (side) => { const g = ctx.createLinearGradient(0, 0, 640 * side, 0); g.addColorStop(0, '#5f7da3'); g.addColorStop(0.12, '#c9dcf0'); g.addColorStop(1, '#9fb9d8'); return g; };
  ctx.fillStyle = pg(-1); ctx.fillRect(-660, -280, 660, 560); ctx.fillStyle = pg(1); ctx.fillRect(0, -280, 660, 560);
  ctx.strokeStyle = 'rgba(20,40,70,0.25)'; ctx.lineWidth = 3;
  for (let side = -1; side <= 1; side += 2) for (let k = 0; k < 14; k++) { const y = -220 + k * 34; ctx.beginPath(); ctx.moveTo(side * 60, y); ctx.lineTo(side * (k === 13 ? 300 : 600), y); ctx.stroke(); }
  // pressed leaf on the right page
  ctx.save(); ctx.translate(340, 40); ctx.rotate(0.6); leafPath(ctx, 120); ctx.fillStyle = 'rgba(30,70,130,0.55)'; ctx.fill(); ctx.restore();
  // turning pages
  for (let k = 0; k < 4; k++) {
    const p = clamp((lt - 0.3 - k * 0.7) / 0.9); if (p <= 0 || p >= 1) continue;
    const ang = p * Math.PI, wpx = Math.cos(ang) * 660;
    ctx.fillStyle = `rgba(${180 + 40 * Math.abs(Math.cos(ang))},${200 + 30 * Math.abs(Math.cos(ang))},235,0.95)`;
    ctx.beginPath(); ctx.moveTo(0, -280); ctx.quadraticCurveTo(wpx * 0.6, -280 - Math.sin(ang) * 140, wpx, -280 - Math.sin(ang) * 40); ctx.lineTo(wpx, 280 - Math.sin(ang) * 40); ctx.quadraticCurveTo(wpx * 0.6, 280 - Math.sin(ang) * 140, 0, 280); ctx.closePath(); ctx.fill();
  }
  ctx.restore();
  // window bars shadow across
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(10,20,40,0.6)'; ctx.translate(1100, 560); ctx.rotate(-0.5); ctx.fillRect(-20, -800, 40, 1600); ctx.fillRect(-800, -20, 1600, 40); ctx.restore();
  ctx.save(); ctx.globalAlpha = 0.7; ctx.fillStyle = '#0b2240'; ctx.font = '64px CorLI'; ctx.textAlign = 'center'; ctx.translate(960 - 330, 650); ctx.scale(1, 0.55); ctx.fillText('XII', 0, 0); ctx.restore();
  leaves(ctx, t, 12, 10, 0, W, 0.7, 0.6, 18);
  dust(ctx, t, 60, 160, 700, 100, 1900, 900, P.ice, 0.35);
  return { x: 960, y: 260, align: 'center', w: 1300 };
}

// ================================================================== CHORUS
// C1 «Fincanda soyuyur qəhvə» — v0: top-down cup, steam fading, temperature falling · v1: frost creeping over the cup
function cupTop(ctx, x, y, R, coffee, t, turned = 0) {
  ctx.save(); ctx.translate(x, y);
  ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.filter = 'blur(18px)'; ctx.beginPath(); ctx.arc(26, 30, R * 1.75, 0, TAU); ctx.fill(); ctx.filter = 'none';
  let g = ctx.createRadialGradient(-R * 0.5, -R * 0.5, 10, 0, 0, R * 1.7); g.addColorStop(0, '#dbe9f7'); g.addColorStop(0.7, '#8ea7c4'); g.addColorStop(1, '#3d5677');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R * 1.7, 0, TAU); ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, 0, R * 1.55, 0, TAU); ctx.stroke();
  // handle
  ctx.fillStyle = '#b8cbe0'; ctx.beginPath(); ctx.roundRect(R * 0.9, -R * 0.16, R * 0.7, R * 0.32, R * 0.16); ctx.fill();
  g = ctx.createRadialGradient(-R * 0.3, -R * 0.3, 5, 0, 0, R * 1.05); g.addColorStop(0, '#f4f9ff'); g.addColorStop(1, '#7f98b8');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R * 1.04, 0, TAU); ctx.fill();
  if (turned > 0) { ctx.restore(); return; }
  ctx.fillStyle = '#0b1522'; ctx.beginPath(); ctx.arc(0, 0, R * 0.92, 0, TAU); ctx.fill();
  if (coffee > 0) {
    g = ctx.createRadialGradient(-R * 0.25, -R * 0.25, 5, 0, 0, R * 0.9); g.addColorStop(0, '#2b3f5c'); g.addColorStop(1, '#050a12');
    ctx.globalAlpha = coffee; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R * 0.9, 0, TAU); ctx.fill();
    // crema swirl + bass ripples
    ctx.strokeStyle = 'rgba(160,200,240,0.22)'; ctx.lineWidth = 2;
    for (let k = 0; k < 4; k++) { ctx.beginPath(); for (let j = 0; j <= 60; j++) { const a = j / 60 * TAU * 1.6 + t * 0.3 + k * 1.5, rr = R * (0.15 + j / 60 * 0.6); j ? ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : ctx.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); } ctx.stroke(); }
    const b = bass(t);
    for (let k = 0; k < 3; k++) { const ph = (t * 1.2 + k / 3) % 1; ctx.strokeStyle = `rgba(200,230,255,${(1 - ph) * 0.25 * b})`; ctx.beginPath(); ctx.arc(0, 0, R * 0.9 * ph, 0, TAU); ctx.stroke(); }
    ctx.fillStyle = 'rgba(230,245,255,0.35)'; ctx.beginPath(); ctx.ellipse(-R * 0.35, -R * 0.4, R * 0.22, R * 0.06, -0.7, 0, TAU); ctx.fill();
    ctx.globalAlpha = 1;
  }
  ctx.restore();
}
function steamTop(ctx, x, y, R, t, a) {
  if (a <= 0.01) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.filter = 'blur(16px)';
  for (let k = 0; k < 7; k++) {
    ctx.strokeStyle = rgba(P.ice, a * (0.25 + 0.2 * hash(k))); ctx.lineWidth = 20 + hash(k + 1) * 30; ctx.beginPath();
    for (let j = 0; j <= 40; j++) { const u = j / 40, an = u * 5 + t * (0.5 + hash(k) * 0.5) + k, rr = R * 0.3 + u * R * 2.2; const px = x + Math.cos(an) * rr * 0.6 + u * 80, py = y - u * 360 + Math.sin(an) * rr * 0.3; j ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
    ctx.stroke();
  }
  ctx.restore();
}
function coffeeCold(ctx, s) {
  const t = s.t, lt = s.lt, lp = s.lp;
  ctx.drawImage(WOOD, 0, 0);
  glow(ctx, 640, 520, 900, P.blue, 0.3);
  beam(ctx, -100, -100, 0.75, 0.3, 1500, P.azure, 0.12);
  if (s.alt) {
    // second chorus: side view, frost climbing the cup
    const cx = 640, cy = 640;
    ctx.save(); ctx.translate(cx, cy);
    ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.beginPath(); ctx.ellipse(30, 238, 360, 62, 0, 0, TAU); ctx.fill();
    let g = ctx.createLinearGradient(-320, 0, 320, 0); g.addColorStop(0, '#2a3b55'); g.addColorStop(0.35, '#b6cce6'); g.addColorStop(1, '#0a121e');
    ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, 215, 330, 66, 0, 0, TAU); ctx.fill();
    ctx.lineWidth = 34; ctx.strokeStyle = '#26354b'; ctx.beginPath(); ctx.ellipse(205, 20, 70, 85, 0, -1.4, 1.5); ctx.stroke();
    g = ctx.createLinearGradient(-200, 0, 200, 0); g.addColorStop(0, '#34465f'); g.addColorStop(0.28, '#dbe9f7'); g.addColorStop(0.55, '#7f98b8'); g.addColorStop(1, '#0b121c');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-200, -120); ctx.bezierCurveTo(-200, 60, -150, 190, -90, 205); ctx.lineTo(90, 205); ctx.bezierCurveTo(150, 190, 200, 60, 200, -120); ctx.closePath(); ctx.fill();
    ctx.save(); ctx.clip();
    // frost crystals growing from the bottom
    const fh = lerp(205, -150, eIO(lp)), r = rng(4);
    ctx.strokeStyle = 'rgba(235,248,255,0.7)'; ctx.lineWidth = 1.2;
    for (let k = 0; k < 120; k++) {
      let x = -200 + r() * 400, y = 205; const top = fh + r() * 60; ctx.beginPath(); ctx.moveTo(x, y);
      while (y > top) { const ny = y - 10 - r() * 18; const nx = x + (r() - 0.5) * 22; ctx.lineTo(nx, ny); if (r() < 0.3) { ctx.lineTo(nx + (r() - 0.5) * 30, ny - 10); ctx.moveTo(nx, ny); } x = nx; y = ny; }
      ctx.stroke();
    }
    g = ctx.createLinearGradient(0, 205, 0, fh); g.addColorStop(0, 'rgba(220,240,255,0.35)'); g.addColorStop(1, 'rgba(220,240,255,0)'); ctx.fillStyle = g; ctx.fillRect(-220, fh, 440, 205 - fh + 10);
    ctx.restore();
    ctx.fillStyle = '#d6e6f6'; ctx.beginPath(); ctx.ellipse(0, -120, 200, 44, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#0b1522'; ctx.beginPath(); ctx.ellipse(0, -118, 184, 36, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#0f1c2e'; ctx.beginPath(); ctx.ellipse(0, -110, 176, 30, 0, 0, TAU); ctx.fill();
    ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.filter = 'blur(12px)';
    for (let k = 0; k < 5; k++) { ctx.strokeStyle = rgba(P.ice, 0.18 * (1 - lp)); ctx.lineWidth = 18 + k * 4; ctx.beginPath(); for (let j = 0; j <= 30; j++) { const u = j / 30; const px = cx - 80 + k * 40 + Math.sin(u * 5 + t + k) * 50 * u; const py = cy - 140 - u * 360 * (1 - lp * 0.6); j ? ctx.lineTo(px, py) : ctx.moveTo(px, py); } ctx.stroke(); }
    ctx.restore();
    // snow motes
    dust(ctx, t, 71, 120, 200, 120, 1200, 950, P.white, 0.5, 2.6);
  } else {
    cupTop(ctx, 640, 560, 190, 1, t);
    steamTop(ctx, 640, 560, 190, t, 1 - eIO(lp));
  }
  // temperature gauge
  const temp = Math.round(lerp(s.alt ? 31 : 78, s.alt ? 4 : 31, eIO(lp)));
  ctx.save(); ctx.translate(1580, 760);
  ctx.strokeStyle = 'rgba(160,210,255,0.2)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, 110, Math.PI * 0.75, Math.PI * 2.25); ctx.stroke();
  const fr = (temp - 0) / 90; ctx.strokeStyle = P.cyan; ctx.shadowColor = P.cyan; ctx.shadowBlur = 20; ctx.beginPath(); ctx.arc(0, 0, 110, Math.PI * 0.75, Math.PI * 0.75 + fr * Math.PI * 1.5); ctx.stroke();
  ctx.shadowBlur = 0; ctx.fillStyle = P.ice; ctx.font = '64px InterXL'; ctx.textAlign = 'center'; ctx.fillText(`${temp}°`, 0, 18);
  ctx.font = '15px InterL'; ctx.letterSpacing = '6px'; ctx.globalAlpha = 0.6; ctx.fillText('QƏHVƏ', 4, 60); ctx.restore();
  dust(ctx, t, 72, 90, 900, 120, 1800, 950, P.ice, 0.25);
  return { x: 1100, y: 330, align: 'left', w: 720 };
}

// C2 «Vaxt əriyir şam kimi» — v0: melting candle + dripping clock face · v1: phone clock digits melting
function meltSlices(ctx, src, x0, y0, amount, seed, t) {
  // draw src (canvas) in 4px vertical strips displaced downward — a melting warp
  const sw = src.width, sh = src.height;
  for (let x = 0; x < sw; x += 4) {
    const d = amount * (noise1(x * 0.02, seed) ** 2) * 160 + amount * Math.sin(x * 0.05 + t) * 4;
    ctx.drawImage(src, x, 0, 4, sh, x0 + x, y0 + d * 0.15, 4, sh);
    if (d > 4) ctx.drawImage(src, x, sh * 0.55, 4, sh * 0.45, x0 + x, y0 + sh * 0.55 + d * 0.15, 4, sh * 0.45 + d);
  }
}
const DIGITS = (() => { const c = canvas(900, 300), x = c.getContext('2d'); x.font = '260px InterXL'; x.textAlign = 'center'; x.fillStyle = '#e6f6ff'; x.shadowColor = '#62d6ff'; x.shadowBlur = 30; x.fillText('03:16', 450, 250); return c; })();
const CLOCK = (() => {
  const c = canvas(900, 900), x = c.getContext('2d'); x.translate(450, 450); const R = 400;
  x.strokeStyle = '#9fd8ff'; x.fillStyle = '#cfeaff'; x.lineWidth = 2; x.beginPath(); x.arc(0, 0, R, 0, TAU); x.stroke(); x.beginPath(); x.arc(0, 0, R * 0.93, 0, TAU); x.stroke();
  const rn = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']; x.font = `${R * 0.12}px CorSB`; x.textAlign = 'center';
  for (let k = 0; k < 12; k++) { const a = (k / 12) * TAU - Math.PI / 2; x.fillText(rn[k], Math.cos(a) * R * 0.79, Math.sin(a) * R * 0.79 + R * 0.04); }
  for (let k = 0; k < 60; k++) { const a = (k / 60) * TAU; x.beginPath(); x.moveTo(Math.cos(a) * R * 0.93, Math.sin(a) * R * 0.93); x.lineTo(Math.cos(a) * R * (k % 5 ? 0.9 : 0.86), Math.sin(a) * R * (k % 5 ? 0.9 : 0.86)); x.stroke(); }
  return c;
})();
function candle(ctx, cx, baseY, w, h, melt, t) {
  const fy = baseY - h - 64, fl = 1 + 0.08 * Math.sin(t * 13) + 0.05 * Math.sin(t * 31);
  glow(ctx, cx, fy, 700, P.warm, 0.13 * fl); glow(ctx, cx, fy, 220, P.warm, 0.3 * fl);
  let g = ctx.createLinearGradient(cx - w / 2, 0, cx + w / 2, 0); g.addColorStop(0, '#16273e'); g.addColorStop(0.4, '#c9dcf0'); g.addColorStop(1, '#0d1828');
  ctx.fillStyle = g; ctx.fillRect(cx - w / 2, baseY - h, w, h);
  ctx.fillStyle = '#e4f0fb'; ctx.beginPath(); ctx.ellipse(cx, baseY - h, w / 2, w * 0.12, 0, 0, TAU); ctx.fill();
  const r = rng(11);
  for (let k = 0; k < 7; k++) {
    const dx = cx - w / 2 + 8 + r() * (w - 16), L = 20 + r() * 220 * melt, dw = 10 + r() * 14;
    ctx.fillStyle = k % 2 ? '#dbe9f6' : '#b9cfe6';
    ctx.beginPath(); ctx.moveTo(dx - dw / 2, baseY - h); ctx.lineTo(dx - dw / 2, baseY - h + L); ctx.arc(dx, baseY - h + L, dw / 2, Math.PI, 0, true); ctx.lineTo(dx + dw / 2, baseY - h); ctx.fill();
  }
  ctx.strokeStyle = '#05080d'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(cx, baseY - h); ctx.lineTo(cx + 2, baseY - h - 22); ctx.stroke();
  ctx.save(); ctx.translate(cx, fy); ctx.scale(1, fl); ctx.rotate(Math.sin(t * 2.3) * 0.05); ctx.filter = 'blur(2px)';
  g = ctx.createRadialGradient(0, 30, 2, 0, 10, 60); g.addColorStop(0, '#fffdf2'); g.addColorStop(0.45, '#ffd99a'); g.addColorStop(0.85, '#ff9a4a'); g.addColorStop(1, 'rgba(255,120,40,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, -50); ctx.bezierCurveTo(30, 0, 26, 44, 0, 50); ctx.bezierCurveTo(-26, 44, -30, 0, 0, -50); ctx.fill();
  ctx.restore();
}
function timeMelts(ctx, s) {
  const t = s.t, lt = s.lt, lp = s.lp;
  bgGrad(ctx, '#010308', '#040c19');
  if (s.alt) {
    glow(ctx, 960, 520, 1000, P.blue, 0.35);
    ctx.save(); ctx.globalAlpha = 0.95; meltSlices(ctx, DIGITS, 960 - 450, 400, eIO(lp) * 3.2, 5, t); ctx.restore();
    // drops falling off
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let k = 0; k < 18; k++) { const ph = (lt * 0.8 + hash(k)) % 1; if (lp < 0.25) break; const x = 560 + hash(k + 3) * 800, y = 720 + ph * 320; ctx.fillStyle = rgba(P.ice, (1 - ph) * 0.7); ctx.beginPath(); ctx.ellipse(x, y, 4, 9, 0, 0, TAU); ctx.fill(); }
    ctx.restore();
    candle(ctx, 1640, 940, 70, lerp(300, 160, lp), 0.5 + lp, t);
    ctx.fillStyle = 'rgba(150,200,255,0.15)'; ctx.fillRect(0, 940, W, 2);
    return { x: 960, y: 220, align: 'center', w: 1200 };
  }
  // clock face, lower half melting
  const ck = canvas(900, 900), cx = ck.getContext('2d'); cx.drawImage(CLOCK, 0, 0);
  cx.save(); cx.translate(450, 450); cx.strokeStyle = '#e6f6ff'; cx.lineCap = 'round';
  const sec = Math.floor(t * 107.67 / 60) % 60; cx.lineWidth = 7; cx.beginPath(); cx.moveTo(0, 0); cx.lineTo(Math.cos(-1.2) * 190, Math.sin(-1.2) * 190); cx.stroke();
  cx.lineWidth = 3; const am = (sec / 60) * TAU - Math.PI / 2; cx.beginPath(); cx.moveTo(0, 0); cx.lineTo(Math.cos(am) * 330, Math.sin(am) * 330); cx.stroke(); cx.restore();
  ctx.save(); ctx.globalAlpha = 0.55; meltSlices(ctx, ck, 1260 - 450, 70, 0.6 + eIO(lp) * 2.6, 9, t); ctx.restore();
  glow(ctx, 1260, 520, 500, P.azure, 0.15);
  candle(ctx, 640, 960, 120, lerp(430, 250, eIO(lp)), 0.4 + lp * 0.8, t);
  ctx.fillStyle = 'rgba(150,200,255,0.12)'; ctx.fillRect(0, 960, W, 2);
  // wax smoke at end
  dust(ctx, t, 81, 100, 300, 150, 1000, 900, P.warm, 0.12);
  return { x: 140, y: 300, align: 'left', w: 820 };
}

// C3 «Sən vermisən yol səhvə» — v0: navigation map, wrong turn, rerouting · v1: highway fork, one trail into the dark
function navMap(ctx, s) {
  const t = s.t, lt = s.lt;
  bgGrad(ctx, '#01040a', '#03101f');
  const iYol = s.w.findIndex((w) => w.text.startsWith('yol')), wrong = iYol >= 0 && t >= s.w[iYol].t, dtw = iYol >= 0 ? t - s.w[iYol].t : -1;
  const iEnd = s.w.length - 1, reroute = t >= s.w[iEnd].t;
  if (s.alt) {
    // highway fork seen from above in perspective
    const hz = 300, vx = 960;
    ctx.save();
    const road = (dir, a) => { const pt = (u, off) => { const y = lerp(H + 40, hz, u); const bend = smooth(0.25, 1, u); return [vx + off * (1 - u * 0.85) + dir * bend * 360, y]; };
      ctx.fillStyle = rgba('#0a1a30', a); ctx.beginPath(); for (let j = 0; j <= 30; j++) ctx.lineTo(...pt(j / 30, -170)); for (let j = 30; j >= 0; j--) ctx.lineTo(...pt(j / 30, 170)); ctx.fill();
      for (const off of [-170, 170]) { ctx.strokeStyle = rgba(P.azure, 0.35 * a); ctx.lineWidth = 2; ctx.beginPath(); for (let j = 0; j <= 30; j++) ctx.lineTo(...pt(j / 30, off)); ctx.stroke(); }
      ctx.setLineDash([26, 30]); ctx.lineDashOffset = -t * 300; ctx.strokeStyle = rgba(P.ice, 0.25 * a); ctx.beginPath(); for (let j = 0; j <= 30; j++) ctx.lineTo(...pt(j / 30, 0)); ctx.stroke(); ctx.setLineDash([]); };
    road(-1, 0.55); road(1, 1);
    ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
    for (let k = 0; k < 16; k++) {
      const dir = (k === 7) ? -1 : 1, ph = (lt * 0.35 + hash(k)) % 1, lane = (hash(k + 2) - 0.5) * 120;
      const pt = (u) => { const y = lerp(H + 40, hz, u); const bend = smooth(0.25, 1, u); return [vx + lane * (1 - u) + dir * bend * 360, y]; };
      const col = k === 7 ? P.white : (k % 2 ? P.cyan : P.azure), a = k === 7 ? 0.9 : 0.35;
      ctx.strokeStyle = rgba(col, a * (dir < 0 ? (1 - smooth(0.6, 1, ph)) : 1)); ctx.lineWidth = k === 7 ? 4 : 2.2;
      ctx.beginPath(); for (let j = 0; j <= 20; j++) { const u = ph - 0.25 + j / 20 * 0.25; if (u < 0) continue; const [x, y] = pt(u); ctx.lineTo(x, y); } ctx.stroke();
    }
    ctx.restore();
    fog(ctx, hz + 30, 120, 0.08, t);
    ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.fillRect(0, 0, W, hz - 40);
    ctx.save(); ctx.globalAlpha = 0.7; ctx.font = '18px InterL'; ctx.letterSpacing = '8px'; ctx.fillStyle = P.ice; ctx.textAlign = 'center';
    ctx.fillText('←  BAŞQA YOL', vx - 420, hz + 70); ctx.fillText('EV  →', vx + 420, hz + 70); ctx.restore();
    return { x: 960, y: 230, align: 'center', w: 1300 };
  }
  // tilted city grid map
  const rot = -0.35 + lt * 0.03 + (wrong ? eIO(dtw / 1.2) * 0.5 : 0);
  ctx.save(); ctx.translate(820, 620); ctx.scale(1, 0.55); ctx.rotate(rot);
  ctx.strokeStyle = 'rgba(98,214,255,0.10)'; ctx.lineWidth = 2;
  for (let k = -14; k <= 14; k++) { ctx.beginPath(); ctx.moveTo(k * 110, -1600); ctx.lineTo(k * 110, 1600); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-1600, k * 110); ctx.lineTo(1600, k * 110); ctx.stroke(); }
  const r = rng(6); ctx.fillStyle = 'rgba(30,80,150,0.12)';
  for (let k = 0; k < 120; k++) { const bx = Math.floor(r() * 28 - 14) * 110 + 12, by = Math.floor(r() * 28 - 14) * 110 + 12; ctx.fillRect(bx, by, 86, 86); }
  // planned route (home)
  const route = [[0, 660], [0, 220], [220, 220], [220, -220], [440, -220], [440, -660]];
  const wrongR = [[0, 660], [0, 220], [220, 220], [220, -110], [-330, -110], [-330, -550]];
  const draw = (pts, prog, col, wdt, dash) => {
    let L = 0; const seg = []; for (let k = 1; k < pts.length; k++) { const d = Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]); seg.push(d); L += d; }
    let rem = prog * L; ctx.beginPath(); ctx.moveTo(...pts[0]); let end = pts[0];
    for (let k = 1; k < pts.length && rem > 0; k++) { const f = Math.min(1, rem / seg[k - 1]); end = [lerp(pts[k - 1][0], pts[k][0], f), lerp(pts[k - 1][1], pts[k][1], f)]; ctx.lineTo(...end); rem -= seg[k - 1]; }
    ctx.setLineDash(dash || []); ctx.strokeStyle = col; ctx.lineWidth = wdt; ctx.shadowColor = col; ctx.shadowBlur = 25; ctx.stroke(); ctx.setLineDash([]); ctx.shadowBlur = 0; return end;
  };
  draw(route, 1, rgba(P.cyan, wrong ? 0.25 : 0.55), 14, wrong ? [20, 18] : null);
  const prog = clamp(lt / (s.d * 0.95));
  const car = wrong ? draw(wrongR, prog, rgba(P.white, 0.95), 10) : draw(route, prog * 0.75, rgba(P.white, 0.95), 10);
  ctx.restore();
  // car marker in screen space
  const ca = Math.cos(rot), sa = Math.sin(rot);
  const mx = 820 + (car[0] * ca - car[1] * sa), my = 620 + (car[0] * sa + car[1] * ca) * 0.55;
  glow(ctx, mx, my, 120, P.cyan, 0.6 + beatPulse(t) * 0.3);
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(mx, my, 12, 0, TAU); ctx.fill();
  // banner
  if (reroute || (wrong && dtw > 0.6)) {
    const a = smooth(0, 0.3, reroute ? t - s.w[iEnd].t + 0.3 : dtw - 0.6);
    ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(8,22,44,0.85)'; ctx.beginPath(); ctx.roundRect(1180, 720, 600, 110, 24); ctx.fill();
    ctx.strokeStyle = rgba(P.red, 0.6); ctx.lineWidth = 2; ctx.stroke();
    ctx.fillStyle = P.red; ctx.beginPath(); ctx.arc(1240, 775, 16, 0, TAU); ctx.fill();
    ctx.fillStyle = P.ice; ctx.font = '26px InterL'; ctx.textAlign = 'left'; ctx.fillText('Marşrut yenidən hesablanır' + '...'.slice(0, 1 + Math.floor(t * 3) % 3), 1275, 770);
    ctx.globalAlpha = a * 0.6; ctx.font = '18px InterL'; ctx.fillText('Siz marşrutdan çıxdınız', 1275, 802); ctx.restore();
  }
  return { x: 150, y: 290, align: 'left', w: 900 };
}

// C4 «Qırıldı eşq sap kimi» — v0: a glowing thread snaps on «Qırıldı» · v1: a necklace breaks, beads scatter
function threadSnap(ctx, s) {
  const t = s.t, lt = s.lt, t0 = s.w[0].t, ds = t - t0, snapped = ds >= 0;
  bgGrad(ctx, '#010207', '#030a17');
  const x0 = 260, x1 = 1660, y0 = 640;
  glow(ctx, 960, y0, 900, P.navy, 0.5);
  bokeh(ctx, t, 211, 34, [P.azure, P.cyan, P.ice], 150, 950, 10, 70, 0.22, 10);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 14; k++) { const x = 140 + k * 128, vib = Math.sin(t * (30 + k * 4)) * 3 * treble(t - k * 0.03); ctx.strokeStyle = rgba(P.azure, 0.07 + 0.08 * treble(t - k * 0.03)); ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x, 130); ctx.quadraticCurveTo(x + vib, 540, x, 950); ctx.stroke(); }
  ctx.restore();
  ctx.fillStyle = 'rgba(150,200,255,0.08)'; ctx.fillRect(0, 930, W, 1);
  dust(ctx, t, 212, 120, 0, 130, W, 950, P.ice, 0.3);
  if (s.alt) {
    const N = 46, beadR = 14;
    const pos = (k) => { const u = k / (N - 1); return [lerp(x0 + 120, x1 - 120, u), y0 - 140 + Math.sin(u * Math.PI) * 300]; };
    ctx.save(); ctx.globalCompositeOperation = 'source-over';
    for (let k = 0; k < N; k++) {
      let [x, y] = pos(k);
      if (snapped) {
        const vx = (hash(k) - 0.5) * 600, vy = -200 - hash(k + 5) * 300, d = Math.max(0, ds - Math.abs(k - N / 2) * 0.012);
        x += vx * d; y += vy * d + 0.5 * 2600 * d * d;
        const floor = 900; if (y > floor) { const over = y - floor; y = floor - Math.abs(Math.sin(over * 0.01)) * 60 * Math.exp(-over * 0.002); }
      }
      const g = ctx.createRadialGradient(x - 4, y - 5, 1, x, y, beadR); g.addColorStop(0, '#ffffff'); g.addColorStop(0.4, '#bfe3ff'); g.addColorStop(1, '#2a5a96');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, beadR, 0, TAU); ctx.fill();
      glow(ctx, x, y, 40, P.cyan, 0.15);
    }
    if (!snapped) { ctx.strokeStyle = rgba(P.ice, 0.3); ctx.lineWidth = 1.5; ctx.beginPath(); for (let k = 0; k < N; k++) { const [x, y] = pos(k); k ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); }
    ctx.restore();
    ctx.fillStyle = 'rgba(150,200,255,0.12)'; ctx.fillRect(0, 914, W, 2);
    if (snapped) glow(ctx, 960, y0 + 160, 600, P.ice, 0.5 * Math.exp(-ds * 5));
    return { x: 960, y: 290, align: 'center', w: 1300 };
  }
  // pins
  [[x0, y0], [x1, y0]].forEach(([x, y]) => { glow(ctx, x, y, 120, P.cyan, 0.5); ctx.fillStyle = P.white; ctx.beginPath(); ctx.arc(x, y, 9, 0, TAU); ctx.fill(); });
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  const strand = (pts, a) => { for (const [lw, al, col] of [[14, 0.08, P.azure], [5, 0.25, P.cyan], [1.8, 0.95, P.white]]) { ctx.strokeStyle = rgba(col, al * a); ctx.lineWidth = lw; ctx.beginPath(); pts.forEach(([x, y], k) => (k ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); } };
  if (!snapped) {
    const amp = 6 + bass(t) * 26 + smooth(-0.8, 0, ds) * 14, pts = [];
    for (let k = 0; k <= 100; k++) { const u = k / 100; pts.push([lerp(x0, x1, u), y0 + Math.sin(u * Math.PI) * (40 + amp * Math.sin(t * 38)) ]); }
    strand(pts, 1);
  } else {
    // two halves recoil and hang
    for (const side of [-1, 1]) {
      const ax = side < 0 ? x0 : x1, L = 700, pts = [];
      const swing = Math.exp(-ds * 1.6) * Math.cos(ds * 7) * 0.9 * (1 - Math.exp(-ds * 10));
      for (let k = 0; k <= 60; k++) {
        const u = k / 60, ang = lerp(side < 0 ? 0 : Math.PI, Math.PI / 2, eOut(ds * 1.4) * u) + side * swing * u * -0.6;
        const rr = u * L * (1 - 0.15 * Math.exp(-ds * 6));
        pts.push([ax + Math.cos(ang) * rr, y0 + Math.sin(ang) * rr * eOut(ds * 1.4) + (1 - eOut(ds * 1.4)) * Math.sin(u * Math.PI / 2) * 40]);
      }
      strand(pts, 1 - 0.4 * smooth(0, 3, ds));
    }
    // sparks
    for (let k = 0; k < 70; k++) {
      const a = hash(k) * TAU, sp = 200 + hash(k + 9) * 900, d = ds;
      const x = 960 + Math.cos(a) * sp * d, y = y0 + 40 + Math.sin(a) * sp * d + 900 * d * d;
      const al = Math.max(0, 1 - d * (0.8 + hash(k + 3)));
      if (al <= 0) continue;
      ctx.strokeStyle = rgba(P.ice, al); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - Math.cos(a) * 18, y - Math.sin(a) * 18 - 10 * d); ctx.stroke();
    }
    glow(ctx, 960, y0 + 40, 700, P.ice, 0.6 * Math.exp(-ds * 4));
  }
  ctx.restore();
  // connection HUD
  const bars = snapped ? Math.max(0, 4 - Math.floor(ds * 4)) : 4;
  ctx.save(); ctx.translate(1600, 860);
  for (let k = 0; k < 4; k++) { ctx.fillStyle = k < bars ? P.ice : 'rgba(200,230,255,0.15)'; ctx.fillRect(k * 16, -k * 10, 10, 14 + k * 10); }
  ctx.fillStyle = snapped ? P.red : P.ice; ctx.font = '18px InterL'; ctx.letterSpacing = '6px'; ctx.textAlign = 'right'; ctx.globalAlpha = 0.85;
  ctx.fillText(snapped && ds > 0.8 ? 'BAĞLANTI KƏSİLDİ' : 'BAĞLANTI', -24, 14); ctx.restore();
  return { x: 960, y: 290, align: 'center', w: 1300 };
}

// C5 «Sən məni burax rahat» — v0: a lantern of light released over dark water · v1: a paper boat drifts to the horizon
function water(ctx, t, hz, a = 1) {
  const g = ctx.createLinearGradient(0, hz, 0, H); g.addColorStop(0, '#071a33'); g.addColorStop(1, '#010308');
  ctx.fillStyle = g; ctx.fillRect(0, hz, W, H - hz);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 60; k++) { const y = hz + Math.pow(k / 60, 1.8) * (H - hz), x = ((hash(k) * W + t * 20 * (k % 2 ? 1 : -1)) % W + W) % W; ctx.strokeStyle = rgba(P.azure, 0.08 * a); ctx.lineWidth = 1 + k / 30; ctx.beginPath(); ctx.moveTo(x - 60 - k * 4, y); ctx.lineTo(x + 60 + k * 4, y); ctx.stroke(); }
  ctx.restore();
}
function release(ctx, s) {
  const t = s.t, lt = s.lt, ib = s.w.findIndex((w) => w.text.startsWith('burax')), rel = ib >= 0 ? Math.max(0, t - s.w[ib].t) : 0;
  const hz = 640;
  bgGrad(ctx, '#01040c', '#081c38');
  ctx.save(); ctx.drawImage(MOON, 1500, 110, 220, 220); ctx.restore(); glow(ctx, 1610, 220, 400, P.ice, 0.18);
  dust(ctx, t, 91, 200, 0, 0, W, hz, P.white, 0.35, 1.2);
  water(ctx, t, hz);
  if (s.alt) {
    const p = eIO(clamp(rel / 6)), bx = lerp(760, 1180, p), by = lerp(900, hz + 18, p), sc = lerp(1, 0.18, p);
    // reflection of moon
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.filter = 'blur(8px)'; ctx.fillStyle = rgba(P.ice, 0.25); ctx.fillRect(1590, hz, 40, 380); ctx.restore();
    ctx.save(); ctx.translate(bx, by + Math.sin(t * 2) * 4 * sc); ctx.scale(sc, sc); ctx.rotate(Math.sin(t * 1.6) * 0.05);
    glow(ctx, 0, -40, 300, P.cyan, 0.35);
    ctx.fillStyle = '#dcefff'; ctx.beginPath(); ctx.moveTo(-160, 0); ctx.lineTo(160, 0); ctx.lineTo(110, 50); ctx.lineTo(-110, 50); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#a9c9ea'; ctx.beginPath(); ctx.moveTo(-90, 0); ctx.lineTo(0, -150); ctx.lineTo(90, 0); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#f2f9ff'; ctx.beginPath(); ctx.moveTo(0, -150); ctx.lineTo(0, 0); ctx.lineTo(90, 0); ctx.closePath(); ctx.fill();
    ctx.restore();
    for (let k = 0; k < 4; k++) { const ph = (lt * 0.4 + k / 4) % 1; ctx.strokeStyle = rgba(P.ice, (1 - ph) * 0.25); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.ellipse(bx, by + 30 * sc, (60 + ph * 300) * sc, (12 + ph * 50) * sc, 0, 0, TAU); ctx.stroke(); }
    return { x: 150, y: 300, align: 'left', w: 900 };
  }
  // lantern rising
  const p = eIO(clamp(rel / 5)), lx = lerp(960, 1220, p) + Math.sin(t * 0.8) * 20, ly = lerp(560, 230, p) + Math.sin(t * 1.3) * 8, sc = lerp(1, 0.4, p);
  // reflection
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.filter = 'blur(10px)'; ctx.fillStyle = rgba(P.cyan, 0.25 * (1 - p * 0.5));
  for (let k = 0; k < 14; k++) { const y = hz + 20 + k * 26; ctx.fillRect(lx - (30 + k * 4) * sc + Math.sin(t * 3 + k) * 10, y, (60 + k * 8) * sc, 6); }
  ctx.restore();
  glow(ctx, lx, ly, 520 * sc + 100, P.cyan, 0.35);
  ctx.save(); ctx.translate(lx, ly); ctx.scale(sc, sc);
  const g = ctx.createLinearGradient(0, -110, 0, 110); g.addColorStop(0, '#bfe7ff'); g.addColorStop(0.6, '#f4fbff'); g.addColorStop(1, '#ffffff');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-70, -110); ctx.quadraticCurveTo(-100, 0, -60, 110); ctx.lineTo(60, 110); ctx.quadraticCurveTo(100, 0, 70, -110); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = 'rgba(60,120,200,0.3)'; ctx.lineWidth = 2; for (let k = -1; k <= 1; k++) { ctx.beginPath(); ctx.moveTo(k * 40, -110); ctx.quadraticCurveTo(k * 55, 0, k * 34, 110); ctx.stroke(); }
  ctx.restore();
  // other faint lanterns far away
  for (let k = 0; k < 9; k++) { const x = 200 + hash(k) * 1500, y = 120 + hash(k + 4) * 360 - lt * 10 * hash(k + 1); glow(ctx, x, y, 30, P.cyan, 0.4); ctx.fillStyle = rgba(P.ice, 0.8); ctx.fillRect(x - 3, y - 4, 6, 8); }
  return { x: 150, y: 760, align: 'left', w: 820 };
}

// C6 «Sən dərin-dərin nəfəs al» — v0: breathing circle, condensation · v1: rising to the surface underwater
function breathe(ctx, s) {
  const t = s.t, lt = s.lt, lp = s.lp;
  if (s.alt) {
    bgGrad(ctx, '#04234a', '#010409');
    // caustic rays from surface
    for (let k = 0; k < 9; k++) beam(ctx, 300 + k * 170 + Math.sin(t * 0.5 + k) * 40, -40, Math.PI / 2 + (k - 4) * 0.05, 0.03, 1100, P.cyan, 0.12);
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let k = 0; k < 90; k++) {
      const sp = 80 + hash(k) * 160, x = hash(k + 2) * W + Math.sin(t * 2 + k) * 10, y = H + 50 - ((t * sp + hash(k + 5) * 1400) % 1400), r = 3 + hash(k + 7) * 14;
      ctx.strokeStyle = rgba(P.ice, 0.4); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.stroke();
      ctx.fillStyle = rgba(P.white, 0.4); ctx.beginPath(); ctx.arc(x - r * 0.3, y - r * 0.3, r * 0.25, 0, TAU); ctx.fill();
    }
    ctx.restore();
    // surface shimmer approaches
    const sy = lerp(-40, 190, eIO(lp));
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = rgba(P.ice, 0.35); ctx.lineWidth = 2;
    for (let k = 0; k < 4; k++) { ctx.beginPath(); for (let x = 0; x <= W; x += 20) { const y = sy + k * 10 + Math.sin(x * 0.012 + t * 2 + k) * 8; x ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); }
    ctx.restore();
    glow(ctx, 960, sy, 900, P.cyan, 0.2 + 0.3 * lp);
    return { x: 960, y: 600, align: 'center', w: 1400 };
  }
  bgGrad(ctx, '#010309', '#05122a');
  const cyc = 0.5 - 0.5 * Math.cos(lt * TAU / 3.6), R = 150 + cyc * 160;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 7; k++) { const ph = (lt * 0.28 + k / 7) % 1; ctx.strokeStyle = rgba(P.cyan, (1 - ph) * 0.22); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(960, 560, R + ph * 520, 0, TAU); ctx.stroke(); }
  ctx.restore();
  const g = ctx.createRadialGradient(960, 560, R * 0.2, 960, 560, R); g.addColorStop(0, rgba(P.azure, 0.08)); g.addColorStop(1, rgba(P.cyan, 0.3));
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(960, 560, R, 0, TAU); ctx.fill();
  ctx.strokeStyle = rgba(P.ice, 0.8); ctx.lineWidth = 2; ctx.shadowColor = P.cyan; ctx.shadowBlur = 30; ctx.beginPath(); ctx.arc(960, 560, R, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0;
  // condensation bloom on glass
  ctx.save(); ctx.filter = 'blur(60px)'; ctx.fillStyle = rgba(P.ice, 0.1 + 0.12 * cyc); ctx.beginPath(); ctx.ellipse(960, 560, 520 + cyc * 120, 330 + cyc * 80, 0, 0, TAU); ctx.fill(); ctx.restore();
  glass(ctx, t, 0.35);
  ctx.save(); ctx.globalAlpha = 0.55; ctx.fillStyle = P.ice; ctx.font = '16px InterL'; ctx.letterSpacing = '10px'; ctx.textAlign = 'center';
  ctx.fillText(Math.sin(lt * TAU / 3.6) >= 0 ? 'NƏFƏS AL' : 'NƏFƏS VER', 968, 880); ctx.restore();
  return { x: 960, y: 590, align: 'center', w: 1300 };
}

// C7 «İndi bilirsən: eşqsiz həyat» — v0: heart monitor flatlines on «eşqsiz» · v1: neon heart sign dies
const NEON_WALL = (() => { const c = canvas(), x = c.getContext('2d'), r = rng(12); x.fillStyle = '#03070f'; x.fillRect(0, 0, W, H); for (let y = 0; y < H; y += 46) for (let xx = (y / 46) % 2 ? -60 : 0; xx < W; xx += 120) { x.fillStyle = `rgba(${20 + r() * 12},${34 + r() * 14},${58 + r() * 18},0.9)`; x.fillRect(xx + 3, y + 3, 114, 40); } return c; })();
function heartMonitor(ctx, s) {
  const t = s.t, lt = s.lt, ie = s.w.findIndex((w) => w.text.startsWith('eşqsiz')), te = ie >= 0 ? s.w[ie].t : 1e9, flat = smooth(te - 0.2, te + 0.6, t);
  if (s.alt) {
    ctx.drawImage(NEON_WALL, 0, 0);
    const on = flat < 1 ? (noise1(t * 14, 4) > 0.25 + flat * 0.6 ? 1 : 0.15) : (t - te < 1.2 && noise1(t * 20, 2) > 0.85 ? 0.5 : 0.05);
    const k = on * (1 - flat * 0.7);
    glow(ctx, 960, 560, 800, P.cyan, 0.3 * k);
    ctx.save(); heartPath(ctx, 960, 620, 330); ctx.lineWidth = 16; ctx.lineJoin = 'round';
    ctx.strokeStyle = rgba(P.cyan, 0.25 * k + 0.05); ctx.filter = 'blur(16px)'; ctx.stroke(); ctx.filter = 'none';
    ctx.strokeStyle = k > 0.3 ? '#e9f8ff' : '#1b3350'; ctx.lineWidth = 9; ctx.stroke(); ctx.restore();
    if (t > te && t - te < 0.5) { for (let j = 0; j < 20; j++) { const a = hash(j) * TAU, d = (t - te) * 600 * hash(j + 1); ctx.fillStyle = rgba(P.ice, 1 - (t - te) * 2); ctx.fillRect(960 + 300 + Math.cos(a) * d, 420 + Math.sin(a) * d + 400 * (t - te) ** 2, 3, 3); } }
    return { x: 960, y: 250, align: 'center', w: 1300 };
  }
  bgGrad(ctx, '#010407', '#03111c');
  const mx = 260, my = 380, mw = 1400, mh = 420;
  ctx.fillStyle = '#020a12'; ctx.beginPath(); ctx.roundRect(mx - 30, my - 30, mw + 60, mh + 60, 26); ctx.fill();
  ctx.strokeStyle = 'rgba(98,214,255,0.08)'; ctx.lineWidth = 1;
  for (let x = mx; x <= mx + mw; x += 40) { ctx.beginPath(); ctx.moveTo(x, my); ctx.lineTo(x, my + mh); ctx.stroke(); }
  for (let y = my; y <= my + mh; y += 40) { ctx.beginPath(); ctx.moveTo(mx, y); ctx.lineTo(mx + mw, y); ctx.stroke(); }
  // sweep trace
  const sweep = 2.6, cyc = (t % sweep) / sweep, head = mx + cyc * mw;
  const ecg = (tt) => {
    // beat at each music beat; amplitude dies after «eşqsiz»
    const ph = (tt * 107.67 / 60) % 1, amp = 1 - smooth(te - 0.2, te + 0.6, tt);
    let y = 0;
    if (ph < 0.06) y = -Math.sin(ph / 0.06 * Math.PI) * 18; else if (ph < 0.1) y = 30 * Math.sin((ph - 0.06) / 0.04 * Math.PI); else if (ph < 0.16) y = -170 * Math.sin((ph - 0.1) / 0.06 * Math.PI); else if (ph < 0.21) y = 60 * Math.sin((ph - 0.16) / 0.05 * Math.PI); else if (ph < 0.4) y = -30 * Math.sin((ph - 0.21) / 0.19 * Math.PI);
    return y * amp;
  };
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round';
  for (const [lw, al] of [[10, 0.08], [4, 0.25], [2, 1]]) {
    ctx.beginPath();
    for (let k = 0; k <= 400; k++) {
      const x = mx + (k / 400) * mw; let age = (head - x) / mw; if (age < 0) age += 1; if (age > 0.97) { ctx.stroke(); ctx.beginPath(); continue; }
      const tt = t - age * sweep, y = my + mh * 0.55 + ecg(tt);
      ctx.lineTo(x, y);
    }
    ctx.strokeStyle = rgba(flat > 0.5 ? P.ice : P.cyan, al); ctx.lineWidth = lw; ctx.stroke();
  }
  ctx.restore();
  glow(ctx, head, my + mh * 0.55 + ecg(t), 60, P.white, 0.8);
  const bpm = flat > 0.95 ? '--' : String(Math.round(lerp(72, 30, flat)));
  ctx.save(); ctx.fillStyle = flat > 0.5 ? P.red : P.cyan; ctx.font = '84px InterXL'; ctx.textAlign = 'right'; ctx.fillText(bpm, mx + mw - 20, my + 90);
  ctx.font = '16px InterL'; ctx.letterSpacing = '6px'; ctx.globalAlpha = 0.7; ctx.fillText('NƏBZ', mx + mw - 20, my + 120); ctx.restore();
  if (flat > 0.5) { ctx.save(); ctx.globalAlpha = 0.3 + 0.3 * Math.sin(t * 8); ctx.fillStyle = 'rgba(255,77,106,0.08)'; ctx.fillRect(mx, my, mw, mh); ctx.restore(); }
  return { x: 960, y: 250, align: 'center', w: 1300, below: true };
}

// C8 «Boş fincana dönür dərhal» — v0: empty cup, coffee grounds draw a broken heart · v1: the turned-over cup is lifted (fortune reading)
function groundsHeart(ctx, x, y, R, a, t) {
  const r = rng(33);
  ctx.save(); ctx.translate(x, y); ctx.beginPath(); ctx.arc(0, 0, R * 0.92, 0, TAU); ctx.clip();
  ctx.fillStyle = '#c8d8e8'; ctx.fillRect(-R, -R, 2 * R, 2 * R);
  const g = ctx.createRadialGradient(0, 0, R * 0.2, 0, 0, R * 0.92); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(20,40,70,0.45)'); ctx.fillStyle = g; ctx.fillRect(-R, -R, 2 * R, 2 * R);
  for (let k = 0; k < 2600; k++) {
    const u = r() * TAU, hx = 16 * Math.sin(u) ** 3, hy = -(13 * Math.cos(u) - 5 * Math.cos(2 * u) - 2 * Math.cos(3 * u) - Math.cos(4 * u));
    const sc = R * 0.032, side = hx < 0 ? -1 : 1, crack = Math.abs(hx) < 1.2;
    if (crack && r() < 0.8) continue;
    const jitter = (r() - 0.5) * R * 0.12, sep = side * R * 0.05 * a;
    const px = hx * sc + jitter + sep, py = hy * sc + (r() - 0.5) * R * 0.12;
    ctx.fillStyle = `rgba(10,18,30,${(0.35 + r() * 0.5) * a})`; ctx.fillRect(px, py, 1.5 + r() * 3, 1.5 + r() * 3);
  }
  for (let k = 0; k < 500; k++) { const an = r() * TAU, rr = R * (0.5 + r() * 0.42); ctx.fillStyle = `rgba(10,18,30,${0.3 * a * r()})`; ctx.fillRect(Math.cos(an) * rr, Math.sin(an) * rr, 2, 2); }
  ctx.restore();
}
function emptyCup(ctx, s) {
  const t = s.t, lt = s.lt, ld = s.w[s.w.length - 1].t, lift = s.alt ? eIO(clamp((t - ld) / 1.2)) : 1;
  ctx.drawImage(WOOD, 0, 0);
  const zoom = lerp(1.08, 0.9, eIO(clamp(lt / 8)));
  ctx.save(); ctx.translate(960, 560); ctx.scale(zoom, zoom); ctx.translate(-960, -560);
  glow(ctx, 960, 560, 900, P.blue, 0.3);
  // ring stains on the table
  ctx.strokeStyle = 'rgba(120,170,230,0.12)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(560, 380, 150, 0.4, 5.8); ctx.stroke(); ctx.beginPath(); ctx.arc(1400, 800, 130, 1.4, 6.2); ctx.stroke();
  cupTop(ctx, 960, 560, 210, 0, t, s.alt && lift < 0.5 ? 1 : 0);
  if (!s.alt || lift >= 0.5) groundsHeart(ctx, 960, 560, 210, smooth(0, 1.5, s.alt ? t - ld : lt) * 1, t);
  if (s.alt && lift < 1) {
    // the upturned cup being lifted off the saucer
    ctx.save(); ctx.translate(960 + lift * 380, 560 - lift * 260); ctx.scale(1 + lift * 0.25, 1 + lift * 0.25);
    ctx.globalAlpha = 1 - smooth(0.7, 1, lift);
    const g = ctx.createRadialGradient(-60, -60, 10, 0, 0, 230); g.addColorStop(0, '#f4f9ff'); g.addColorStop(1, '#6a83a6');
    ctx.fillStyle = 'rgba(0,0,0,0.4)'; ctx.filter = 'blur(20px)'; ctx.beginPath(); ctx.arc(30, 40, 220, 0, TAU); ctx.fill(); ctx.filter = 'none';
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, 220, 0, TAU); ctx.fill(); ctx.fillStyle = 'rgba(30,50,80,0.35)'; ctx.beginPath(); ctx.arc(0, 0, 110, 0, TAU); ctx.fill();
    ctx.restore();
  }
  ctx.restore();
  dust(ctx, t, 99, 100, 0, 120, W, 950, P.ice, 0.25);
  beam(ctx, W + 100, -100, Math.PI * 0.72, 0.25, 1600, P.azure, 0.1);
  return { x: 960, y: 790, align: 'center', w: 1500, plate: 0.6 };
}

module.exports = { intro, citySound, eqCity, callDecline, missedStack, crowdUmbrellas, plaza, moonLeaves, bookChapter,
  coffeeCold, timeMelts, navMap, threadSnap, release, breathe, heartMonitor, emptyCup, helpers: { bgGrad, fog, SKY_FAR, SKY_NEAR, WOOD, MOON, cupTop, umbrella, water } };
