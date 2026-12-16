// YouTube thumbnail for «İndi bilirsən» (designed at 1920x1080, exported 1280x720).
const fs = require('fs');
const C = require('./core');
const { W, H, P, rgba, canvas, glow, beam, dust, bokeh, glass, phone, screenBg, statusBar, litProfile } = C;

const c = canvas(), x = c.getContext('2d'), t = 3.2;
const g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#010309'); g.addColorStop(1, '#041633'); x.fillStyle = g; x.fillRect(0, 0, W, H);
bokeh(x, t, 7, 38, [P.azure, P.cyan, P.ice], 80, 1000, 10, 80, 0.3);
glass(x, t, 0.45);
// profile lit by the phone
glow(x, 860, 700, 1100, P.blue, 0.55);
litProfile(x, -40, 190, 0.82, t, 1.25);
phone(x, 860, 800, 0.36, -0.38, (s, sw, sh) => {
  screenBg(s, sw, sh, 1, '#2f86ff', '#0a2f6e'); statusBar(s, sw, '03:16');
  s.fillStyle = 'rgba(255,255,255,0.14)'; for (let k = 0; k < 5; k++) { s.beginPath(); s.roundRect(k % 2 ? 150 : 24, 150 + k * 90, 220, 56, 20); s.fill(); }
  s.fillStyle = '#3b8cff'; s.beginPath(); s.roundRect(150, 640, 226, 60, 22); s.fill(); s.fillStyle = '#fff'; s.font = '26px Inter'; s.textAlign = 'right'; s.fillText('İndi bilirsən', 356, 680);
}, { emit: 1.2 });
beam(x, 860, 800, -2.6, 0.35, 900, P.cyan, 0.22);
dust(x, t, 3, 220, 500, 100, 1900, 1000, P.ice, 0.5, 2);
// darken right side for type
const sh = x.createLinearGradient(980, 0, W, 0); sh.addColorStop(0, 'rgba(1,3,9,0)'); sh.addColorStop(0.35, 'rgba(1,3,9,0.55)'); sh.addColorStop(1, 'rgba(1,3,9,0.7)'); x.fillStyle = sh; x.fillRect(980, 0, W - 980, H);

// typography
const X = 1820;
x.textAlign = 'right';
// artist name — big and bold
x.font = '128px OswM'; x.letterSpacing = '10px';
x.shadowColor = rgba(P.azure, 0.95); x.shadowBlur = 46; x.fillStyle = P.white; x.fillText('İLGARA', X, 330);
x.fillText('KAZIMOVA', X, 470);
x.shadowBlur = 0; x.fillText('İLGARA', X, 330); x.fillText('KAZIMOVA', X, 470);
// cyan rule
x.fillStyle = P.cyan; x.shadowColor = P.cyan; x.shadowBlur = 20; x.fillRect(X - 520, 520, 520, 5); x.shadowBlur = 0;
// song title
x.letterSpacing = '0px'; x.font = '196px CorLI';
x.shadowColor = rgba(P.cyan, 0.9); x.shadowBlur = 50; x.fillStyle = '#e6f6ff'; x.fillText('İndi bilirsən', X + 10, 740);
x.shadowBlur = 0; x.fillText('İndi bilirsən', X + 10, 740);
// tag
x.font = '30px Inter'; x.letterSpacing = '12px'; x.textAlign = 'center';
const tw = 340, tx = X - tw / 2;
x.fillStyle = 'rgba(98,214,255,0.14)'; x.beginPath(); x.roundRect(X - tw, 815, tw, 66, 33); x.fill();
x.strokeStyle = P.cyan; x.lineWidth = 2.5; x.stroke();
x.fillStyle = P.ice; x.fillText('LYRIC VIDEO', tx + 6, 859);

// vignette
const v = x.createRadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 1.05); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.6)'); x.fillStyle = v; x.fillRect(0, 0, W, H);

const o = canvas(1280, 720), ox = o.getContext('2d'); ox.drawImage(c, 0, 0, 1280, 720);
fs.writeFileSync(process.argv[2], o.toBuffer('image/jpeg', 94));
