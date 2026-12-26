const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const pg = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  const errs=[]; pg.on('pageerror', e => errs.push(String(e).slice(0,200)));
  await pg.goto('http://127.0.0.1:8765/essai.html#p-24-105'); await pg.waitForTimeout(2500);
  const a = pg.locator('a[href$=".html"]:not(.essai-retour)').filter({ hasNotText: 'Index' }).first();
  await a.click(); await pg.waitForTimeout(2000);
  console.log('hash', await pg.evaluate(() => location.hash), '| titre', await pg.title());
  console.log('palette/dialogue visibles', await pg.evaluate(() => [...document.querySelectorAll('[role=dialog],[class*=palette],.qr-bulle,.qr-plus-note')].filter(x=>x.offsetParent).map(x=>x.className+':'+x.innerText.slice(0,60))));
  const b2 = pg.locator('a.fi-ten').first(); await b2.click(); await pg.waitForTimeout(1500);
  console.log('après fi-ten', await pg.evaluate(() => location.hash));
  console.log('erreurs', errs);
  await b.close();
})();
