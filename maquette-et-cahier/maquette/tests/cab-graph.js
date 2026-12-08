// Les anciennes pages d'un client (graphiques, charges, TVA) mènent au dossier : plus de pages à part dans l'espace du cabinet
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + process.argv[2]); await page.waitForTimeout(400);
  const r = await page.evaluate(async () => {
    localStorage.clear(); S = initState(); S.tourOpen = false; await Pont.regarder('claire'); const out = {}, faux = [];
    const attendu = { graph: 'syn', charges: 'charges', tva: 'tva', '': 'fiche' };
    for (const d of ['0641', '0702', '0633', '0655']) for (const s of Object.keys(attendu)) {
      S.route.claire = Object.assign({ v: 'c', t: 'clients', x: d }, s ? { s } : {}); render();
      const rt = S.route.claire, ok = rt.v === 'dos' && rt.d === d && rt.t === attendu[s];
      if (!ok) faux.push(d + '/' + (s || 'fiche') + ' → ' + JSON.stringify(rt));
      if (document.querySelector('main [data-a="cabetab"]')) faux.push(d + '/' + (s || 'fiche') + ' : un bouton mène encore à l’établissement');
      out[d] = (out[d] || 0) + (ok ? 1 : 0);
    }
    return { out, faux };
  });
  console.log(JSON.stringify(r.out));
  console.log([...r.faux, ...errs].join('\n') || 'aucune erreur'); await b.close();
  process.exit(r.faux.length || errs.length ? 1 : 0);
})();
