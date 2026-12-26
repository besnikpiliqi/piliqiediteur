const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  await pg.goto('http://127.0.0.1:8765/essai.html#role-r1');
  await pg.waitForFunction(() => !!document.getElementById('qr-bande') && !document.querySelector('.parties'));
  await pg.waitForTimeout(400);
  await pg.screenshot({ path: 'essai-fen/menu-r1.png', clip: { x: 0, y: 0, width: 300, height: 800 } });
  const r = await pg.evaluate(() => {
    const t = [...document.querySelectorAll('.essai-exemple,.essai-manque,.essai-adecider,.essai-hors')];
    const vis = t.filter(x => { const c = getComputedStyle(x); return c.outlineStyle !== 'none' || c.opacity !== '1'; }).length;
    return { marques: t.length, visibles: vis, hors: document.querySelectorAll('[data-essai="hors"]').length, manque: document.querySelectorAll('[data-essai="manque"]').length };
  });
  console.log(JSON.stringify(r));
  const h = pg.locator('[data-essai="hors"]:visible, [data-essai="manque"]:visible').first();
  if (await h.count()) {
    const lib = (await h.innerText()).trim().slice(0, 40), h0 = await pg.evaluate(() => location.hash);
    await h.click(); await pg.waitForTimeout(200);
    console.log('clic', JSON.stringify(lib), '->', JSON.stringify(await pg.evaluate(() => { const c = document.getElementById('charge'); return c ? c.textContent : null; })), 'hash', h0 === await pg.evaluate(() => location.hash) ? 'inchangé' : 'changé');
  }
  await b.close();
})();
