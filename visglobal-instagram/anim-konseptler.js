// 25 dekabr anım postu üçün 3 konsept. node anim-konseptler.js -> posts/anim-konsept/{A,B,C}.png + muqayise.png
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, 'posts', 'anim-konsept');
fs.mkdirSync(OUT, { recursive: true });
const WORD = 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(__dirname, '..', 'visglobal-logo', 'final', 'VISGLOBAL-loqo', 'SVG', 'visglobal-yazi-ag.svg')).toString('base64');

const BASE = `body{margin:0}*{box-sizing:border-box}
.post{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:#E8ECF3}
.mark{position:absolute;bottom:64px;left:50%;transform:translateX(-50%);height:26px;opacity:.35}
.kick{font-size:21px;font-weight:600;letter-spacing:5px;color:rgba(232,236,243,.55)}`;

// seeded random
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// A: 38 ulduz, uçuş xətti boyunca
function conceptA() {
  const N = 38, pts = [];
  for (let i = 0; i < N; i++) {
    const t = i / (N - 1);
    const x = 90 + t * 900, y = 560 - Math.sin(t * Math.PI) * 170 + (rnd() - .5) * 60;
    const r = 2.4 + rnd() * 2.6;
    pts.push(`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#fff" filter="url(#g)" opacity="${(.7 + rnd() * .3).toFixed(2)}"/>`);
  }
  let bg = ''; for (let i = 0; i < 140; i++) bg += `<circle cx="${(rnd() * 1080).toFixed(0)}" cy="${(rnd() * 900).toFixed(0)}" r="${(rnd() * .9 + .3).toFixed(1)}" fill="#fff" opacity="${(rnd() * .25 + .05).toFixed(2)}"/>`;
  return `<style>${BASE}
  .post{background:linear-gradient(180deg,#050914 0%,#0B1630 55%,#14254A 78%,#1B2E52 100%)}
  .txt{position:absolute;left:0;right:0;top:820px;text-align:center}
  .big{font-family:'Inter Display',Inter;font-weight:300;font-size:92px;letter-spacing:2px;color:#fff;margin-top:26px}
  .sub{font-size:30px;font-weight:500;color:rgba(232,236,243,.85);margin-top:22px}
  .meta{font-size:21px;letter-spacing:5px;color:rgba(232,236,243,.45);margin-top:14px}
  .msg{font-size:30px;color:rgba(232,236,243,.8);margin-top:46px}</style>
  <div class="post"><svg width="1080" height="900" style="position:absolute;inset:0">
    <defs><filter id="g" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
    ${bg}${pts.join('')}</svg>
    <div class="txt"><div class="kick">FACİƏNİN İKİNCİ İLDÖNÜMÜ</div>
      <div class="big">25.12.2024</div>
      <div class="sub">AZAL-ın Bakı – Qroznı reysi</div><div class="meta">J2-8243</div>
      <div class="msg">38 nəfərin xatirəsini ehtiramla yad edirik.</div></div>
    <img class="mark" src="${WORD}"></div>`;
}

// B: hava limanı tablosu
function conceptB() {
  const flap = (s, cls = '') => `<div class="row ${cls}">${[...s].map(c => `<span>${c === ' ' ? '&nbsp;' : c}</span>`).join('')}</div>`;
  return `<style>${BASE}
  .post{background:radial-gradient(80% 60% at 50% 40%,#151C2C 0%,#0A0E17 75%)}
  .head{position:absolute;top:150px;left:90px;right:90px;display:flex;justify-content:space-between;align-items:flex-end}
  .head .t{font-family:'Inter Display';font-weight:600;font-size:46px;letter-spacing:3px;color:#fff}
  .board{position:absolute;left:90px;right:90px;top:250px;border-top:1px solid rgba(255,255,255,.12)}
  .cols{display:grid;grid-template-columns:236px 326px 1fr;font-size:17px;letter-spacing:4px;color:rgba(255,255,255,.4);padding:22px 0 14px}
  .line{display:grid;grid-template-columns:236px 326px 1fr;align-items:center;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.06)}
  .row{display:flex;gap:4px}
  .row span{width:38px;height:56px;background:#161B26;border-radius:5px;display:flex;align-items:center;justify-content:center;font-family:'JetBrains Mono',monospace;font-weight:700;font-size:32px;color:rgba(255,255,255,.12);position:relative}
  .row span:after{content:'';position:absolute;left:0;right:0;top:50%;height:1px;background:rgba(0,0,0,.6)}
  .on .row span{background:#1D2433;color:#F2F4F8}
  .status{margin-top:70px}
  .status .k{font-size:17px;letter-spacing:4px;color:rgba(255,255,255,.4);margin-bottom:18px}
  .st .row span{width:62px;height:90px;font-size:54px;background:#1D2433;color:#F5C451}
  .txt{position:absolute;left:90px;right:90px;top:900px}
  .msg{font-size:31px;line-height:1.5;color:rgba(232,236,243,.8);width:760px}</style>
  <div class="post">
    <div class="head"><div class="t">UÇUŞLAR</div><div class="kick">FACİƏNİN İKİNCİ İLDÖNÜMÜ</div></div>
    <div class="board">
      <div class="cols"><div>TARİX</div><div>REYS</div><div>İSTİQAMƏT</div></div>
      <div class="line"><div>${flap('     ')}</div><div>${flap('       ')}</div><div>${flap('        ')}</div></div>
      <div class="line on"><div>${flap('25.12')}</div><div>${flap('J2-8243')}</div><div>${flap('QROZNI  ')}</div></div>
      <div class="line"><div>${flap('     ')}</div><div>${flap('       ')}</div><div>${flap('        ')}</div></div>
      <div class="status"><div class="k">STATUS</div><div class="st">${flap('UNUTMURUQ')}</div></div>
    </div>
    <div class="txt"><div class="msg">25 dekabr 2024. AZAL-ın Bakı – Qroznı reysində həlak olanların xatirəsini ehtiramla yad edirik.</div></div>
    <img class="mark" src="${WORD}"></div>`;
}

// C: təyyarə pəncərəsi
function conceptC() {
  let st = ''; for (let i = 0; i < 60; i++) st += `<circle cx="${(rnd() * 340).toFixed(0)}" cy="${(rnd() * 300).toFixed(0)}" r="${(rnd() * 1.1 + .3).toFixed(1)}" fill="#fff" opacity="${(rnd() * .5 + .15).toFixed(2)}"/>`;
  return `<style>${BASE}
  .post{background:linear-gradient(180deg,#D9DDE4 0%,#C3C9D3 100%)}
  .cabin{position:absolute;inset:0;background:radial-gradient(60% 45% at 50% 38%,rgba(255,255,255,.55),rgba(255,255,255,0) 70%)}
  .frame{position:absolute;left:50%;top:150px;width:470px;height:680px;transform:translateX(-50%);border-radius:235px;
     background:linear-gradient(160deg,#EEF0F4,#B7BEC9);box-shadow:inset 0 6px 18px rgba(255,255,255,.8),inset 0 -10px 24px rgba(0,0,0,.18),0 30px 60px rgba(30,40,60,.25)}
  .glass{position:absolute;left:55px;top:55px;right:55px;bottom:55px;border-radius:180px;overflow:hidden;
     background:linear-gradient(180deg,#060A16 0%,#0D1A38 50%,#24365F 78%,#4A5A80 100%);box-shadow:inset 0 0 0 10px #8E97A6,inset 0 12px 30px rgba(0,0,0,.6)}
  .glass svg{position:absolute;left:0;top:0}
  .cloud{position:absolute;left:-40px;right:-40px;bottom:-30px;height:200px;background:radial-gradient(50% 60% at 30% 80%,rgba(160,175,205,.5),transparent 70%),radial-gradient(45% 50% at 75% 85%,rgba(160,175,205,.45),transparent 70%)}
  .shade{position:absolute;left:55px;right:55px;top:55px;height:70px;border-radius:180px 180px 0 0;background:linear-gradient(180deg,#E6E8EC,#CDD2DA);box-shadow:0 4px 8px rgba(0,0,0,.25)}
  .txt{position:absolute;left:0;right:0;top:900px;text-align:center;color:#0E1B3D}
  .txt .kick{color:rgba(14,27,61,.5)}
  .big{font-family:'Inter Display',Inter;font-weight:300;font-size:88px;color:#0E1B3D;margin-top:20px}
  .sub{font-size:29px;font-weight:500;color:#2A3550;margin-top:16px}
  .msg{font-size:29px;color:#3B4660;margin-top:34px}
  .mark{filter:invert(1);opacity:.35}</style>
  <div class="post"><div class="cabin"></div>
    <div class="frame"><div class="glass"><svg width="360" height="570">${st}</svg><div class="cloud"></div></div><div class="shade"></div></div>
    <div class="txt"><div class="kick">FACİƏNİN İKİNCİ İLDÖNÜMÜ</div><div class="big">25.12.2024</div>
      <div class="sub">AZAL · J2-8243 · Bakı – Qroznı</div>
      <div class="msg">Həlak olanların xatirəsini ehtiramla yad edirik.</div></div>
    <img class="mark" src="${WORD}"></div>`;
}

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [n, f] of [['A-38-ulduz', conceptA], ['B-tablo', conceptB], ['C-pencere', conceptC]]) {
    await pg.setContent(`<!doctype html><html lang="az"><head><meta charset="utf-8"></head><body>${f()}</body></html>`);
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(OUT, n + '.png') });
  }
  await b.close();
  console.log('ok');
})();
