const { chromium } = require('playwright');
const path = require('path');
const base = path.resolve(__dirname, '../sortie');
(async () => {
  const b = await chromium.launch();
  for (const w of [1280, 390]) {
    const pg = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
    const errs = []; pg.on('pageerror', e => errs.push(e.message));
    await pg.goto('file://' + base + '/index.html');
    const cur = () => pg.url().split('/').pop().replace('.html', '');
    await pg.locator('a', { hasText: 'Commencer' }).first().click();
    const steps = [];
    const click = async (txt, opts = {}) => {
      if (w < 800 && opts.menu) { await pg.locator('button.ham, [data-a="nav"]').first().click().catch(() => {}); }
      const loc = pg.locator('a[aria-label="' + txt + '"], a:has-text("' + txt + '")').first();
      await loc.scrollIntoViewIfNeeded(); await loc.click(); steps.push(txt + ' → ' + cur());
    };
    steps.push('Commencer → ' + cur());
        await click('Comptages et casses');
    await click('Nouveau comptage');
    await click('Valider le comptage');
    await click('Valider le comptage');
    await click('Comptages et casses');
    await click('Produits');
    await click('Voir Carte microSD 128 Go');
    await click('Modifier');
    await click('Annuler');
    console.log(w, steps.join(' | '), 'erreurs script :', errs.length, 'défilement horizontal :', await pg.evaluate(() => document.documentElement.scrollWidth > window.innerWidth));
    await pg.screenshot({ path: path.resolve(__dirname, '../controle/parcours-' + w + '.png') });
  }
  await b.close();
})().catch(e => { console.error('ECHEC', e.message); process.exit(1); });
