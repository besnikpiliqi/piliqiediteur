const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const [h, nom, w, hh] = process.argv.slice(2);
  const pg = await (await b.newContext({ viewport: { width: +w, height: +hh } })).newPage();
  await pg.goto('http://127.0.0.1:8765/essai.html' + h);
  await pg.waitForFunction(() => !!document.getElementById('qr-bande') && !document.querySelector('.parties'));
  await pg.waitForTimeout(400);
  await pg.screenshot({ path: nom + '-a.png' });
  await pg.mouse.move(+w / 2, +hh / 2); await pg.mouse.wheel(0, 2000); await pg.waitForTimeout(300);
  console.log(JSON.stringify(await pg.evaluate(() => { const v = document.querySelector('.voile,.pile-m__voile,.ov'); return { st: v.scrollTop, sh: v.scrollHeight, ch: v.clientHeight, sy: scrollY }; })));
  await pg.screenshot({ path: nom + '-b.png' });
  await b.close();
})();
