// Scenes: hook (chat), instrumental bridge (screen-lit face, gallery), verse II, final hook + outro.
const C = require('./core');
const { W, H, TAU, P, clamp, lerp, smooth, eOut, eIn, eIO, eBack, rng, hash, noise1, rgba, beatPulse, bass, treble, loud, canvas,
  glow, beam, dust, bokeh, rainFall, glass, phone, screenBg, statusBar, litProfile, leaves, heartPath, leafPath } = C;
const S1 = require('./scenes1');
const { bgGrad, fog, SKY_FAR, SKY_NEAR, MOON } = S1.helpers;

// typed text = letters of the line revealed by sung time (never ahead of the voice)
function typed(s) {
  let out = '';
  s.w.forEach((w, i) => { const n = w.text.length, d = Math.max(0.2, Math.min(0.9, (w.e - w.t) * 0.8)); const k = Math.floor(clamp((s.t - w.t) / d) * n + (s.t >= w.t ? 1 : 0)); out += (i ? (s.t >= w.t ? ' ' : '') : '') + w.text.slice(0, Math.min(n, k)); });
  return out;
}
function chatScreen(s, opts) {
  return (ctx, sw, sh) => {
    screenBg(ctx, sw, sh, 1, '#0a2350', '#020815');
    statusBar(ctx, sw, opts.time || '03:15');
    ctx.fillStyle = 'rgba(255,255,255,0.06)'; ctx.fillRect(0, 60, sw, 90);
    ctx.fillStyle = 'rgba(220,235,255,0.25)'; ctx.beginPath(); ctx.arc(64, 105, 28, 0, TAU); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = '24px InterXL'; ctx.textAlign = 'center'; ctx.fillText('S', 64, 114);
    ctx.textAlign = 'left'; ctx.font = '24px Inter'; ctx.fillText('Sən', 108, 100); ctx.font = '15px InterL'; ctx.fillStyle = 'rgba(220,235,255,0.6)';
    ctx.fillText(opts.typingOther ? 'yazır…' : 'son dəfə 02:58 onlayn', 108, 124);
    // older blurred messages (no readable text)
    const r = rng(4); let y = 200 - (opts.scroll || 0);
    for (let k = 0; k < 8; k++) {
      const mine = r() < 0.5, w = 120 + r() * 160, h = 44 + (r() < 0.3 ? 30 : 0);
      ctx.fillStyle = mine ? 'rgba(59,140,255,0.45)' : 'rgba(255,255,255,0.12)';
      ctx.beginPath(); ctx.roundRect(mine ? sw - 24 - w : 24, y, w, h, 18); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,0.18)'; for (let j = 0; j < (h > 50 ? 2 : 1); j++) ctx.fillRect((mine ? sw - 24 - w : 24) + 16, y + 18 + j * 26, w * (0.5 + r() * 0.35), 7);
      y += h + 14;
    }
    // the new message
    const msg = opts.msg;
    if (opts.sent) {
      const p = eBack(clamp(opts.sentAge / 0.4));
      ctx.save(); ctx.translate(sw - 24, sh - 210); ctx.scale(p, p);
      ctx.font = '26px Inter'; const tw = ctx.measureText(msg).width + 40;
      ctx.fillStyle = '#3b8cff'; ctx.beginPath(); ctx.roundRect(-tw, -30, tw, 60, 22); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.textAlign = 'right'; ctx.fillText(msg, -20, 10);
      ctx.font = '14px InterL'; ctx.fillStyle = opts.seen ? '#9fe6ff' : 'rgba(220,235,255,0.7)'; ctx.fillText(opts.seen ? 'Görüldü 03:16' : (opts.sentAge > 0.6 ? 'Çatdırıldı ✓✓' : 'Göndərilir…'), -4, 52);
      ctx.restore();
    }
    if (opts.typingOther) {
      ctx.fillStyle = 'rgba(255,255,255,0.12)'; ctx.beginPath(); ctx.roundRect(24, sh - 150, 96, 48, 22); ctx.fill();
      for (let k = 0; k < 3; k++) { ctx.fillStyle = `rgba(255,255,255,${0.35 + 0.5 * Math.max(0, Math.sin(s.t * 6 - k * 0.8))})`; ctx.beginPath(); ctx.arc(50 + k * 22, sh - 126, 6, 0, TAU); ctx.fill(); }
    }
    // input field
    ctx.fillStyle = 'rgba(255,255,255,0.08)'; ctx.beginPath(); ctx.roundRect(20, sh - 84, sw - 40, 56, 28); ctx.fill();
    ctx.font = '22px InterL'; ctx.textAlign = 'left';
    const inp = opts.input || '';
    if (inp) { ctx.fillStyle = '#fff'; ctx.fillText(inp, 44, sh - 48); } else { ctx.fillStyle = 'rgba(220,235,255,0.35)'; ctx.fillText('Mesaj', 44, sh - 48); }
    if (Math.floor(s.t * 2.2) % 2 === 0 && !opts.sent) { ctx.font = '22px InterL'; const cx = 44 + ctx.measureText(inp).width + 2; ctx.fillStyle = P.cyan; ctx.fillRect(cx, sh - 70, 2, 28); }
  };
}

// ------------------------------------------------------------------ HOOK 1 — typed into the phone in sync with the voice, then sent
function hookType(ctx, s) {
  const t = s.t, lt = s.lt, endT = s.line.end, sent = t >= endT, inp = sent ? '' : typed(s);
  bgGrad(ctx, '#010309', '#03091a');
  glass(ctx, t, 0.4);
  litProfile(ctx, -360, 80, 0.95, t, 0.8 + 0.3 * loud(t));
  phone(ctx, 1350, 560, 1.0, -0.03, chatScreen(s, { msg: 'İndi bilirsən', input: inp, sent, sentAge: t - endT }));
  dust(ctx, t, 101, 120, 700, 120, 1800, 950, P.ice, 0.35);
  if (sent) glow(ctx, 1350, 380, 500, P.cyan, 0.4 * Math.exp(-(t - endT) * 3));
  return { x: 140, y: 470, align: 'left', w: 820, allBig: true };
}
// HOOK 2 — floating in the void of unanswered messages; the other side starts typing, then stops
function hookVoid(ctx, s) {
  const t = s.t, lt = s.lt;
  bgGrad(ctx, '#010207', '#020a18');
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 40; k++) {
    const z = ((hash(k) + lt * 0.07) % 1), sc = lerp(0.2, 1.6, z * z), a = smooth(0, 0.3, z) * (1 - smooth(0.8, 1, z));
    const x = 960 + (hash(k + 1) - 0.5) * 2400 * sc, y = 540 + (hash(k + 2) - 0.5) * 1300 * sc;
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.globalAlpha = a * 0.8;
    ctx.fillStyle = 'rgba(59,140,255,0.35)'; ctx.beginPath(); ctx.roundRect(-110, -26, 220, 52, 20); ctx.fill();
    ctx.fillStyle = '#e8f4ff'; ctx.font = '22px Inter'; ctx.textAlign = 'center'; ctx.fillText('İndi bilirsən', 0, 8);
    ctx.font = '12px InterL'; ctx.fillStyle = 'rgba(220,235,255,0.6)'; ctx.fillText('Çatdırıldı ✓✓', 60, 44);
    ctx.restore();
  }
  ctx.restore();
  // typing indicator that appears and dies
  const ta = smooth(0.8, 1.2, lt) * (1 - smooth(2.6, 3.0, lt));
  if (ta > 0) {
    ctx.save(); ctx.globalAlpha = ta; ctx.fillStyle = 'rgba(255,255,255,0.12)'; ctx.beginPath(); ctx.roundRect(860, 820, 200, 76, 36); ctx.fill();
    for (let k = 0; k < 3; k++) { ctx.fillStyle = `rgba(255,255,255,${0.35 + 0.5 * Math.max(0, Math.sin(t * 6 - k * 0.8))})`; ctx.beginPath(); ctx.arc(915 + k * 45, 858, 10, 0, TAU); ctx.fill(); }
    ctx.font = '16px InterL'; ctx.letterSpacing = '6px'; ctx.textAlign = 'center'; ctx.fillStyle = P.ice; ctx.globalAlpha = ta * 0.6; ctx.fillText('SƏN YAZIR…', 960, 940); ctx.restore();
  }
  glow(ctx, 960, 540, 800, P.blue, 0.25 + bass(t) * 0.2);
  return { x: 960, y: 560, align: 'center', w: 1500, allBig: true, ghost: true };
}
// HOOK 3 — «Görüldü»: the message is seen, no answer; text huge in rain
function hookSeen(ctx, s) {
  const t = s.t, lt = s.lt;
  bgGrad(ctx, '#010308', '#06152b');
  ctx.save(); ctx.filter = 'blur(12px)'; ctx.globalAlpha = 0.6; ctx.drawImage(SKY_FAR, -700 - lt * 20, -150); ctx.restore();
  rainFall(ctx, t, 21, 420, 0.22, 80, 0.08, 2200);
  phone(ctx, 1560, 640, 0.62, 0.12, chatScreen(s, { msg: 'İndi bilirsən', sent: true, sentAge: 5, seen: lt > 0.6 }), { emit: 0.7 });
  glass(ctx, t, 0.6);
  return { x: 120, y: 560, align: 'left', w: 1250, allBig: true };
}

const TILES = [0, 1, 2, 3, 4, 5].map((k) => {
  const cw = 300, c = canvas(cw, cw), x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, cw, cw); g.addColorStop(0, `rgba(${30 + hash(k) * 40},${70 + hash(k + 1) * 60},${130 + hash(k + 2) * 80},0.8)`); g.addColorStop(1, 'rgba(5,15,35,0.9)');
  x.fillStyle = g; x.fillRect(0, 0, cw, cw); x.filter = 'blur(6px)'; x.fillStyle = 'rgba(5,10,20,0.7)';
  for (const dx of [0.36 + hash(k + 5) * 0.06, 0.62]) { x.beginPath(); x.arc(cw * dx, cw * 0.45, cw * 0.09, 0, TAU); x.fill(); x.beginPath(); x.ellipse(cw * dx, cw * 0.85, cw * 0.15, cw * 0.28, 0, 0, TAU); x.fill(); }
  return c;
});
// ------------------------------------------------------------------ BRIDGE (instrumental, ~105 → 127): face lit by the screen, scrolling memories, deleting
function bridge(ctx, s) {
  const t = s.t, lt = s.lt;
  ctx.fillStyle = P.black; ctx.fillRect(0, 0, W, H);
  const A = 1 - smooth(6.5, 7.5, lt), B = smooth(6.5, 7.5, lt) * (1 - smooth(14.5, 15.5, lt)), Cc = smooth(14.5, 15.5, lt);
  if (A > 0) {
    // hero: profile lit by the phone in the dark, screen light flickers as she scrolls
    ctx.save(); ctx.globalAlpha = A;
    const fl = 0.75 + 0.25 * noise1(t * 3, 7) + 0.2 * beatPulse(t, 5);
    const push = 1 + lt * 0.012;
    ctx.translate(700, 540); ctx.scale(push, push); ctx.translate(-700, -540);
    glow(ctx, 1250, 640, 1000, P.blue, 0.38 * fl);
    litProfile(ctx, 180, 120, 0.86, t, fl);
    phone(ctx, 1240, 700, 0.5, -0.5, (c, sw, sh) => { screenBg(c, sw, sh, 1, '#2a7bff', '#082a66'); for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(255,255,255,0.12)'; c.fillRect(20 + (k % 3) * 125, 120 + Math.floor(k / 3) * 125 - (t * 60) % 125, 115, 115); } }, { emit: 0.8 });
    dust(ctx, t, 120, 200, 600, 200, 1600, 950, P.ice, 0.45);
    ctx.restore();
  }
  if (B > 0) {
    // inside the screen: gallery of memories, one opened, then deleted into pixels
    ctx.save(); ctx.globalAlpha = B;
    bgGrad(ctx, '#020814', '#041431');
    const lb = lt - 6.5, scroll = lb * 140, sel = smooth(2.5, 3.3, lb), del = clamp((lb - 5.4) / 1.8);
    const cols = 6, cw = 300, gap = 16, ox = (W - (cols * cw + (cols - 1) * gap)) / 2;
    for (let k = 0; k < 48; k++) {
      const cx = ox + (k % cols) * (cw + gap), cy = 160 + Math.floor(k / cols) * (cw + gap) - scroll % ((cw + gap) * 2) - (cw + gap);
      if (cy > H || cy < -cw) continue;
      ctx.save(); ctx.globalAlpha = B * (1 - sel * 0.8);
      ctx.drawImage(TILES[k % TILES.length], cx, cy, cw, cw);
      ctx.restore();
    }
    if (sel > 0) {
      const big = lerp(300, 820, eIO(sel)), cx = 960, cy = 540;
      const r = rng(9);
      ctx.save(); ctx.globalAlpha = B;
      if (del <= 0) {
        const g = ctx.createLinearGradient(cx - big / 2, cy - big / 2, cx + big / 2, cy + big / 2); g.addColorStop(0, '#3f7fc8'); g.addColorStop(1, '#061733');
        ctx.fillStyle = g; ctx.fillRect(cx - big / 2, cy - big / 2, big, big);
        ctx.filter = 'blur(10px)'; ctx.fillStyle = 'rgba(3,8,18,0.85)';
        for (const dx of [-0.13, 0.13]) { ctx.beginPath(); ctx.arc(cx + big * dx, cy - big * 0.05, big * 0.09, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(cx + big * dx, cy + big * 0.33, big * 0.15, big * 0.27, 0, 0, TAU); ctx.fill(); }
        ctx.filter = 'none';
        glow(ctx, cx, cy - big * 0.3, big * 0.6, P.ice, 0.18);
        if (lb > 4.2) {
          const a = smooth(4.2, 4.6, lb); ctx.globalAlpha = B * a; ctx.fillStyle = 'rgba(6,16,34,0.92)'; ctx.beginPath(); ctx.roundRect(cx - 260, cy + big / 2 - 190, 520, 150, 26); ctx.fill();
          ctx.fillStyle = P.ice; ctx.font = '26px InterL'; ctx.textAlign = 'center'; ctx.fillText('Bu şəkil silinsin?', cx, cy + big / 2 - 140);
          ctx.fillStyle = P.red; ctx.font = '26px Inter'; ctx.fillText('Sil', cx + 120, cy + big / 2 - 80); ctx.fillStyle = 'rgba(220,235,255,0.6)'; ctx.font = '26px InterL'; ctx.fillText('Ləğv et', cx - 120, cy + big / 2 - 80);
          if (lb > 5.1) { ctx.fillStyle = rgba(P.white, 0.25 * Math.exp(-(lb - 5.1) * 8)); ctx.beginPath(); ctx.arc(cx + 120, cy + big / 2 - 88, 50, 0, TAU); ctx.fill(); }
        }
      } else {
        // disintegrate into pixels drifting upward
        ctx.globalCompositeOperation = 'lighter';
        for (let k = 0; k < 2200; k++) {
          const px = cx - big / 2 + r() * big, py = cy - big / 2 + r() * big, d = clamp(del * 1.4 - (px - (cx - big / 2)) / big * 0.5);
          const x = px + (r() - 0.5) * 300 * d + d * 120, y = py - d * (200 + r() * 600);
          ctx.fillStyle = rgba(r() < 0.5 ? P.cyan : P.azure, (1 - d) * 0.8); ctx.fillRect(x, y, 4, 4);
        }
      }
      ctx.restore();
    }
    ctx.restore();
  }
  if (Cc > 0) {
    // pixels become rain; camera tilts up to the night window
    ctx.save(); ctx.globalAlpha = Cc;
    const lc = lt - 14.5, tilt = eIO(clamp(lc / 6));
    bgGrad(ctx, '#01040b', '#071a35');
    ctx.save(); ctx.translate(0, lerp(-500, 0, tilt)); ctx.filter = 'blur(3px)'; ctx.drawImage(SKY_FAR, -400 - lc * 10, 100); ctx.filter = 'none'; ctx.drawImage(SKY_NEAR, -300 - lc * 18, 200); ctx.restore();
    rainFall(ctx, t, 30, 360, 0.2, 70, 0.1, 1800);
    glass(ctx, t, 0.9);
    // heart strings: vibrating lines (setting up «ürək telim») that pulse with the music
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let k = 0; k < 6; k++) { const y = 300 + k * 90; ctx.strokeStyle = rgba(P.cyan, 0.15 + 0.2 * treble(t - k * 0.05)); ctx.lineWidth = 1.5; ctx.beginPath(); for (let x = 0; x <= W; x += 16) { const u = x / W; ctx.lineTo(x, y + Math.sin(u * Math.PI) * Math.sin(t * (20 + k * 3) + u * 3) * (4 + 30 * loud(t) * smooth(0, 3, lc))); } ctx.stroke(); }
    ctx.restore();
    ctx.restore();
  }
  return null;
}

// ------------------------------------------------------------------ V2 L19 «Məni eşq xumarı etmiş dəli» — hypnotic, dizzy light tunnel, double vision
function tunnel(ctx, s) {
  const t = s.t, lt = s.lt;
  bgGrad(ctx, '#010207', '#040c1d');
  const cx = 960 + Math.sin(t * 0.7) * 60, cy = 540 + Math.cos(t * 0.53) * 40;
  for (let pass = 0; pass < 2; pass++) {
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(pass ? 14 : -14, 0);
    for (let k = 0; k < 26; k++) {
      const z = ((k / 26 + lt * 0.16) % 1), sc = Math.pow(z, 2.2) * 2.4, a = smooth(0, 0.2, z) * (1 - smooth(0.85, 1, z));
      ctx.save(); ctx.translate(cx, cy); ctx.rotate(z * 2.4 + t * 0.2); ctx.scale(sc, sc);
      ctx.strokeStyle = rgba(pass ? P.cyan : P.blue, a * 0.55); ctx.lineWidth = 3 / Math.max(sc, 0.2);
      heartPath(ctx, 0, 60, 300); ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
  }
  // swirling particles
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 220; k++) { const a = hash(k) * TAU + t * (0.3 + hash(k + 1) * 0.6), rr = 80 + ((hash(k + 2) * 900 + lt * 160) % 900); ctx.fillStyle = rgba(P.ice, 0.5 * (rr / 900)); ctx.fillRect(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr * 0.7, 2.5, 2.5); }
  ctx.restore();
  glow(ctx, cx, cy, 500, P.azure, 0.3 + bass(t) * 0.3);
  return { x: 960, y: 560, align: 'center', w: 1400, ghost: true, wobble: true, plate: 0.55 };
}

// V2 L20 «İndi ömrüm olub çox fərqli» — a life line that branches into a different path on «fərqli»
function lifeLine(ctx, s) {
  const t = s.t, lt = s.lt, ifq = s.w.length - 1, tb = s.w[ifq].t, br = clamp((t - tb + 0.3) / 2.2);
  bgGrad(ctx, '#010309', '#05112a');
  // constellation dots
  const r = rng(51);
  for (let k = 0; k < 260; k++) { const x = r() * W, y = r() * H; ctx.fillStyle = rgba(P.ice, 0.1 + 0.5 * r() * (0.6 + 0.4 * Math.sin(t + k))); ctx.fillRect(x, y, 1.6, 1.6); }
  const y0 = 640, xs = 80, prog = clamp(lt / (tb - s.t0 + 0.3));
  const xh = lerp(xs, 1000, eIO(prog));
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  const stroke = (f, col, a, wd, dash) => { ctx.setLineDash(dash || []); for (const [lw, al] of [[wd * 5, 0.08], [wd * 2, 0.25], [wd, 1]]) { ctx.strokeStyle = rgba(col, al * a); ctx.lineWidth = lw; ctx.beginPath(); f(); ctx.stroke(); } ctx.setLineDash([]); };
  stroke(() => { ctx.moveTo(xs, y0); ctx.lineTo(xh, y0); }, P.cyan, 1, 3);
  // year ticks
  for (let x = xs + 60; x < xh; x += 120) { ctx.fillStyle = rgba(P.ice, 0.6); ctx.beginPath(); ctx.arc(x, y0, 5, 0, TAU); ctx.fill(); }
  if (br > 0) {
    const p = eIO(br);
    // old path: continues straight, dashed and fading
    stroke(() => { ctx.moveTo(1000, y0); ctx.lineTo(lerp(1000, 1850, p), y0); }, P.azure, 0.35 * (1 - p * 0.5), 2, [10, 14]);
    // new path: bends away, bright
    stroke(() => { ctx.moveTo(1000, y0); ctx.bezierCurveTo(1000 + 200 * p, y0, 1000 + 300 * p, lerp(y0, 330, p), lerp(1000, 1840, p), lerp(y0, 300, p)); }, P.white, 1, 3.5);
    glow(ctx, 1000, y0, 200, P.ice, 0.6 * Math.exp(-(t - tb) * 2) + 0.2);
  }
  glow(ctx, xh, y0, 90, P.white, 0.6);
  ctx.restore();
  return { x: 140, y: 300, align: 'left', w: 900 };
}

// V2 L21 «Minlər içində gəzirəm tənha» — a façade of a thousand screen-lit windows; one is hers
function windows(ctx, s) {
  const t = s.t, lt = s.lt;
  ctx.fillStyle = '#01030a'; ctx.fillRect(0, 0, W, H);
  const zoom = lerp(2.2, 1.0, eIO(clamp(lt / 4.2))), cx = 960, cy = 520;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy);
  const cols = 40, rows = 24, ww = 40, wh = 32, gx = 58, gy = 48, ox = cx - (cols * gx) / 2, oy = cy - (rows * gy) / 2;
  ctx.fillStyle = '#030a16'; ctx.fillRect(ox - 40, oy - 40, cols * gx + 80, rows * gy + 80);
  const hc = 20, hr = 12;
  for (let r0 = 0; r0 < rows; r0++) for (let c0 = 0; c0 < cols; c0++) {
    const x = ox + c0 * gx, y = oy + r0 * gy, k = r0 * cols + c0;
    if (r0 === hr && c0 === hc) continue;
    const on = hash(k) < 0.72, fl = on ? 0.35 + 0.25 * noise1(t * (0.5 + hash(k + 1) * 3) + k, 9) : 0.03;
    ctx.fillStyle = on ? `rgba(${40 + hash(k + 2) * 40},${100 + hash(k + 3) * 80},${200 + hash(k + 4) * 55},${fl})` : 'rgba(30,50,80,0.08)';
    ctx.fillRect(x, y, ww, wh);
  }
  // her window: brighter, silhouette at the glass
  const x = ox + hc * gx, y = oy + hr * gy;
  glow(ctx, x + ww / 2, y + wh / 2, 160, P.cyan, 0.4 + bass(t) * 0.2);
  ctx.fillStyle = '#bfeaff'; ctx.fillRect(x, y, ww, wh);
  ctx.fillStyle = '#04101e'; ctx.beginPath(); ctx.arc(x + ww * 0.55, y + wh * 0.42, 5, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(x + ww * 0.55, y + wh, 8, 12, 0, 0, TAU); ctx.fill();
  ctx.restore();
  rainFall(ctx, t, 41, 260, 0.14, 60, 0.06, 1600);
  return { x: 960, y: 790, align: 'center', w: 1500, plate: 0.65 };
}

// V2 L22 «Qəmli gəldi eşqimin son fəsli» — the last reel: projector beam, flickering leaf film, burn-out on «fəsli»
function projector(ctx, s) {
  const t = s.t, lt = s.lt, wl = s.w.length - 1, tb = s.w[wl].t, burn = clamp((t - tb) / 1.6);
  bgGrad(ctx, '#010207', '#020814');
  const fl = 0.85 + 0.15 * noise1(t * 24, 3);
  beam(ctx, 1980, 980, Math.PI * 1.12, 0.2, 1500, P.ice, 0.22 * fl);
  // screen with leaf footage
  const sx = 260, sy = 180, sw = 1000, sh = 560;
  ctx.save(); ctx.beginPath(); ctx.rect(sx, sy, sw, sh); ctx.clip();
  const g = ctx.createRadialGradient(sx + sw * 0.6, sy + sh * 0.4, 50, sx + sw / 2, sy + sh / 2, sw * 0.7); g.addColorStop(0, `rgba(140,190,240,${0.55 * fl})`); g.addColorStop(1, 'rgba(20,40,70,0.9)');
  ctx.fillStyle = g; ctx.fillRect(sx, sy, sw, sh);
  ctx.save(); ctx.translate(sx, sy); ctx.scale(sw / W, sh / H); leaves(ctx, t, 77, 26, 0, W, 1, 1.3, 40); ctx.restore();
  // film scratches
  ctx.strokeStyle = 'rgba(255,255,255,0.25)'; ctx.lineWidth = 1; for (let k = 0; k < 3; k++) { const x = sx + hash(Math.floor(t * 12) + k) * sw; ctx.beginPath(); ctx.moveTo(x, sy); ctx.lineTo(x + 3, sy + sh); ctx.stroke(); }
  // burn-out hole
  if (burn > 0) {
    const R = eIn(burn) * 900, bx = sx + sw * 0.55, by = sy + sh * 0.45;
    const bg = ctx.createRadialGradient(bx, by, R * 0.7, bx, by, R + 30); bg.addColorStop(0, 'rgba(255,255,255,1)'); bg.addColorStop(0.85, 'rgba(200,235,255,0.9)'); bg.addColorStop(0.95, 'rgba(40,20,10,0.9)'); bg.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = bg; ctx.beginPath(); ctx.arc(bx, by, R + 30, 0, TAU); ctx.fill();
  }
  ctx.restore();
  ctx.strokeStyle = 'rgba(160,210,255,0.2)'; ctx.lineWidth = 2; ctx.strokeRect(sx, sy, sw, sh);
  // film strip running along the bottom
  ctx.save(); ctx.fillStyle = '#05080e'; ctx.fillRect(0, 820, W, 110);
  const off = (t * 300) % 140;
  for (let x = -off; x < W; x += 140) {
    ctx.fillStyle = 'rgba(120,170,230,0.25)'; ctx.fillRect(x + 20, 846, 100, 58);
    ctx.fillStyle = '#000'; ctx.fillRect(x + 8, 826, 14, 10); ctx.fillRect(x + 8, 914, 14, 10); ctx.fillRect(x + 78, 826, 14, 10); ctx.fillRect(x + 78, 914, 14, 10);
  }
  ctx.restore();
  dust(ctx, t, 133, 240, 900, 300, 1900, 1000, P.ice, 0.5, 1.6);
  if (burn > 0) glow(ctx, 810, 430, 1200, P.white, 0.4 * burn);
  return { x: 1320, y: 330, align: 'left', w: 560 };
}

// ------------------------------------------------------------------ FINAL HOOKS + OUTRO
// H4: the phone on the table again — the chat, seen, unanswered
function finalPhone(ctx, s) {
  const t = s.t, lt = s.lt;
  ctx.fillStyle = P.black; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.filter = 'blur(16px)'; ctx.globalAlpha = 0.6; ctx.drawImage(SKY_FAR, -300, -260); ctx.restore();
  glass(ctx, t, 0.7);
  ctx.fillStyle = 'rgba(1,3,8,0.5)'; ctx.fillRect(0, 0, W, H);
  const pull = lerp(1.25, 1.0, eIO(clamp(lt / 4)));
  ctx.save(); ctx.translate(1280, 600); ctx.scale(pull, pull * 0.5); ctx.rotate(-0.3);
  phone(ctx, 0, 0, 0.72, 0, chatScreen(s, { msg: 'İndi bilirsən', sent: true, sentAge: 5, seen: true, time: '03:17' }), { emit: 0 });
  ctx.restore();
  glow(ctx, 1280, 600, 800, P.blue, 0.3);
  dust(ctx, t, 141, 160, 500, 150, 1900, 950, P.ice, 0.4);
  return { x: 140, y: 420, align: 'left', w: 820, allBig: true };
}
// H5: the screen switches off (CRT collapse) — only her reflection in the black glass
function screenOff(ctx, s) {
  const t = s.t, lt = s.lt, off = clamp((lt - 0.6) / 0.8);
  ctx.fillStyle = P.black; ctx.fillRect(0, 0, W, H);
  const px = 1300, py = 540;
  phone(ctx, px, py, 1.0, 0, (c, sw, sh) => {
    c.fillStyle = '#000'; c.fillRect(0, 0, sw, sh);
    if (off < 1) {
      const hh = sh * (1 - eIn(clamp(off * 1.6))), ww = sw * (1 - eIn(clamp(off * 1.6 - 0.6)));
      c.fillStyle = '#9fd0ff'; c.fillRect((sw - ww) / 2, (sh - hh) / 2, Math.max(2, ww), Math.max(2, hh));
    }
    // faint reflection of the profile
    c.save(); c.globalAlpha = 0.15 * off; c.translate(-80, 90); c.scale(0.55, 0.55); litProfile(c, 0, 0, 1, t, 0.6); c.restore();
  }, { emit: 1 - off });
  glow(ctx, px, py, 300, P.ice, 0.6 * Math.exp(-Math.abs(off - 0.6) * 8));
  dust(ctx, t, 151, 120, 0, 150, W, 950, P.ice, 0.2);
  return { x: 140, y: 560, align: 'left', w: 900, allBig: true };
}
// H6 + outro: alone with the moon; the last words, then the credits
function finale(ctx, s) {
  const t = s.t, lt = s.lt;
  bgGrad(ctx, '#010207', '#04122a');
  ctx.save(); ctx.globalAlpha = 0.9; ctx.drawImage(MOON, 960 - 260, 300 - 260 + lt * 4, 520, 520); ctx.restore();
  glow(ctx, 960, 300, 700, P.ice, 0.15);
  leaves(ctx, t, 161, 14, 0, W, 0.6, 0.5, 18);
  fog(ctx, 900, 220, 0.08, t);
  dust(ctx, t, 162, 200, 0, 120, W, 960, P.ice, 0.4);
  const cr = smooth(198.4, 199.6, t);
  if (cr > 0) {
    ctx.save(); ctx.globalAlpha = cr; ctx.textAlign = 'center'; ctx.fillStyle = P.white; ctx.font = '120px CorLI';
    ctx.shadowColor = rgba(P.azure, 0.8); ctx.shadowBlur = 40; ctx.fillText('İndi bilirsən', W / 2, 700); ctx.shadowBlur = 0;
    ctx.font = '24px InterL'; ctx.letterSpacing = '16px'; ctx.fillStyle = P.ice; ctx.fillText('İLGARA KAZIMOVA', W / 2 + 8, 780);
    ctx.globalAlpha = cr * 0.65; ctx.font = '17px InterL'; ctx.letterSpacing = '8px'; ctx.fillText('SÖZLƏR: CEYHUN MƏMMƏDOV   ·   MUSİQİ: AYTƏN ƏLİYEVA', W / 2 + 4, 830);
    ctx.restore();
  }
  return { x: 960, y: 600, align: 'center', w: 1300, allBig: true, until: 198.3 };
}

module.exports = { hookType, hookVoid, hookSeen, bridge, tunnel, lifeLine, windows, projector, finalPhone, screenOff, finale };
