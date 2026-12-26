const { chromium } = require('playwright');
const path = require('path');
const base = 'file://' + path.resolve(__dirname, '..', 'sortie') + '/';
(async () => {
  const b = await chromium.launch();
  let ok = true;
  for (const [w, h] of [[1280, 900], [390, 800]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(String(e)));
    const etapes = [];
    const go = async (txt, attendu, opts = {}) => {
      const loc = opts.role ? p.getByRole('link', { name: txt }).first() : p.locator(opts.sel || 'main a, .content a, a').filter({ hasText: txt }).first();
      if (opts.ouvrirMenu) { const h = p.locator('header button').first(); await h.click().catch(() => {}); }
      await loc.click({ timeout: 4000 });
      await p.waitForLoadState('load');
      const u = p.url().split('/').pop().replace('.html', '');
      const bon = u === attendu; if (!bon) ok = false;
      etapes.push(`${w}px · « ${txt} » → ${u}${bon ? ' OK' : ' ≠ ' + attendu}`);
    };
    await p.goto(base + 'N14.3-bonjour-expert-comptable.html');
    await go('Ouvrir le suivi', 'N14.1-ventes-et-achats-suivi-des-pieces');
    await go('Poser une question', 'N14.1-ventes-et-achats-piece-ouverte');
    await go('Fermer', 'N14.1-ventes-et-achats-suivi-des-pieces', { role: true });
    await go('Journaux', 'N14.1-ventes-et-achats-journaux');
    await go('Exporter', 'R14.1-export');
    await go('Fermer', 'R14.1-journal-ventes', { role: true });
    await go('Charges', 'R14.2-charges-sans-signataire');
    console.log(etapes.join('\n'));
    if (errs.length) { ok = false; console.log('ERREURS JS', errs); }
    await ctx.close();
  }
  await b.close();
  console.log(ok ? 'PARCOURS OK' : 'PARCOURS À REVOIR');
})();
