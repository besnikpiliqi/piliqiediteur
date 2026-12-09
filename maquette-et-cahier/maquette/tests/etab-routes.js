// Parcourt tous les écrans du panneau d'un établissement, pour chaque personne, avec les fiches (première ligne de chaque liste).
const { chromium } = require('playwright');
(async () => {
  const [file, outdir] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; let cur = '';
  page.on('pageerror', e => errs.push(cur + ' pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(cur + ' console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(400);
  const T = ['dash', 'caisse', 'clients', 'devis', 'factures', 'ventes', 'avoirs', 'paiements', 'releves', 'clotures', 'ereporting', 'registre', 'dl', 'produits', 'services', 'fournisseurs', 'achats', 'avf', 'inventaire', 'coord', 'equipe', 'postes', 'pfact', 'pprix', 'prel', 'societe', 'charges'];
  const P = [['hperrin', '0641', 'MTR'], ['tgirard', '0641', 'VIN'], ['mjoseph', '0702', 'LYO'], ['shaddad', '0641', 'PAR'], ['lfontaine', '0641', 'VIN'], ['lferrand', '0702', 'FDF'], ['cferrand', '0702', 'FDF'], ['nlebrun', '0633', 'LYN'], ['jmasson', '0655', 'NTE']];
  let n = 0; const refus = {};
  for (const [per, d, g] of P) {
    for (const t of T) {
      cur = per + '/' + g + '/' + t;
      const res = await page.evaluate(async ([per, g, t]) => { await Pont.regarder(per); S.route[per] = { v: 'm', g, t }; S.tourOpen = false; closeModal(); render(); const m = document.querySelector('main'); return { txt: m.innerText, h1: (m.querySelector('h1') || {}).textContent, side: document.querySelector('aside, .side, nav') ? 1 : 0, rows: [...m.querySelectorAll('[data-a="go"][data-r]')].map(x => x.dataset.r).filter(r => /"x":/.test(r)).slice(0, 2) }; }, [per, g, t]);
      n++;
      if (/undefined|NaN|\[object Object\]|Écran indisponible|Infinity/.test(res.txt)) errs.push(cur + ' texte suspect : ' + (res.txt.match(/.{0,60}(undefined|NaN|\[object Object\]|Écran indisponible|Infinity).{0,60}/) || [''])[0]);
      if (res.h1 === 'Cette page n’est pas ouverte à votre compte.') (refus[per] = refus[per] || []).push(t);
      for (const r of res.rows) {
        cur = per + '/' + g + '/' + t + ' fiche ' + r;
        const tx = await page.evaluate(r => { S.route[S.per] = JSON.parse(r); render(); return document.querySelector('main').innerText; }, r);
        n++;
        if (/undefined|NaN|\[object Object\]|Infinity/.test(tx)) errs.push(cur + ' texte suspect : ' + (tx.match(/.{0,60}(undefined|NaN|\[object Object\]|Infinity).{0,60}/) || [''])[0]);
      }
    }
  }
  // formulaires de création et d'édition
  for (const [t, o] of [['devis', { x: 'new' }], ['factures', { x: 'new' }], ['avoirs', { x: 'new' }], ['paiements', { x: 'new' }], ['produits', { x: 'new' }], ['services', { x: 'new' }], ['fournisseurs', { x: 'new' }], ['achats', { x: 'new' }], ['produits', { x: 'p0', e: 1 }], ['clients', { x: 'cl0', e: 1 }], ['fournisseurs', { x: 'fo0', e: 1 }]]) {
    cur = 'hperrin form ' + t + JSON.stringify(o);
    const tx = await page.evaluate(async ([t, o]) => { await Pont.regarder('hperrin'); S.route.hperrin = Object.assign({ v: 'm', g: 'MTR', t }, o); render(); return document.querySelector('main').innerText; }, [t, o]); n++;
    if (/undefined|NaN|\[object Object\]|Infinity/.test(tx)) errs.push(cur + ' texte suspect : ' + (tx.match(/.{0,60}(undefined|NaN|\[object Object\]|Infinity).{0,60}/) || [''])[0]);
  }
  console.log(n + ' écrans ouverts');
  console.log('Écrans non ouverts :', JSON.stringify(refus));
  const size = await page.evaluate(() => JSON.stringify(S).length);
  console.log('taille de l’état : ' + Math.round(size / 1024) + ' Ko');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
