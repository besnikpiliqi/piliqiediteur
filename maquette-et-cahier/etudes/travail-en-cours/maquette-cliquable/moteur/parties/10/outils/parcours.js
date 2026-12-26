const { chromium } = require('playwright');
const path = require('path');
const sortie = path.resolve(__dirname, '..', 'sortie');
const url = n => 'file://' + path.join(sortie, n + '.html');
(async () => {
  let etape0 = null;
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  const etape = [];
  const cur = () => path.basename(new URL(p.url()).pathname, '.html');
  async function clic(txt, opts = {}) {
    const loc = p.locator('a:visible', { hasText: txt }).filter({ hasNotText: opts.sans || '\u0000' }).nth(opts.nth || 0);
    await loc.click();
    await p.waitForLoadState('load');
    etape.push(txt + ' -> ' + cur());
  }
  await p.goto(url('index'));
  await p.locator('a', { hasText: 'Commencer' }).first().click();
  await p.waitForLoadState('load');
  etape.push('Commencer -> ' + cur());
  await clic('Noter une CA3', { nth: 0 });
  await p.screenshot({ path: path.join(__dirname, '..', 'controle', 'parcours-1.png') });
  await clic('Noter la CA3');
  await clic('voir', { nth: 0 });
  await clic('Noter la décision', { nth: 0 });
  await p.screenshot({ path: path.join(__dirname, '..', 'controle', 'parcours-2.png') });
  await clic('Annuler', { nth: 0 });
  // retour : menu Charges puis fenêtre « Ajouter une charge » puis Fermer
  await clic('Charges', { nth: 0 });
  await clic('Ajouter une charge', { nth: 0 });
  await p.screenshot({ path: path.join(__dirname, '..', 'controle', 'parcours-3.png') });
  await clic('Annuler', { nth: 0 });
  await p.goBack(); await p.waitForLoadState('load');
  etape.push('retour -> ' + cur());
  console.log(etape.join('\n'));
  console.log('erreurs de script :', errs.length ? errs : 'aucune');
  const dx = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  console.log('défilement horizontal :', dx);
  await b.close();
})();
