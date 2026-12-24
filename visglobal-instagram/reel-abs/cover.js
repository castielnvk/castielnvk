// node cover.js -> ../posts/06-abs-viza-444-reels-cover.png
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.join(__dirname, 'anim.html'));
  await pg.evaluate(() => window.ready);
  const url = 'file://' + path.join(__dirname, 'frames', 'flag', '0060.jpg');
  await pg.evaluate(async url => { window.COVER = true; await window.render(11.0, url, { clip: 'flag', at: 8.725, len: 6.275 }); }, url);
  await (await pg.$('#c')).screenshot({ path: path.join(__dirname, '..', 'posts', '06-abs-viza-444-reels-cover.png') });
  await b.close(); console.log('ok');
})();
