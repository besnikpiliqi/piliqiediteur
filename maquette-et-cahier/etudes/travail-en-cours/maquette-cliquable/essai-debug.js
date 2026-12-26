const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  await pg.goto('http://127.0.0.1:8765/essai.html#p-03-0');
  await pg.waitForFunction(() => !!document.getElementById('qr-bande') && !document.querySelector('.parties'));
  await pg.waitForTimeout(400);
  console.log(JSON.stringify(await pg.evaluate(() => {
    const v = document.querySelector('.voile'); const cs = getComputedStyle(v);
    const e = document.elementFromPoint(640, 400); const ch = []; let x = e; while (x) { ch.push(x.tagName + '.' + (x.className && x.className.baseVal === undefined ? x.className : '') + (x.inert ? '[inert]' : '')); x = x.parentElement; }
    return { oy: cs.overflowY, pos: cs.position, pe: cs.pointerEvents, chain: ch, sb: getComputedStyle(document.documentElement).scrollBehavior, vsb: cs.scrollBehavior };
  })));
  await pg.mouse.move(640, 400);
  for (let k = 0; k < 5; k++) { await pg.mouse.wheel(0, 300); await pg.waitForTimeout(200); }
  console.log(JSON.stringify(await pg.evaluate(() => { const v = document.querySelector('.voile'); return { st: v.scrollTop }; })));
  await pg.evaluate(() => { document.querySelector('.voile').scrollBy(0, 300); });
  await pg.waitForTimeout(500);
  console.log(JSON.stringify(await pg.evaluate(() => { const v = document.querySelector('.voile'); return { st: v.scrollTop }; })));
  await b.close();
})();
