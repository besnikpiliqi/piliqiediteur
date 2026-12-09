// Le panneau d'un établissement à 390 px : aucune page ne déborde en largeur.
const { chromium } = require('playwright');
const path = require('node:path');
const fs = require('node:fs');
const SORTIE = process.argv[3] || path.join(__dirname, '..', 'out');
fs.mkdirSync(SORTIE, { recursive: true });
(async () => {
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 390, height: 844 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + process.argv[2]); await page.waitForTimeout(400);
  const T = ['dash', 'caisse', 'clients', 'devis', 'factures', 'avoirs', 'paiements', 'releves', 'clotures', 'ereporting', 'registre', 'dl', 'produits', 'services', 'fournisseurs', 'achats', 'avf', 'inventaire', 'coord', 'equipe', 'postes', 'pfact', 'pprix', 'prel', 'societe', 'charges'];
  const X = [['factures', 'f5'], ['clotures', 'z2027-11-30'], ['registre', 'r40'], ['devis', 'dv1'], ['achats', 'ac0'], ['produits', 'p0'], ['ereporting', 'er2027-11-30'], ['devis', 'new'], ['factures', 'new'], ['avoirs', 'new'], ['achats', 'new']];
  let deb = 0;
  for (const r of T.map(t => ({ v: 'm', g: 'MTR', t })).concat(X.map(([t, x]) => ({ v: 'm', g: 'MTR', t, x })))) {
    const w = await page.evaluate(async r => { await Pont.regarder('hperrin'); S.route.hperrin = r; S.tourOpen = false; closeModal(); render(); if (r.t === 'caisse' && A.caadd) { A.caadd({ k: 'p2' }); A.caadd({ k: 's1' }); } return document.documentElement.scrollWidth; }, r);
    if (w > 390) { deb++; console.log(JSON.stringify(r), 'DÉBORDE ' + w); }
    const mw = await page.evaluate(() => document.querySelector('main').getBoundingClientRect().width); if (mw < 380) { deb++; console.log(JSON.stringify(r), 'colonne étroite ' + mw); }
  }
  console.log(deb ? deb + ' pages débordent' : 'aucune page ne déborde');
  await page.evaluate(() => { S.route.hperrin = { v: 'm', g: 'MTR', t: 'caisse' }; render(); });
  await page.screenshot({ path: SORTIE + '/mob-caisse.png', fullPage: true });
  console.log(errs.length ? errs.join('\n') : 'aucune erreur'); await b.close();
  /* Une page qui déborde, une colonne trop étroite ou une erreur de la page : le test échoue, et run-all.sh le compte. */
  process.exit(deb || errs.length ? 1 : 0);
})();
