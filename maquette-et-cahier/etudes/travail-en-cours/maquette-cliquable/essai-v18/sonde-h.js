const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  for (const h of process.argv.slice(2)) {
    await pg.goto('http://127.0.0.1:8765/essai.html' + h);
    await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande') && !document.getElementById('charge'), h);
    await pg.waitForTimeout(300);
    const r = await pg.evaluate(() => {
      const f = document.querySelector('.voile>.fenetre-doc'); const c = getComputedStyle(f);
      const corps = f.querySelector('.fenetre__corps'); const cc = getComputedStyle(corps);
      const l = f.querySelector('.d23__liste'); const lc = l ? getComputedStyle(l) : null;
      return { fh: f.getBoundingClientRect().height, maxH: c.maxHeight, h: c.height, disp: c.display, corpsMax: cc.maxHeight, corpsH: corps.getBoundingClientRect().height, corpsSh: corps.scrollHeight, liste: lc && { maxH: lc.maxHeight, h: l.getBoundingClientRect().height, sh: l.scrollHeight } };
    });
    console.log(h, JSON.stringify(r));
  }
  await b.close();
})();
