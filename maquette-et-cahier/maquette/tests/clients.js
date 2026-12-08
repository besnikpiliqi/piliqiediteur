// Clients de l’établissement, cliqués comme une personne : liste, compteurs, recherche, sélection, fiche en onglets, créer, modifier, VIES, archiver, droits.
const { chromium } = require('playwright');
(async () => {
  const [file, outdir] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(400);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; S.tourOpen = false; closeModal(); closePop(); document.querySelectorAll('.toast').forEach(t => t.remove()); render(); }, [per, r]);
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await page.waitForTimeout(150); };
  const toast = () => page.evaluate(() => [...document.querySelectorAll('.toast')].map(t => t.innerText.replace(/\s+/g, ' ')).pop() || '');
  const main = () => page.evaluate(() => document.querySelector('main').innerText);
  const rows = () => page.evaluate(() => [...document.querySelectorAll('#cx-liste tbody tr')].map(tr => tr.dataset.id));
  const route = () => page.evaluate(() => route());
  const expect = (cond, msg) => { if (cond) ok.push(msg); else errs.push('ÉCHEC : ' + msg); };
  const step = async (nom, fn) => { try { await fn(); } catch (e) { errs.push(nom + ' : ' + e.message); } };
  const R = (t, o = {}) => Object.assign({ v: 'm', g: 'MTR', t }, o);
  const clients = () => page.evaluate(() => etabData('0641', 'MTR').clients.map(c => ({ id: c.id, nom: c.nom, arch: c.arch, type: c.type, siren: c.siren, numtva: c.numtva, vies: (c.vies || []).length, fr: c.fr, pays: c.pays, delai: c.delai })));

  await step('liste', async () => {
    await go('hperrin', R('clients'));
    const tx = await main();
    expect(/Clients/.test(tx) && /À encaisser/.test(tx) && /En retard/.test(tx) && /Crédit d’avoir/.test(tx), 'liste : 4 compteurs');
    const all = await clients(), vis = await rows();
    expect(vis.length === Math.min(25, all.filter(c => !c.arch).length), 'liste : clients actifs affichés (' + vis.length + ')');
    expect(!(await page.evaluate(() => [...document.querySelectorAll('#cx-liste .cx-nm')].some(x => /comptoir/i.test(x.textContent)))), 'liste : pas de client comptoir');
    expect(vis.includes('clue'), 'liste : le client belge y est');
  });
  await step('filtres', async () => {
    await go('hperrin', R('clients'));
    await click('.cx-seg [data-v="pro"]');
    let r = await route(); expect(r.f === 'pro', 'filtre Professionnels dans la route');
    const types = await page.evaluate(() => [...document.querySelectorAll('#cx-liste tbody tr')].map(tr => tr.querySelector('.cx-tag').textContent));
    expect(types.length && types.every(t => t === 'Professionnel'), 'filtre : seulement des professionnels');
    await click('.cx-tile[data-v="du"]'); r = await route(); expect(r.vue === 'du', 'tuile À encaisser filtre');
    const chip = await page.$('.cx-chip'); expect(!!chip, 'puce du filtre affichée');
    await click('.cx-chip button'); r = await route(); expect(!r.vue, 'puce retirée');
    await page.fill('.cx-srch input', 'bruxelles'); await page.waitForTimeout(150);
    let v = await rows(); expect(v.length === 1 && v[0] === 'clue', 'recherche par ville : ' + v.join(','));
    const focus = await page.evaluate(() => document.activeElement && document.activeElement.dataset.i); expect(focus === 'clq', 'la recherche garde le focus');
    await page.fill('.cx-srch input', 'BE 0412.345.678'); await page.waitForTimeout(150);
    v = await rows(); expect(v.length === 0 || v[0] === 'clue', 'recherche TVA avec séparateurs : ' + v.join(','));
    await page.fill('.cx-srch input', 'zzzzz'); await page.waitForTimeout(150);
    expect(/Aucun client ne correspond/.test(await main()), 'état vide filtré');
    await click('[data-a="clvide"]'); r = await route(); v = await rows();
    expect(!r.f && v.length > 1, 'effacer : filtres et recherche remis à zéro');
  });
  await step('tri et colonnes', async () => {
    await go('hperrin', R('clients'));
    await click('th [data-a="cltri"][data-k="du"]'); let r = await route(); expect(r.tri === 'du' && !r.sens, 'tri À encaisser croissant');
    await click('th [data-a="cltri"][data-k="du"]'); r = await route(); expect(r.sens === 'desc', 'tri décroissant');
    await click('[data-a="clcols"]'); await click('#pop input[data-k="cree"]');
    const th = await page.evaluate(() => [...document.querySelectorAll('#cx-liste thead th')].map(t => t.innerText.trim()));
    expect(th.some(t => /Créé le/i.test(t)), 'colonne « Créé le » ajoutée');
    await page.evaluate(() => { clCols.cree = false; closePop(); });
  });
  await step('sélection et archivage en masse', async () => {
    await go('hperrin', R('clients'));
    const v = await rows();
    await click(`input[data-c="clsel"][data-id="${v[0]}"]`); await click(`input[data-c="clsel"][data-id="${v[1]}"]`);
    expect(/2 clients sélectionnés/.test(await main()), 'barre : 2 sélectionnés');
    await click('[data-a="clbarch"]');
    expect((await page.evaluate(() => document.querySelector('#modal h2').textContent)) === 'Archiver les clients sélectionnés', 'fenêtre d’archivage en masse');
    await click('#modal button[type=submit]');
    expect((await toast()) === 'Archivés', 'notification Archivés');
    const c = await clients(); expect(c.find(x => x.id === v[0]).arch && c.find(x => x.id === v[1]).arch, 'les deux archivés');
    const apres = await rows(); expect(!apres.includes(v[0]), 'archivés retirés de la liste');
    await page.selectOption('select[data-c="clarchf"]', 'seul'); await page.waitForTimeout(150);
    const arch = await rows(); expect(arch.includes(v[0]) && arch.includes(v[1]), 'filtre Seulement les archivés');
    await click(`[data-a="clmenu"][data-id="${v[0]}"]`); await click('#pop [data-a="clarch"]');
    expect((await page.evaluate(() => document.querySelector('#modal h2').textContent)) === 'Restaurer client', 'fenêtre Restaurer client');
    await click('#modal button[type=submit]'); expect((await toast()) === 'Restauré', 'notification Restauré');
    await page.evaluate(id => { etabData('0641', 'MTR').clients.find(c => c.id === id).arch = false; }, v[1]);
  });
  await step('fiche', async () => {
    await go('hperrin', R('clients'));
    await click('.cx-nm'); let r = await route(); expect(!!r.x && !r.e, 'nom → fiche');
    let tx = await main(); expect(/Synthèse/.test(tx) && /Documents/.test(tx) && /Facturé en 2027/.test(tx), 'fiche : onglets et tuiles');
    await click('.cx-tabs button:nth-child(2)'); tx = await main(); expect(/Identité/.test(tx) && /Paiement et notes/.test(tx), 'onglet Fiche');
    await click('.cx-tabs button:nth-child(3)'); tx = await main(); expect(/Factures/.test(tx) && /Paiements/.test(tx), 'onglet Documents');
    await click('.cx-seg [aria-pressed="false"]'); r = await route(); expect(!!r.k, 'segment des documents : ' + r.k);
    await go('hperrin', R('clients', { x: 'clue' }));
    tx = await main(); expect(/VIES/.test(tx) && /TVA BE0412345678/.test(tx), 'client belge : TVA et onglet VIES');
    await click('.cx-tabs button:nth-child(4)'); tx = await main(); expect(/WAPIAAAAW0SEMIS/.test(tx) && /valide sur VIES/.test(tx), 'onglet VIES : consultation');
    await click('.cx-card [data-a="clvies"]'); expect(/N° de TVA BE0412345678 valide sur VIES/.test(await toast()), 'Vérifier sur VIES : notification');
    expect((await clients()).find(c => c.id === 'clue').vies === 2, 'VIES : vérification gardée');
  });
  await step('créer : erreurs en direct', async () => {
    await go('hperrin', R('clients'));
    await click('main [data-a="clnew"]'); let r = await route(); expect(r.x === 'new', 'Nouveau client → page Créer');
    const h = await page.evaluate(() => [...document.querySelectorAll('main [data-pro]')].every(x => x.hidden)); expect(h, 'particulier : champs pro cachés');
    await click('main form[data-f="clsave"] button[type=submit]');
    expect((await page.textContent('[data-er="nom"]')) === 'Le champ nom est obligatoire.', 'nom obligatoire');
    const foc = await page.evaluate(() => document.activeElement.name); expect(foc === 'nom', 'focus sur le premier champ en erreur');
    await page.fill('#cx-nom', 'Atelier Test'); await page.waitForTimeout(80);
    expect((await page.textContent('[data-er="nom"]')) === '', 'erreur effacée en tapant');
    await page.check('input[name=type][value=pro]'); await page.waitForTimeout(80);
    const vis = await page.evaluate(() => !document.querySelector('#cx-siren').closest('.cx-f').hidden && document.querySelector('#cx-autreid').closest('.cx-f').hidden); expect(vis, 'pro en France : SIREN visible, autre identifiant caché');
    await page.fill('#cx-siren', '123'); await page.press('#cx-siren', 'Tab'); await page.waitForTimeout(80);
    expect((await page.textContent('[data-er="siren"]')) === 'Le SIREN compte 9 chiffres, sans espace.', 'SIREN : 9 chiffres');
    expect(/1 erreur/.test(await page.textContent('#cx-som')), 'sommaire : 1 erreur');
    await page.fill('#cx-siren', '552100554'); await page.press('#cx-siren', 'Tab'); await page.waitForTimeout(80);
    expect(/SIREN 552 100 554/.test(await page.textContent('#cx-apercu')), 'aperçu : SIREN');
    await page.fill('#cx-pays', 'BE'); await page.press('#cx-pays', 'Tab'); await page.waitForTimeout(80);
    const etr = await page.evaluate(() => ({ fr: document.querySelector('input[name=fr]').checked, dis: document.querySelector('input[name=fr]').disabled, autre: !document.querySelector('#cx-autreid').closest('.cx-f').hidden })); expect(!etr.fr && !etr.dis && etr.autre, 'pays BE : établi en France non, autre identifiant visible');
    await page.fill('#cx-numtva', 'be 0999.999.999'); await page.press('#cx-numtva', 'Tab'); await page.waitForTimeout(80);
    expect(/N° TVA BE0999999999/.test(await page.textContent('#cx-apercu')), 'aperçu : TVA normalisée');
    await page.fill('#cx-email', 'achats@ateliermobile.example'); await page.press('#cx-email', 'Tab'); await page.waitForTimeout(80);
    expect(/Ce client existe peut-être déjà/.test(await page.textContent('#cx-doublon')), 'alerte de doublon (même e-mail)');
    await page.fill('#cx-email', 'test@atelier.example'); await page.fill('#cx-delai', '400'); await page.press('#cx-delai', 'Tab'); await page.waitForTimeout(80);
    expect((await page.textContent('[data-er="delai"]')) === 'Le champ délai de paiement (jours) doit être inférieur ou égal à 365.', 'délai > 365 refusé');
    await page.fill('#cx-delai', '45'); await page.waitForTimeout(80);
    await click('main form[data-f="clsave"] button[type=submit]');
    expect((await toast()) === 'Créé', 'notification Créé');
    r = await route(); expect(r.t === 'clients' && !r.x, 'retour à la liste');
    const c = (await clients()).find(x => x.nom === 'Atelier Test');
    expect(c && c.type === 'pro' && c.pays === 'BE' && c.fr === false && c.numtva === 'BE0999999999' && c.delai === 45 && c.siren === '552100554', 'client enregistré : ' + JSON.stringify(c));
    const flash = await page.evaluate(id => !!document.querySelector(`#cx-liste tr.flash[data-id="${id}"]`), c && c.id); expect(flash, 'nouvelle ligne mise en évidence');
  });
  await step('créer & ajouter un autre', async () => {
    await go('hperrin', R('clients', { x: 'new' }));
    await page.fill('#cx-nom', 'Particulier Deux'); await click('[data-a="clencore"]');
    expect((await toast()) === 'Créé', 'Créer & Ajouter un autre : Créé');
    const r = await route(); const v = await page.inputValue('#cx-nom');
    expect(r.x === 'new' && v === '', 'formulaire vide, on reste');
  });
  await step('modifier', async () => {
    await go('hperrin', R('clients', { x: 'clue' }));
    await click('.cx-hero [data-a="go"][data-r*="\\"e\\":1"]');
    let r = await route(); expect(r.e == 1, 'Modifier → page');
    expect(await page.inputValue('#cx-nom') === 'Atelier Mobile Bruxelles SRL', 'champs remplis');
    await page.fill('#cx-numtva', 'BE0412345679'); await page.waitForTimeout(80);
    await click('.cx-hero [data-a="clvies"]'); expect(/Enregistrez d’abord le n° de TVA modifié/.test(await toast()), 'VIES : n° modifié non enregistré');
    await page.fill('#cx-numtva', 'BE0412345678'); await page.fill('#cx-ville', 'Ixelles'); await page.waitForTimeout(80);
    await click('main form[data-f="clsave"] button[type=submit]');
    expect((await toast()) === 'Sauvegardé', 'notification Sauvegardé'); r = await route(); expect(!r.x, 'retour à la liste');
    expect((await page.evaluate(() => etabData('0641', 'MTR').clients.find(c => c.id === 'clue').ville)) === 'Ixelles', 'ville modifiée');
    await go('hperrin', R('clients', { x: 'clue', e: 1 }));
    await click('.cx-hero [data-a="clarch"]'); await click('#modal button[type=submit]');
    expect((await toast()) === 'Client archivé', 'Archiver depuis Modifier'); r = await route(); expect(!r.x, 'puis retour à la liste');
    await go('hperrin', R('clients', { x: 'clue' }));
    tx = await main(); expect(/Ce client est archivé|archivé/.test(tx) && !/Nouvelle facture/.test(tx), 'fiche archivée : bandeau, pas de vente');
    await go('hperrin', R('clients', { x: 'clue', e: 1 })); expect(!(await page.$('main form[data-f="clsave"]')) && /Restaurer/.test(await main()), 'archivé : pas de formulaire, la fiche et « Restaurer »');
    await page.evaluate(() => { etabData('0641', 'MTR').clients.find(c => c.id === 'clue').arch = false; });
  });
  var tx;
  await step('vente depuis la fiche', async () => {
    await go('hperrin', R('clients', { x: 'clue' }));
    await click('.cx-hero [data-a="clvente"][data-k="devis"]');
    const r = await route(); expect(r.t === 'devis' && r.x === 'new', 'Nouveau devis → formulaire');
    tx = await main(); expect(/Atelier Mobile Bruxelles/.test(tx), 'le client est choisi dans le devis');
  });
  await step('création rapide à la caisse', async () => {
    await go('hperrin', R('caisse'));
    const btn = await page.$('[data-a="clnew"][data-from="caisse"]');
    if (!btn) { errs.push('caisse : pas de bouton de création rapide'); return; }
    await btn.click(); await page.waitForTimeout(150);
    await page.fill('#modal [name=nom]', 'Comptoir Rapide'); await click('#modal button[type=submit]');
    expect((await toast()) === 'Créé', 'caisse : Créé');
    const cl = await page.evaluate(() => { const M = etabData('0641', 'MTR'); const c = M.clients.find(x => x.id === panier(M).cl); return c && c.nom; }); expect(cl === 'Comptoir Rapide', 'caisse : client choisi dans le panier');
  });
  await step('vendeur', async () => {
    const g = await page.evaluate(() => 'VIN');
    await go('tgirard', { v: 'm', g, t: 'clients' });
    tx = await main();
    const st = await page.evaluate(() => ({ ck: !!document.querySelector('#cx-liste input[data-c="clsel"]'), edit: !!document.querySelector('#cx-liste [data-r*="\\"e\\":1"]'), nouveau: !!document.querySelector('main [data-a="clnew"]') }));
    expect(!st.ck && !st.edit && st.nouveau, 'vendeur : créer oui, modifier et archiver non ' + JSON.stringify(st));
  });
  await step('cabinet : plus de liste des clients de l’établissement', async () => {
    const res = await page.evaluate(async () => {
      await Pont.regarder('claire'); ouvrirLeClient('0641'); S.route[S.per] = { v: 'm', g: 'MTR', t: 'clients' }; closeModal(); render();
      const a = { r: S.route[S.per], liste: !!document.querySelector('#cx-liste') };
      S.route[S.per] = { v: 'm', g: 'MTR', t: 'clients', x: 'clue' }; render();
      return Object.assign(a, { r2: S.route[S.per], fiche: /Coordonnées|E-mail/.test(document.querySelector('main').innerText.split('Seulement les pièces')[0]) });
    });
    expect(res.r.v === 'dos' && res.r.t === 'vach' && !res.liste, 'cabinet : la liste des clients mène à « Ventes et achats » ' + JSON.stringify(res.r));
    expect(res.r2.v === 'dos' && !res.fiche, 'cabinet : la fiche d’un client de l’établissement ne s’ouvre pas');
    await page.evaluate(async () => { await Pont.regarder('hperrin'); S.route.hperrin = { v: 'm', g: 'MTR', t: 'clients' }; closeModal(); render(); });
  });
  if (outdir) {
    await page.evaluate(async () => { await Pont.regarder('hperrin'); S.route.hperrin = { v: 'm', g: 'MTR', t: 'clients' }; closeModal(); render(); });
  }
  console.log(ok.length + ' contrôles réussis'); if (errs.length) { console.log(errs.join('\n')); process.exitCode = 1; }
  await b.close();
})();
