// Parcourt tous les écrans du panneau du cabinet, pour chaque compte du cabinet, puis les établissements des clients ouverts par le cabinet.
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; let cur = '';
  page.on('pageerror', e => errs.push(cur + ' pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(cur + ' console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(400);
  const SUSPECT = /undefined|NaN|\[object Object\]|Écran indisponible|Infinity|null\b/;
  const check = (tx) => { if (SUSPECT.test(tx)) errs.push(cur + ' texte suspect : ' + (tx.match(/.{0,60}(undefined|NaN|\[object Object\]|Écran indisponible|Infinity|null\b).{0,60}/) || [''])[0]); };
  const T = ['dash', 'collab', 'verif', 'id', 'clients', 'inv', 'dl', 'audit'];
  const MT = ['dash', 'clients', 'devis', 'factures', 'ventes', 'avoirs', 'paiements', 'releves', 'clotures', 'ereporting', 'registre', 'dl', 'produits', 'services', 'fournisseurs', 'achats', 'avf', 'inventaire', 'coord', 'equipe', 'charges'];
  let n = 0; const refus = {}, menus = {};
  for (const per of ['claire', 'paul', 'ines', 'sarah', 'marc']) {
    for (const t of T) {
      cur = per + '/c/' + t;
      const res = await page.evaluate(async ([per, t]) => { await Pont.regarder(per); S.route[per] = { v: 'c', t }; S.tourOpen = false; closeModal(); render(); const m = document.querySelector('main'); return { txt: m.innerText, h1: (m.querySelector('h1') || {}).textContent, rows: [...m.querySelectorAll('[data-a="go"][data-r]')].map(x => x.dataset.r).filter(r => /"x":/.test(r)) }; }, [per, t]);
      n++; check(res.txt);
      if (res.h1 === 'Cette page n’est pas ouverte à votre compte.' || /403/.test(res.h1 || '')) (refus[per] = refus[per] || []).push(t);
      for (const r of [...new Set(res.rows)].slice(0, 12)) {
        cur = per + '/c/' + t + ' fiche ' + r;
        const tx = await page.evaluate(r => { S.route[S.per] = JSON.parse(r); closeModal(); render(); return document.querySelector('main').innerText; }, r);
        n++; check(tx);
      }
    }
    // le menu réel puis les écrans proposés
    cur = per + ' menu';
    const side = await page.evaluate(async per => { await Pont.regarder(per); S.route[per] = { v: 'c', t: 'dash' }; render(); const nav = document.querySelector('.fi-side, aside.side, nav.side, #side') || document.body; return { labs: [...document.querySelectorAll('[data-a="go"] .nl')].map(x => x.textContent), rs: [...document.querySelectorAll('.fi-side [data-a="go"][data-r], aside [data-a="go"][data-r]')].map(x => x.dataset.r) }; }, per);
    menus[per] = side.labs.join(' | ');
    for (const r of [...new Set(side.rs)].filter(r => !/"v":"c"/.test(r))) {
      cur = per + ' proposé ' + r;
      const tx = await page.evaluate(r => { S.route[S.per] = JSON.parse(r); closeModal(); render(); return document.querySelector('main').innerText; }, r);
      n++; check(tx);
    }
    // les anciennes adresses d’un client (fiche, graphiques, charges) mènent au dossier ; puis chaque établissement, que le cabinet n’ouvre plus depuis son menu
    const L = await page.evaluate(() => liensOuverts().map(d => [d, etablissementsOuverts(d).map(m => m[0]), accordeLesCharges(d)]));
    for (const [d, gs, ch] of L) {
      for (const s of [null, 'graph', ch ? 'charges' : null].filter((x, i) => i === 0 || x)) {
        cur = per + '/client ' + d + ' ' + (s || 'fiche');
        const tx = await page.evaluate(([d, s]) => { S.route[S.per] = Object.assign({ v: 'c', t: 'clients', x: d }, s ? { s } : {}); render(); return document.querySelector('main').innerText; }, [d, s]);
        n++; check(tx);
        if (await page.evaluate(() => S.route[S.per].v) !== 'dos') errs.push(cur + ' : l’ancienne adresse ne mène pas au dossier');
      }
      for (const g of gs.slice(0, per === 'claire' ? 9 : 1)) {
        for (const t of ['dash', 'clients', 'fournisseurs', 'factures']) {
          cur = per + '/' + d + '/' + g + '/' + t + ' (adresse d’établissement)';
          const res = await page.evaluate(([d, g, t]) => { ouvrirLeClient(d); S.route[S.per] = { v: 'm', g, t }; closeModal(); render(); return { r: S.route[S.per], txt: document.querySelector('main').innerText, fg: cptF(d).g, n: etablissementsOuverts(d).length }; }, [d, g, t]);
          n++; check(res.txt);
          if (res.r.v !== 'dos' || res.r.t !== 'vach' || res.r.d !== d) errs.push(cur + ' : le cabinet entre encore dans l’établissement ' + JSON.stringify(res.r));
          else if (res.n > 1 && res.fg !== g) errs.push(cur + ' : « Ventes et achats » ne s’ouvre pas sur cet établissement');
        }
      }
      if (gs.length) for (const m of ['A', 'B', 'C']) for (const j of m === 'A' ? ['ventes', 'achats', 'avoirs', 'enc', 'z'] : [null]) for (const ym of ['2027-10', '2027-11', '2027-12']) {
        cur = per + '/' + d + '/ventes et achats ' + m + (j ? ' ' + j : '') + ' ' + ym;
        const tx = await page.evaluate(([d, m, j, ym]) => { S.route[S.per] = { v: 'dos', d, t: 'vach' }; cptEtat().modele = m; const F = cptF(d); if (j) F.j = j; F.g = ''; F.ym = ym; closeModal(); render(); return document.querySelector('main').innerText; }, [d, m, j, ym]);
        n++; check(tx);
      }
    }
  }
  console.log(n + ' écrans ouverts');
  console.log('Écrans non ouverts :', JSON.stringify(refus));
  for (const [p, m] of Object.entries(menus)) console.log('menu ' + p + ' : ' + m);
  console.log(errs.length ? [...new Set(errs)].join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
