// Autorisations d'un compte d’établissement : toutes celles de PILIQI, modèles des rôles, groupes, recherche, gestes de la grille
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 1440, height: 1400 } });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  await page.goto('file://' + file); await page.waitForTimeout(300);
  const t = (c, m) => (c ? ok : errs).push((c ? '' : 'ÉCHEC : ') + m);
  const step = async (nom, fn) => { try { await fn(); } catch (e) { errs.push(nom + ' : ' + e.message); } };
  const ouvrir = async (per, r, a) => { await page.evaluate(([per, r]) => { closeModal(); localStorage.clear(); S = initState(); S.tourOpen = false; S.per = per; S.route[per] = r; render(); }, [per, r]); await page.click(`main [data-a="${a}"]`); await page.waitForTimeout(150); };
  const etat = () => page.evaluate(() => { const xs = [...document.querySelectorAll('#modal .aut-body input[data-c="autchk"]')]; return { n: xs.length, on: xs.filter(x => x.checked).map(x => x.dataset.p).sort(), prop: [...document.querySelectorAll('#modal .aut-prop input')].filter(x => !x.closest('[hidden]')).map(x => x.dataset.p), bodyVu: !document.querySelector('#modal .aut-body').hidden }; });
  const VEND = ['client.view', 'client.create', 'client.update', 'produit.view', 'service.view', 'devis.view', 'devis.create', 'devis.update', 'devis.envoyer', 'facture.view', 'facture.create', 'facture.emettre', 'facture.envoyer', 'facture.justifier', 'paiement.view', 'paiement.creer'].sort();
  const OBS = ['client.view', 'fournisseur.view', 'produit.view', 'service.view', 'devis.view', 'facture.view', 'facture_achat.view', 'avoir_fournisseur.view'].sort();
  const MTR = { v: 'm', g: 'MTR', t: 'equipe' };

  await step('responsable : créer un compte', async () => {
    await ouvrir('hperrin', MTR, 'eqcree');
    let e = await etat();
    t(e.n === 47, 'les 47 cases de PILIQI hors celles du propriétaire (' + e.n + ')');
    t(JSON.stringify(e.on) === JSON.stringify(VEND), 'modèle Vendeur de PILIQI précoché (' + e.on.length + ')');
    t(e.prop.length === 0 && !(await page.$('#modal .aut-prop')), 'pas de cases réservées au propriétaire pour un responsable');
    t(!(await page.$('#modal [data-c="autrole"][value="resp"]')), 'un responsable ne crée pas de responsable');
    t(/16<\/b>\ssur\s47/.test(await page.innerHTML('#modal .aut-n')), 'compteur : 16 sur 47');
    await page.check('#modal [data-c="autrole"][value="obs"]'); e = await etat();
    t(JSON.stringify(e.on) === JSON.stringify(OBS), 'changer de rôle précoche le modèle Observateur');
    t(await page.isHidden('#modal [data-a="autmodele"]'), 'pas de « Revenir au modèle » sans changement');
    await page.check('#modal [data-p="paiement.view"]');
    { const tx = await page.innerText('#modal .aut-diff'), vu = await page.isVisible('#modal [data-a="autmodele"]'); t(/1\schangement/.test(tx) && vu, 'un changement compté, « Revenir au modèle » visible (' + tx + ' / ' + vu + ')'); }
    t(await page.evaluate(() => document.querySelector('#modal [data-p="paiement.view"]').closest('label').classList.contains('diff')), 'la case changée est marquée');
    await page.click('#modal [data-a="autmodele"]'); e = await etat();
    t(JSON.stringify(e.on) === JSON.stringify(OBS), 'Revenir au modèle');
    await page.click('#modal [data-a="autcol"][data-col="arch"]'); e = await etat();
    t(['client.archiver', 'produit.archiver', 'fournisseur.archiver'].every(k => e.on.includes(k)), 'la colonne Archiver se coche d’un clic');
    await page.click('#modal [data-a="autcol"][data-col="arch"]'); e = await etat();
    t(!e.on.some(k => k.endsWith('.archiver')), 'et se décoche d’un second clic');
    await page.check('#modal tr[data-row="fact"] [data-c="autrow"]'); e = await etat();
    t(['facture.view', 'facture.view_toutes', 'facture.envoyer', 'facture.justifier'].every(k => e.on.includes(k)), 'la ligne Factures se coche en entier');
    await page.fill('#modal [data-i="autq"]', 'detaxe');
    const vues = await page.evaluate(() => [...document.querySelectorAll('#modal tr[data-row]')].filter(x => !x.hidden).map(x => x.dataset.row));
    t(vues.join() === 'fact', 'la recherche ignore les accents : « detaxe » trouve Factures (' + vues + ')');
    await page.fill('#modal [data-i="autq"]', 'zzz');
    t(await page.isVisible('#modal .aut-vide'), 'aucune autorisation : message');
    await page.fill('#modal [data-i="autq"]', '');
    await page.fill('#modal [name="n"]', 'C. Lambert');
    await page.click('#modal button[type=submit]'); await page.waitForTimeout(150);
    const m = await page.evaluate(() => membres('0641').find(x => x.n === 'C. Lambert'));
    t(m && m.rm === 'obs' && m.mg === 'MTR', 'compte d’observateur créé à Montreuil');
    t(m && m.auts.includes('Factures : voir celles de toute l’équipe') && m.auts.includes('Factures d’achat : voir') && m.auts.length === OBS.length + 3, 'ses autorisations enregistrées (' + (m && m.auts.length) + ')');
  });

  await step('propriétaire : cases réservées et responsable', async () => {
    await ouvrir('shaddad', MTR, 'eqcree');
    let e = await etat();
    t(JSON.stringify(e.prop) === '["documents.telecharger"]', 'pour un vendeur, seul le téléchargement est réservé au propriétaire (' + e.prop + ')');
    await page.check('#modal [data-c="autrole"][value="resp"]'); e = await etat();
    t(!e.bodyVu && await page.isVisible('#modal .aut-resp'), 'responsable : pas de case, une phrase le dit');
    t(e.prop.length === 3, 'responsable : les trois cases réservées au propriétaire');
    await page.check('#modal .aut-prop [data-p="tableau_de_bord.graphiques"]');
    await page.fill('#modal [name="n"]', 'G. Henry'); await page.click('#modal button[type=submit]'); await page.waitForTimeout(150);
    const m = await page.evaluate(() => membres('0641').find(x => x.n === 'G. Henry'));
    t(m && m.rm === 'resp' && JSON.stringify(m.auts) === '["Tableau de bord : voir les graphiques"]', 'responsable créé avec les seuls graphiques');
    /* une requête forgée : les graphiques à un vendeur sont refusés */
    await ouvrir('shaddad', MTR, 'eqcree');
    await page.evaluate(() => { const x = document.querySelector('#modal .aut-prop [data-p="tableau_de_bord.graphiques"]'); x.closest('[hidden]').hidden = false; x.checked = true; });
    await page.fill('#modal [name="n"]', 'P. Forge'); await page.click('#modal button[type=submit]'); await page.waitForTimeout(150);
    const v = await page.evaluate(() => membres('0641').find(x => x.n === 'P. Forge'));
    t(v && !v.auts.includes('Tableau de bord : voir les graphiques'), 'jamais les graphiques à un vendeur, même forcés');
  });

  await step('rôle et autorisations d’un vendeur existant', async () => {
    await ouvrir('hperrin', MTR, 'eqrole');
    const e = await etat();
    t(e.n === 47 && e.on.length > 0, 'la fenêtre reprend ses cases (' + e.on.length + ')');
  });

  await step('administrateur : ses autorisations d’établissement', async () => {
    await page.evaluate(() => { closeModal(); localStorage.clear(); S = initState(); S.tourOpen = false; S.per = 'shaddad'; S.route.shaddad = { v: 'soc', t: 'membres' }; render(); });
    await page.evaluate(() => A.admcree()); await page.waitForTimeout(150);
    const e = await etat();
    t(e.on.length === 42 && !e.on.includes('parametres.gerer') && !e.on.some(k => ['facture.create', 'facture.emettre', 'paiement.creer', 'stock.vendre_sans_stock'].includes(k)), 'modèle de l’administrateur : 42 cases, ni paramètres ni vente (' + e.on.length + ')');
    t(e.prop.length === 3 && !(await page.$('#modal [data-c="autrole"]')), 'les trois réservées, pas de choix de rôle');
  });

  console.log(ok.length + ' vérifications réussies');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
})();
