// Le cabinet n'entre plus dans un établissement : chaque adresse d’établissement mène à « Ventes et achats » du client, jamais à un écran de l’établissement.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + process.argv[2]); await page.waitForTimeout(400);
  const MT = ['dash', 'clients', 'devis', 'factures', 'avoirs', 'paiements', 'releves', 'clotures', 'ereporting', 'registre', 'dl', 'produits', 'services', 'fournisseurs', 'achats', 'avf', 'inventaire'];
  const faux = await page.evaluate(async MT => { localStorage.clear(); S = initState(); S.tourOpen = false; await Pont.regarder('claire'); const out = [];
    for (const [d, g] of [['0641', 'MTR'], ['0702', 'FDF'], ['0633', 'LYN']]) for (const t of MT) for (const x of [null, 'new']) {
      ouvrirLeClient(d); S.route.claire = Object.assign({ v: 'm', g, t }, x ? { x } : {}); render();
      const r = S.route.claire;
      if (r.v !== 'dos' || r.t !== 'vach' || r.d !== d) out.push(d + '/' + g + '/' + t + (x ? '/' + x : '') + ' → ' + JSON.stringify(r));
      if (document.querySelector('main [data-r*=\'"v":"m"\']')) out.push(d + '/' + g + '/' + t + ' : un lien mène encore dans l’établissement');
    }
    return out; }, MT);
  faux.forEach(f => errs.push('ÉCHEC : ' + f));
  console.log(errs.join('\n') || 'aucune erreur'); await b.close();
  process.exit(errs.length ? 1 : 0);
})();
