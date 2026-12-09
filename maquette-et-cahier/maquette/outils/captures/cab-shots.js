const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [w, h, tag] of [[1440, 900, 'd'], [390, 844, 'm']]) {
    const page = await b.newPage({ viewport: { width: w, height: h } });
    await page.goto('file://' + file); await page.waitForTimeout(400);
    await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
    const L = [['dash', { v: 'c', t: 'dash' }], ['clients', { v: 'c', t: 'clients' }], ['fiche', { v: 'c', t: 'clients', x: '0641' }], ['graph', { v: 'c', t: 'clients', x: '0641', s: 'graph' }], ['collab', { v: 'c', t: 'collab' }], ['colfiche', { v: 'c', t: 'collab', x: 'k5' }], ['inv', { v: 'c', t: 'inv' }], ['dl', { v: 'c', t: 'dl' }], ['audit', { v: 'c', t: 'audit' }], ['verif', { v: 'c', t: 'verif' }], ['etab', { v: 'm', g: 'MTR', t: 'dash' }], ['etabfact', { v: 'm', g: 'MTR', t: 'factures' }]];
    for (const [n, r] of L) {
      await page.evaluate(async r => { if (r.v === 'm') ouvrirLeClient('0641'); await Pont.regarder('claire'); S.route.claire = r; closeModal(); render(); window.scrollTo(0, 0); }, r);
      await page.waitForTimeout(150);
      await page.screenshot({ path: `${out}/${tag}-${n}.png`, fullPage: tag === 'd' });
      if (tag === 'm') { const sw = await page.evaluate(() => document.documentElement.scrollWidth); if (sw > 390) console.log('débordement horizontal ' + n + ' : ' + sw); }
    }
    await page.close();
  }
  await b.close(); console.log('ok');
})();
