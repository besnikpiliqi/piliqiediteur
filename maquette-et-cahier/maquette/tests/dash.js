// Tableau de bord de l’établissement (refonte) : rien de retiré ; raccourcis selon les droits ; « Aujourd'hui » ; écarts ;
// « À faire » filtrable ; dernières ventes ; à encaisser ; stock ; livre ; graphique Barres / Lignes ; cabinet en lecture ; téléphone
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  await page.goto('file://' + file); await page.waitForTimeout(300);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; closeModal(); document.querySelectorAll('.toast').forEach(t => t.remove()); render(); }, [per, r]);
  const t = (c, m) => (c ? ok : errs).push((c ? '' : 'ÉCHEC : ') + m);
  const has = sel => page.evaluate(s => !!document.querySelector(s), sel);
  const txt = () => page.evaluate(() => document.querySelector('main').innerText);
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await page.waitForTimeout(120); };
  const step = async (nom, fn) => { try { await fn(); } catch (e) { errs.push(nom + ' : ' + e.message); } };
  const euros = c => page.evaluate(c => enEuros(c), c);
  const acts = () => page.evaluate(() => [...document.querySelectorAll('main .db-hero [data-a]')].map(x => x.textContent.trim()).join('|'));

  await step('rien de retiré de l’écran d’avant', async () => {
    await go('nlebrun', { v: 'm', g: 'LYN', t: 'dash' });
    const tx = await txt();
    for (const m of ['Bonjour N. Lebrun', 'Propriétaire de', 'Déconnexion', 'À faire', 'Chiffre d’affaires', 'Cette semaine', 'Ce mois-ci', 'Cette année', 'Factures à encaisser', 'Voir les factures à encaisser', 'Chiffre d’affaires HT par mois', 'Voir les chiffres'])
      t(tx.includes(m), 'toujours là : « ' + m + ' »');
    t(await has('main [data-a="umout"]'), 'Déconnexion : le même geste');
  });

  await step('raccourcis selon les droits', async () => {
    let a = await acts();
    t(!/Caisse|Nouvelle facture/.test(a) && /Nouveau devis/.test(a) && /Facture d’achat/.test(a) && !/Nouveau rachat/.test(a), 'propriétaire : pas de caisse ni de facture (il ne vend jamais) ; devis, achat ; pas de rachat (' + a + ')');
    await go('hperrin', { v: 'm', g: 'MTR', t: 'dash' }); a = await acts();
    t(/Caisse/.test(a) && /Nouvelle facture/.test(a) && /Facture d’achat/.test(a) && !/Nouveau rachat/.test(a), 'responsable : caisse, facture, achat ; pas de rachat (' + a + ')');
    await click('main .db-hero [data-a="go"][data-r*="caisse"]');
    t(await page.evaluate(() => S.route.hperrin.t === 'caisse'), 'le raccourci Caisse ouvre la caisse');
    await go('tgirard', { v: 'm', g: 'VIN', t: 'dash' }); a = await acts();
    t(/Caisse/.test(a) && !/Facture d’achat/.test(a), 'vendeur : la caisse, pas d’achat (' + a + ')');
    t(!(await has('main [data-a="lpnew"]')), 'vendeur autorisé au livre : pas de « Nouveau rachat » au tableau de bord (le livre est au menu)');
    t(await page.evaluate(() => [...document.querySelectorAll('.nl')].some(x => /Livre de police/.test(x.textContent))), 'le livre de police reste au menu');
  });

  await step('aujourd’hui : ventes, encaissé, panier moyen, caisse', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'dash' });
    const c = await page.evaluate(() => { const M = etabData('0641', 'MTR'), docs = M.docs.filter(x => x.at === TODAY && x.st !== 'brouillon'), av = M.avoirs.filter(a => a.at === TODAY); const P = M.pays.filter(x => x.at === TODAY);
      return { ttc: docs.reduce((s, x) => s + x.ttc, 0) - av.reduce((s, a) => s + a.ttc, 0), brut: docs.reduce((s, x) => s + x.ttc, 0), n: docs.length, enc: P.reduce((s, x) => s + x.m, 0), ouv: caissesOuvertes('0641', 'MTR').length }; });
    const k = await page.evaluate(() => [...document.querySelectorAll('.db-k')].map(x => x.innerText.replace(/\s+/g, ' ')));
    t(k.length === 4, 'quatre tuiles');
    t(k[0].includes(await euros(c.ttc)), 'ventes du jour : ' + (await euros(c.ttc)));
    t(k[1].includes(await euros(c.enc)), 'encaissé : ' + (await euros(c.enc)));
    t(c.n ? k[2].includes(await euros(Math.round(c.brut / c.n))) : k[2].includes('—'), 'panier moyen, avant les avoirs');
    t(c.ouv ? /caisses? ouvertes?/.test(k[3]) : true, 'caisse : ouvertes (' + c.ouv + ')');
    t(await has('.db-k [data-a="go"][data-r*="releves"]'), 'lien vers « Les caisses »');
  });

  await step('chiffre d’affaires : mêmes tuiles, avec l’écart', async () => {
    const r = await page.evaluate(() => [...document.querySelectorAll('.db-stats .db-ca')].map(x => x.innerText.replace(/\s+/g, ' ')));
    t(r.length === 3 && /^Cette semaine/.test(r[0]) && /^Ce mois-ci/.test(r[1]) && /^Cette année/.test(r[2]), 'trois tuiles, dans l’ordre');
    t(/[+-]?\d+ %.*semaine dernière/.test(r[0]) && /[+-]?\d+ %.*mois dernier/.test(r[1]), 'semaine et mois : l’écart avec la période précédente');
    t(await page.evaluate(() => [...document.querySelectorAll('.db-ev.up, .db-ev.down')].every(e => /hausse|baisse/.test(e.querySelector('.sr').textContent))), 'l’écart se dit aussi en mots (pas la couleur seule)');
    const w = await page.evaluate(() => { const D = droitsEtab('0641', 'MTR'), M = etabData('0641', 'MTR'); let j = TODAY; while (new Date(j + 'T12:00:00').getDay() !== 1) j = addDays(j, -1); return enEuros(dbNet('0641', 'MTR', D, M, j, TODAY).ht).replace(/\s+/g, ' '); });
    t(r[0].includes(w), 'cette semaine : ' + w + ' HT');
  });

  await step('« À faire » : filtres et liens', async () => {
    const n = await page.evaluate(() => chosesDuEtablissement('0641', 'MTR', droitsEtab('0641', 'MTR')).map(c => c.u));
    t(await page.evaluate(() => document.querySelectorAll('.db-todo li').length) === n.length, 'toutes les lignes (' + n.length + ')');
    const nr = n.filter(u => u === 'orange').length;
    await click('.db-pill[data-v="orange"]');
    t(await page.evaluate(() => [...document.querySelectorAll('.db-todo li')].every(li => li.classList.contains('orange'))) && await page.evaluate(() => document.querySelectorAll('.db-todo li').length) === nr, 'En attente : ' + nr + ' lignes');
    await click('.db-pill[data-v="orange"]');
    t(await page.evaluate(() => document.querySelectorAll('.db-todo li').length) === n.length, 'recliquer : tout revient');
    /* le livre n'est plus au tableau de bord : ses rappels se lisent dans le livre */
    await page.evaluate(() => { const y = S.lpx['0641'].find(z => z.mg === 'MTR' && z.v && z.v.pid); y.v.pidAvant = y.v.pid; delete y.v.pid; render(); });
    t(!/Livre de police|rachat sans pièce/.test(await txt()), 'À faire : plus de ligne du livre de police');
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    t(await page.evaluate(() => { const b = document.querySelector('[data-lp-filtres] [data-k="e"][data-v="pid"]'); return !!b && !b.disabled; }), 'le livre lui-même signale la pièce manquante');
    await page.evaluate(() => { const y = S.lpx['0641'].find(z => z.v && z.v.pidAvant); y.v.pid = y.v.pidAvant; delete y.v.pidAvant; S.lpFil = {}; });
  });

  await step('dernières ventes, à encaisser, stock ; pas de livre', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'dash' });
    const dv = await page.evaluate(() => [...document.querySelectorAll('#db-dv-t ~ .db-list li, .db-card:has(#db-dv-t) .db-list li')].length);
    t(dv === 6, 'six dernières ventes');
    const ordre = await page.evaluate(() => { const M = etabData('0641', 'MTR'); return M.docs.filter(x => x.st !== 'brouillon').sort((a, b) => (b.at + (b.h || '')).localeCompare(a.at + (a.h || '')))[0].num; });
    t(await page.evaluate(n => document.querySelector('.db-card:has(#db-dv-t) .db-list li .fi-lk').textContent === n, ordre), 'la plus récente en premier (' + ordre + ')');
    const reste = await page.evaluate(() => { const M = etabData('0641', 'MTR'); return enEuros(M.docs.filter(x => x.ty === 'facture' && x.st === 'emise' && etatFact(M, x).reste > 0).reduce((s, x) => s + etatFact(M, x).reste, 0)); });
    t((await page.evaluate(() => document.querySelector('.db-card:has(#db-enc-t) .db-big').textContent)).includes(reste), 'à encaisser : ' + reste);
    t(await has('.db-card:has(#db-enc-t) [data-a="go"][data-r*="encaisser"]'), 'le bouton des factures à encaisser');
    const bas = await page.evaluate(() => etabData('0641', 'MTR').produits.filter(p => p.suivi && !p.arch && p.stock <= p.seuil).length);
    t(bas ? await page.evaluate(() => document.querySelectorAll('.db-stk li').length) === Math.min(5, bas) : await has('#db-stk-t'), 'stock à surveiller (' + bas + ')');
    t(!(await has('#db-lp-t')) && !(await has('[data-a="dblp"]')), 'pas de carte « Livre de police » au tableau de bord');
  });

  await step('graphique : Barres et Lignes, chiffres, info-bulle', async () => {
    await go('nlebrun', { v: 'm', g: 'LYN', t: 'dash' });
    t(await page.evaluate(() => document.querySelectorAll('.db-graph .bc').length) === 12 && await has('.db-graph .bc .bt i'), 'barres : douze mois');
    await page.selectOption('.db-graph select[data-c="grmtype"]', 'lignes'); await page.waitForTimeout(120);
    t(await has('.db-graph[data-type="lignes"] svg.db-ln polyline') && await page.evaluate(() => document.querySelectorAll('.db-graph .db-pt').length) === 12, 'lignes : la courbe et ses douze points');
    t(await page.evaluate(() => document.querySelector('.db-graph select').value) === 'lignes', 'le choix reste affiché');
    await page.hover('.db-graph .bc:nth-child(10)'); await page.waitForTimeout(80);
    t(await page.evaluate(() => { const x = document.querySelector('.db-graph .tip'); return !x.hidden && /\d.*€ HT/.test(x.textContent); }), 'info-bulle au survol');
    await click('.db-graph [data-a="grmvoir"]');
    t(await page.evaluate(() => document.querySelectorAll('.db-graph .pg-t tr').length) === 12, '« Voir les chiffres » : douze lignes');
    await page.selectOption('.db-graph select[data-c="grmtype"]', 'barres'); await page.waitForTimeout(120);
    t(await has('.db-graph[data-type="barres"] .bc .bt i') && !(await has('.db-graph svg.db-ln')), 'retour aux barres');
    await go('hperrin', { v: 'm', g: 'MTR', t: 'dash' });
    t(!(await has('.db-graph')), 'responsable sans la case : pas de graphique');
  });

  await step('vendeur : « Mes ventes », ses ventes seulement', async () => {
    await go('tgirard', { v: 'm', g: 'VIN', t: 'dash' });
    const tx = await txt();
    t(tx.includes('Mes ventes') && tx.includes('Vendeur de l’établissement') && tx.includes('Mes dernières ventes'), '« Mes ventes », « Mes dernières ventes »');
    t(!(await has('#db-enc-t')) && !(await has('.db-graph')), 'ni « Factures à encaisser » ni graphique');
    const nom = await page.evaluate(() => droitsEtab('0641', 'VIN').nom);
    t(await page.evaluate(nom => [...document.querySelectorAll('.db-card:has(#db-dv-t) .db-list .fi-lk')].every(a => { const M = etabData('0641', 'VIN'), x = M.docs.find(y => y.num === a.textContent); return x && x.par === nom; }), nom), 'ses propres ventes seulement (' + nom + ')');
  });

  await step('cabinet : n’entre plus dans l’établissement', async () => {
    await page.evaluate(async () => { await Pont.regarder('claire'); ouvrirLeClient('0641'); S.route.claire = { v: 'm', g: 'MTR', t: 'dash' }; render(); });
    t(await page.evaluate(() => S.route.claire.v === 'dos' && S.route.claire.t === 'vach'), 'le tableau de bord de l’établissement mène à « Ventes et achats » du client');
    t(!(await has('main .db')) && await has('main .cpt'), 'ni tableau de bord de l’établissement, ni raccourcis : la comptabilité seulement');
  });

  await step('téléphone : rien ne déborde', async () => {
    await page.setViewportSize({ width: 390, height: 844 });
    for (const [per, g] of [['nlebrun', 'LYN'], ['hperrin', 'MTR'], ['tgirard', 'VIN']]) {
      await go(per, { v: 'm', g, t: 'dash' }); await page.waitForTimeout(80);
      const w = await page.evaluate(() => document.documentElement.scrollWidth);
      t(w <= 390, per + ' : largeur ' + w);
    }
    await page.setViewportSize({ width: 1440, height: 900 });
  });

  console.log(ok.length + ' vérifications réussies');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
