// Highlight cover "Ünvan": node cover.js -> ../posts/highlight-unvan.png (1080x1920, Instagram crops a centred circle)
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const HERE = __dirname;
const server = http.createServer((q, r) => { const p = path.join(HERE, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(HERE) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': p.endsWith('.html') ? 'text/html' : p.endsWith('.js') ? 'text/javascript' : 'text/css' }); fs.createReadStream(p).pipe(r); }).listen(0);
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const pg = await (await b.newContext({ viewport: { width: 1080, height: 1920 }, ignoreHTTPSErrors: true })).newPage();
  await pg.goto(`http://127.0.0.1:${server.address().port}/anim.html`); await pg.evaluate(() => window.ready);
  // top-down map of the neighbourhood, used as a faint texture behind the icon
  await pg.evaluate(async () => { document.getElementById('fx').style.display = 'none';
    map.jumpTo({ center: TARGET, zoom: 15.6, pitch: 0, bearing: -24 }); await new Promise(r => map.once('idle', r)); });
  const mapPng = (await pg.screenshot({ type: 'png' })).toString('base64');
  const PIN = 'M0 0C-6-22-44-44-44-82a44 44 0 0 1 88 0C44-44 6-22 0 0z';
  await pg.setContent(`<!doctype html><html><body style="margin:0"><div style="width:1080px;height:1920px;position:relative;overflow:hidden;background:#0B1F4D">
    <img src="data:image/png;base64,${mapPng}" style="position:absolute;inset:0;opacity:.55">
    <div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 50%, rgba(18,60,140,.25) 0, rgba(11,31,77,.55) 380px, rgba(11,31,77,.92) 640px)"></div>
    <svg width="1080" height="1920" style="position:absolute;inset:0">
      <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#123C8C"/><stop offset="1" stop-color="#13896F"/></linearGradient></defs>
      <g fill="none" stroke="#6FE3C2" stroke-width="4"><ellipse cx="540" cy="1240" rx="120" ry="40" opacity=".55"/><ellipse cx="540" cy="1240" rx="210" ry="70" opacity=".28"/><ellipse cx="540" cy="1240" rx="300" ry="100" opacity=".12"/></g>
      <g transform="translate(540 1240) scale(4.6)">
        <path d="${PIN}" fill="#fff"/><circle cy="-82" r="27" fill="url(#g)"/>
        <path d="M-12 -94L-3 -72" stroke="#6FE3C2" stroke-width="6" stroke-linecap="round"/><path d="M-3 -72Q3 -86 13 -94" fill="none" stroke="#6FE3C2" stroke-width="6" stroke-linecap="round"/>
      </g></svg></div></body></html>`);
  await pg.waitForTimeout(200);
  await pg.screenshot({ path: path.join(HERE, '..', 'posts', 'highlight-unvan.png') });
  await pg.screenshot({ path: path.join(HERE, 'highlight-preview.png'), clip: { x: 0, y: 420, width: 1080, height: 1080 } });
  await b.close(); server.close();
})();
