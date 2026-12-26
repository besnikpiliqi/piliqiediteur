const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  await pg.goto('http://127.0.0.1:8765/essai.html#p-24-163');
  await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
  await pg.waitForTimeout(500);
  console.log(await pg.evaluate(() => {
    const a = [...document.querySelectorAll('a')].find(x => x.textContent.includes('Revenir au mod'));
    const r = []; let e = a;
    for (let i = 0; i < 8 && e; i++, e = e.parentElement) {
      const s = getComputedStyle(e), c = e.getBoundingClientRect();
      r.push([e.tagName, e.className, s.display, s.visibility, s.position, s.overflow, Math.round(c.x), Math.round(c.y), Math.round(c.width), Math.round(c.height)].join(' | '));
    }
    return r.join('\n');
  }));
  await pg.screenshot({ path: __dirname + '/c12.png' });
  await b.close();
})();
