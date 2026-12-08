// Les listes de l’établissement refaites sur le modèle de « Clients » : tuiles, segments, recherche, tri, pages, colonnes, droits
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  let ok = 0, ko = 0; const t = (c, m) => { if (c) ok++; else { ko++; console.log('ÉCHEC', m); } };
  await page.goto('file://' + file); await page.waitForTimeout(300);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; closeModal(); closePop(); render(); window.scrollTo(0, 0); }, [per, r]);
  const W = (n = 120) => page.waitForTimeout(n);
  const ev = (f, a) => page.evaluate(f, a);
  const lignes = id => ev(id => [...document.querySelectorAll('#liste-' + id + ' tbody tr')].map(tr => tr.dataset.id), id);
  const pied = id => ev(id => (document.querySelector('#liste-' + id + ' .cx-ft') || {}).innerText || '', id).then(s => s.replace(/\s+/g, ' '));
  const entetes = id => ev(id => [...document.querySelectorAll('#liste-' + id + ' thead th')].map(th => th.innerText.replace(/[↑↓↕]/g, '').trim()).filter(Boolean), id);

  /* les neuf listes s'affichent, avec leurs tuiles, leur barre et leur tableau */
  for (const [tt, id] of [['produits', 'produits'], ['services', 'services'], ['devis', 'devis'], ['factures', 'factures'], ['avoirs', 'avoirs'], ['paiements', 'paiements'], ['fournisseurs', 'fournisseurs'], ['achats', 'achats'], ['avf', 'avf'], ['clotures', 'clotures'], ['ereporting', 'ereporting']]) {
    await go('hperrin', { v: 'm', g: 'MTR', t: tt }); await W(60);
    const r = await ev(id => ({ tuiles: document.querySelectorAll('main .cx-tile').length, barre: !!document.querySelector('#lx-' + id + ' .cx-tb input[type=search]'), liste: !!document.querySelector('#liste-' + id), prop: !!document.querySelector('main .fi-prop') }), id);
    t(r.tuiles >= 2 && r.barre && r.liste && r.prop, tt + ' : tuiles, barre, tableau et note « Proposé » ' + JSON.stringify(r));
  }

  /* factures : tuiles, segments, statut, tri, pages, colonnes, recherche */
  await go('hperrin', { v: 'm', g: 'MTR', t: 'factures' }); await W();
  t(/Affichage de 1 à 25 sur \d+ résultats/.test(await pied('factures')) && (await lignes('factures')).length === 25, 'factures : 25 lignes par page');
  t(/Total TTC : [\d\s ]+,\d\d €/.test(await pied('factures')), 'factures : total TTC de la sélection');
  await page.click('main .cx-tile[data-v="retard"]'); await W();
  let st = await ev(() => { const { M } = ctxEtab(); return [...document.querySelectorAll('#liste-factures tbody tr')].map(tr => etatFact(M, M.docs.find(x => x.id === tr.dataset.id)).st); });
  t(st.length > 0 && st.every(s => s === 'retard'), 'tuile « En retard » : seulement les factures en retard ' + JSON.stringify(st));
  t(await ev(() => document.querySelector('main .cx-tile[data-v="retard"]').getAttribute('aria-pressed')) === 'true' && await ev(() => document.querySelector('#lx-factures select[data-k="f"]').value) === 'retard', 'la tuile et le menu « Statut » disent la même chose');
  await page.click('main .cx-tile[data-v="retard"]'); await W();
  t(await ev(() => !route().f), 'un second clic sur la tuile retire le filtre');
  await page.click('#lx-factures .cx-seg button[data-v="ticket"]'); await W();
  st = await ev(() => { const { M } = ctxEtab(); return [...document.querySelectorAll('#liste-factures tbody tr')].map(tr => M.docs.find(x => x.id === tr.dataset.id).ty); });
  t(st.length && st.every(x => x === 'ticket'), 'segment « Tickets » : seulement des tickets');
  await page.click('#lx-factures .cx-seg button[data-v=""]'); await W();
  await page.selectOption('#lx-factures select[data-k="f"]', 'brouillon'); await W();
  st = await ev(() => { const { M } = ctxEtab(); return [...document.querySelectorAll('#liste-factures tbody tr')].map(tr => M.docs.find(x => x.id === tr.dataset.id).st); });
  t(st.length && st.every(x => x === 'brouillon'), 'menu « Statut » : brouillons');
  await page.selectOption('#lx-factures select[data-k="f"]', ''); await W();
  await page.click('#liste-factures th button[data-k="ttc"]'); await W();
  let ttc = await ev(() => { const { M } = ctxEtab(); return [...document.querySelectorAll('#liste-factures tbody tr')].map(tr => M.docs.find(x => x.id === tr.dataset.id).ttc); });
  t(ttc.every((v, i) => !i || ttc[i - 1] >= v), 'tri par TTC : du plus grand au plus petit au premier clic');
  await page.click('#liste-factures th button[data-k="ttc"]'); await W();
  ttc = await ev(() => { const { M } = ctxEtab(); return [...document.querySelectorAll('#liste-factures tbody tr')].map(tr => M.docs.find(x => x.id === tr.dataset.id).ttc); });
  t(ttc.every((v, i) => !i || ttc[i - 1] <= v), 'tri par TTC : second clic, du plus petit au plus grand');
  t(await ev(() => document.querySelector('#liste-factures th[aria-sort="ascending"]') !== null), 'l’en-tête trié porte aria-sort');
  await page.click('#liste-factures .cx-pg button[data-p="2"]'); await W();
  t(/Affichage de 26 à 50/.test(await pied('factures')), 'page 2 : de 26 à 50');
  await page.selectOption('#liste-factures select[data-c="lxper"]', '50'); await W();
  t((await lignes('factures')).length === 50 && /Affichage de 1 à 50/.test(await pied('factures')), '50 par page, retour à la page 1');
  const nbPages = await ev(() => document.querySelectorAll('#liste-factures .cx-pg button[data-p]').length);
  t(nbPages <= 7, 'pagination compacte : ' + nbPages + ' boutons');
  t((await entetes('factures')).includes('RESTE DÛ') || (await entetes('factures')).includes('Reste dû'), 'colonne « Reste dû » affichée');
  await page.click('#lx-factures [data-a="lxcols"]'); await W();
  await page.uncheck('#pop input[data-k="reste"]'); await W();
  t(!(await entetes('factures')).some(h => /reste dû/i.test(h)), 'Colonnes : « Reste dû » masquée sans fermer le menu');
  t(await ev(() => !!document.querySelector('#pop input[data-k="reste"]')), 'le menu des colonnes reste ouvert');
  await page.check('#pop input[data-k="reste"]'); await page.keyboard.press('Escape'); await W();
  /* recherche : le tableau seul se redessine, le champ garde le curseur */
  const num = await ev(() => { const { M } = ctxEtab(); return M.docs.filter(x => x.ty === 'facture' && x.num)[0].num; });
  await page.click('#lx-factures input[data-i="lxq"]'); await page.keyboard.type(num.slice(-6));
  await W();
  t(await ev(() => document.activeElement && document.activeElement.dataset.i === 'lxq'), 'la recherche garde le curseur');
  t((await lignes('factures')).length >= 1 && await ev(n => [...document.querySelectorAll('#liste-factures tbody tr')].every(tr => tr.innerText.includes(n)), num.slice(-6)), 'la recherche trouve le numéro');
  await page.fill('#lx-factures input[data-i="lxq"]', 'zzzz introuvable'); await W();
  t(/Aucune facture ne correspond/.test(await ev(() => document.querySelector('#liste-factures').innerText)), 'rien ne correspond : un message et « Effacer »');
  await page.click('#liste-factures [data-a="lxvide"]'); await W();
  t((await lignes('factures')).length > 0 && await ev(() => document.querySelector('#lx-factures input[data-i="lxq"]').value === ''), '« Effacer la recherche et les filtres » remet la liste');
  /* « / » cherche ; un clic sur la ligne ouvre la facture */
  await page.click('main h1'); await page.keyboard.press('/'); await W(60);
  t(await ev(() => document.activeElement && document.activeElement.dataset.i === 'lxq'), '« / » met le curseur dans la recherche');
  await page.keyboard.press('Escape');
  const id0 = (await lignes('factures'))[0];
  await page.click(`#liste-factures tbody tr[data-id="${id0}"] td:nth-child(2)`); await W();
  t(await ev(() => route().t === 'factures' && !!route().x), 'un clic sur la ligne ouvre la facture');

  /* « Ventes à encaisser » : le filtre par défaut se change */
  await go('hperrin', { v: 'm', g: 'MTR', t: 'ventes' }); await W();
  t(await ev(() => document.querySelector('#lx-factures select[data-k="f"]').value) === 'encaisser', 'ventes : « À encaisser » par défaut');
  await page.selectOption('#lx-factures select[data-k="f"]', 'payee'); await W();
  t(await ev(() => document.querySelector('#lx-factures select[data-k="f"]').value) === 'payee', 'ventes : le statut se change');

  /* le vendeur : ses seules ventes, ni « Vendeur » ni « Créée par » */
  await go('tgirard', { v: 'm', g: 'VIN', t: 'factures' }); await W();
  const r1 = await ev(() => { const { M } = ctxEtab(); return { autres: [...document.querySelectorAll('#liste-factures tbody tr')].filter(tr => M.docs.find(x => x.id === tr.dataset.id).par !== 'T. Girard').length, vendeur: !!document.querySelector('#lx-factures select[data-k="par"]'), info: !!document.querySelector('main .lx-info') }; });
  t(r1.autres === 0 && !r1.vendeur && r1.info, 'vendeur : ses ventes, sans menu « Vendeur », avec la phrase sur les droits ' + JSON.stringify(r1));
  t(!(await entetes('factures')).some(h => /créée par/i.test(h)), 'vendeur : « Créée par » masquée par défaut');
  await go('hperrin', { v: 'm', g: 'MTR', t: 'factures' }); await W();
  t(await ev(() => !!document.querySelector('#lx-factures select[data-k="par"]')), 'responsable : menu « Vendeur »');

  /* produits : marge pour le responsable, pas pour le vendeur ; stock bas */
  await go('hperrin', { v: 'm', g: 'MTR', t: 'produits' }); await W();
  t((await entetes('produits')).some(h => /marge ht/i.test(h)), 'responsable : colonne « Marge HT »');
  await page.click('main .cx-tile[data-v="bas"]'); await W();
  st = await ev(() => { const { M } = ctxEtab(); return [...document.querySelectorAll('#liste-produits tbody tr')].map(tr => etatStock(M.produits.find(p => p.id === tr.dataset.id))); });
  t(st.length && st.every(s => s === 'bas' || s === 'rupture'), 'tuile « À réapprovisionner » : stock bas ou rupture');
  await go('tgirard', { v: 'm', g: 'VIN', t: 'produits' }); await W();
  const r2 = await ev(() => ({ marge: [...document.querySelectorAll('#liste-produits thead th')].some(th => /marge/i.test(th.innerText)), crayon: !!document.querySelector('#liste-produits [title="Modifier"]'), valeur: [...document.querySelectorAll('main .cx-tile')].some(x => /Valeur du stock/.test(x.innerText)), nouveau: [...document.querySelectorAll('main .fi-hd .fi-btn')].some(x => /Nouveau produit/.test(x.innerText)) }));
  t(!r2.marge && !r2.crayon && !r2.valeur && !r2.nouveau, 'vendeur : ni marge, ni « Modifier », ni valeur du stock, ni « Nouveau produit » ' + JSON.stringify(r2));
  await go('tgirard', { v: 'm', g: 'VIN', t: 'services' }); await W();
  t(await ev(() => !document.querySelector('#liste-services tr[data-r]') && !document.querySelector('#liste-services [title="Modifier"]')), 'vendeur : les services se lisent sans s’ouvrir');

  /* fournisseurs : les archivés ; le lien du tableau de bord des achats */
  await go('hperrin', { v: 'm', g: 'MTR', t: 'fournisseurs' }); await W();
  await page.click('main .cx-tile[data-k="arch"]'); await W();
  t(/Aucun fournisseur archivé/.test(await ev(() => document.querySelector('#liste-fournisseurs').innerText)), 'tuile « Archivés » : aucun archivé, un message');
  await page.click('main .cx-tile[data-k=""]'); await W();
  t((await lignes('fournisseurs')).length > 0 && await ev(() => !route().arch), 'la première tuile remet tous les fournisseurs');
  await go('hperrin', { v: 'm', g: 'MTR', t: 'achats', f: 'piece' }); await W();
  t(await ev(() => document.querySelector('main .cx-tile[data-v="piece"]').getAttribute('aria-pressed')) === 'true', 'le lien « pièce manquante » arrive sur la tuile allumée');

  /* clôtures : la tuile des clôtures automatiques */
  await go('hperrin', { v: 'm', g: 'MTR', t: 'clotures' }); await W();
  await page.click('main .cx-tile[data-v="auto"]'); await W();
  st = await ev(() => [...document.querySelectorAll('#liste-clotures tbody tr')].map(tr => tr.innerText));
  t(st.every(x => /Automatique/.test(x)), 'clôtures : la tuile « automatiques » ne garde que celles de minuit');
  /* paiements : la tuile « Aujourd'hui » et le total */
  await go('hperrin', { v: 'm', g: 'MTR', t: 'paiements' }); await W();
  await page.click('main .cx-tile[data-v="jour"]'); await W();
  st = await ev(() => { const { M } = ctxEtab(); return [...document.querySelectorAll('#liste-paiements tbody tr')].map(tr => M.pays.find(p => p.id === tr.dataset.id).at); });
  t(st.every(a => a === '2027-12-03'), 'tuile « Aujourd’hui » : les paiements du jour');

  /* le cabinet n'entre plus dans l’établissement : la liste des factures mène à « Ventes et achats » du client */
  await ev(async () => { localStorage.clear(); S = initState(); S.tourOpen = false; ouvrirLeClient('0641'); await Pont.regarder('claire'); S.route.claire = { v: 'm', g: 'MTR', t: 'factures' }; render(); });
  await W(200);
  t(await ev(() => S.route.claire.v === 'dos' && S.route.claire.t === 'vach' && !document.querySelector('#liste-factures') && !!document.querySelector('.cpt')), 'cabinet : la liste des factures de l’établissement mène à « Ventes et achats »');

  /* téléphone : rien ne déborde */
  await page.setViewportSize({ width: 390, height: 844 });
  await ev(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  for (const tt of ['factures', 'produits', 'paiements', 'achats']) {
    await go('hperrin', { v: 'm', g: 'MTR', t: tt }); await W(80);
    t(await ev(() => document.documentElement.scrollWidth <= innerWidth + 1), 'téléphone : ' + tt + ' ne déborde pas');
    const c = await ev(id => { const tw = document.querySelector('#liste-' + id + ' .cx-tw'), tds = [...document.querySelectorAll('#liste-' + id + ' tbody tr:first-child td')]; return { scroll: tw.scrollWidth - tw.clientWidth, grid: getComputedStyle(tds[1]).display, lab: getComputedStyle(tds[1], '::before').content, dehors: tds.filter(td => td.getBoundingClientRect().right > innerWidth + 1).length }; }, tt);
    t(c.scroll <= 1 && c.grid === 'grid' && /\w/.test(c.lab) && !c.dehors, 'téléphone : ' + tt + ' en cartes, chaque valeur avec son libellé, rien de caché ' + JSON.stringify(c));
  }
  await go('hperrin', { v: 'm', g: 'MTR', t: 'factures' }); await W(80);
  t(await ev(() => [...document.querySelectorAll('#liste-factures thead th')].filter(th => getComputedStyle(th).display !== 'none').every(th => th.querySelector('[data-a="lxtri"]'))), 'téléphone : le tri reste, en pastilles');
  await page.click('#liste-factures thead [data-a="lxtri"][data-k="ttc"]'); await W(80);
  t(await ev(() => (S.route.hperrin || {}).tri === 'ttc'), 'téléphone : trier par TTC');
  console.log(`listes : ${ok} OK, ${ko} échecs`); console.log(ko || errs.length ? 'ERREURS\n' + [...errs, ko + ' échecs'].join('\n') : 'aucune erreur');
  await b.close();
  process.exit(ko || errs.length ? 1 : 0);
})();
