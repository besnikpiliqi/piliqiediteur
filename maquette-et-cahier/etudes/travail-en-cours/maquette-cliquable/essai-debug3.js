const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  await pg.goto('http://127.0.0.1:8765/essai.html#p-1-9');
  await pg.waitForFunction(() => !!document.getElementById('qr-bande') && !document.querySelector('.parties'));
  await pg.waitForTimeout(300);
  console.log(JSON.stringify(await pg.evaluate(() => {
    const v = document.querySelector('.voile'); const out = [];
    v.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.bottom > 900 && getComputedStyle(e).position !== 'static') out.push(e.tagName + '.' + e.className + ' ' + getComputedStyle(e).position + ' ' + Math.round(r.top) + '-' + Math.round(r.bottom)); });
    return out.slice(0, 8);
  })));
  await pg.screenshot({ path: 'essai-fen/aut-a.png' });
  await pg.evaluate(() => { const v = document.querySelector('.voile'); v.scrollTop = v.scrollHeight; });
  await pg.screenshot({ path: 'essai-fen/aut-b.png' });
  await b.close();
})();
