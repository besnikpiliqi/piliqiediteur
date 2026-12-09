// Deux onglets du même navigateur (la base est partagée par IndexedDB, la session est propre à chaque onglet) : un geste
// fait dans un onglet est vu par l'autre, deux personnes connectées dans deux onglets ne se mélangent pas, une carte
// périmée (le compte a été retiré dans l'autre onglet) donne un refus du catalogue sans erreur technique, et un jeton
// rejoué depuis l'autre onglet rend le résultat déjà enregistré sans créer un second compte (même contenu, même compte),
// ou est refusé (autre contenu, autre compte).
// Usage : node tests/deux-onglets.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const fichier = process.argv[2];
  const t = await ouvrir(fichier);
  const { page } = t;
  const EQUIPE = code => ({ v: 'm', g: code, t: 'equipe' });
  // L'autre onglet : une seconde page du même contexte (même IndexedDB, autre sessionStorage).
  const b = await t.contexte.newPage();
  b.on('pageerror', e => t.erreurs.push('onglet B, pageerror : ' + e.message));
  b.on('console', m => { if (m.type() === 'error') t.erreurs.push('onglet B, console : ' + m.text()); });
  await b.goto('file://' + fichier + '?test=1');
  await b.evaluate(() => Demonstration.prete());
  const attendreB = () => b.waitForFunction(() => !document.body.hasAttribute('data-occupe'), null, { timeout: 8000 });
  const allerB = async (cle, route) => { await b.evaluate(async ([cle, route]) => { await Pont.regarder(cle); S.route[cle] = route; S.tourOpen = false; closeModal(); render(); }, [cle, route]); await attendreB(); };
  const texteB = async (sel = 'main') => b.evaluate(s => (document.querySelector(s) || { innerText: '' }).innerText.replace(/\s+/g, ' ').trim(), sel);
  const clicB = async sel => { await b.click(sel, { timeout: 5000 }); await attendreB(); await b.waitForTimeout(60); };
  const compteDe = p => p.evaluate(() => Session.courante().compte);
  const serveurDe = (p, geste, donnees, jeton) => p.evaluate(async ([g, d, j]) => { const r = await serveur(g, d, j === null ? {} : { jeton: j }); return r.ok ? { ok: true, texte: r.confirmation ? Messages.texte(r.confirmation.cle_message, r.confirmation.parametres) : '' } : { ok: false, texte: Messages.texte(r.refus.cle_message, r.refus.parametres), cle: r.refus.cle_message }; }, [geste, donnees, jeton || null]);

  await t.aller('cferrand', EQUIPE('LYO'));
  await allerB('lfontaine', { v: 'soc', t: 'roles' });

  await t.step('deux personnes dans deux onglets : chacun garde son compte', async () => {
    const [a, c] = [await compteDe(page), await compteDe(b)];
    t.expect(a !== null && c !== null && a !== c, 'onglet A et onglet B : deux comptes connectés, différents');
    await t.aller('cferrand', EQUIPE('LYO'));
    t.expect(await compteDe(b) === c && await compteDe(page) === a, 'reconnecter A ne change pas le compte de B');
    t.expect(await b.evaluate(() => qui().role) !== await page.evaluate(() => qui().role), 'les deux onglets lisent deux rôles différents (propriétaire / administratrice)');
  });

  await t.step('un geste de A est vu par B, sans rien faire dans B (BroadcastChannel), et sur l’écran de B dès qu’il s’affiche de nouveau (B est alors le propriétaire, dans son autre onglet)', async () => {
    const avant = await b.evaluate(() => __piliqi.lire('journal_audit').length);
    const carte = '.carte-membre[aria-label="A. Vidal"]';
    await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-a="m1nommer"]');
    await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect(/Responsable/.test(await t.texte(carte)), 'A : A. Vidal est nommée responsable');
    await b.waitForFunction(n => __piliqi.lire('journal_audit').length > n, avant, { timeout: 8000 }).then(() => t.expect(true, 'B : la base de B a rattrapé le geste de A, sans rien faire dans B'), () => t.expect(false, 'B : la base de B n’a pas rattrapé le geste de A'));
    await allerB('cferrand', EQUIPE('LYO'));
    const carteB = await texteB('.carte-membre[aria-label="A. Vidal"]'); t.expect(/Responsable/.test(carteB), 'B : la carte d’A. Vidal dit « Responsable » à l’affichage suivant (' + carteB + ')');
  });

  await t.step('carte périmée : le compte a été retiré dans l’autre onglet, le geste de la carte donne un refus du catalogue', async () => {
    await allerB('cferrand', EQUIPE('LYO'));
    const carte = '.carte-membre[aria-label="A. Vidal"]';
    t.expect(await b.evaluate(c => !!document.querySelector(c + ' [data-geste="suspendre"]'), carte), 'B : la carte (non rafraîchie) propose « Suspendre »');
    await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-geste="retirer"]'); await t.clic('#modal button[type=submit]');
    t.expect(/Retiré/.test(await t.texte(carte)), 'A : A. Vidal est retirée');
    await b.waitForFunction(() => __piliqi.lire('users').some(u => u.name === 'A. Vidal' && u.statut === 'retire'), null, { timeout: 8000 }).catch(() => undefined);
    const erreursAvant = t.erreurs.length;
    await clicB(carte + ' .menu-gestes__bouton');
    await clicB(carte + ' [data-geste="suspendre"]');
    const fenetre = await b.evaluate(() => document.getElementById('modal').childElementCount > 0);
    let dit;
    if (fenetre) { await clicB('#modal button[type=submit]'); dit = (await texteB('#alerte-fenetre')) + ' | ' + await b.evaluate(() => [...document.querySelectorAll('#toasts .toast')].map(x => x.innerText.replace(/\s+/g, ' ')).join(' | ')); } else dit = (await texteB('main')) + ' | ' + await b.evaluate(() => [...document.querySelectorAll('#toasts .toast')].map(x => x.innerText.replace(/\s+/g, ' ')).join(' | '));
    const technique = await b.evaluate(() => Messages.texte('refus.base.structure', {}));
    t.expect(dit.replace(/[ |]/g, '').length > 0 && !dit.includes(technique) && t.erreurs.length === erreursAvant, 'B : la carte périmée donne une réponse du catalogue, jamais l’erreur technique (' + dit.slice(0, 160) + ')');
    t.expect(await b.evaluate(() => __piliqi.lire('users').filter(u => u.name === 'A. Vidal').every(u => u.statut === 'retire')), 'B : le compte retiré n’a pas été suspendu par la carte périmée');
    await b.evaluate(() => closeModal());
  });

  await t.step('jeton rejoué depuis l’autre onglet : même contenu, même compte → le résultat enregistré, aucun second compte ; autre contenu ou autre compte → refusé', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.clic('[data-a="m1comptenew"]');
    const jeton = await page.inputValue('#modal [name=jeton]');
    const lyo = await t.uuidDe('LYO');
    await t.remplir('#modal [name=nom]', 'N. Essai'); await t.clic('#modal label.tuile-choix:has(input[value="vendeur"])');
    await t.clic('#modal button[type=submit]');
    t.expect(/N\. Essai créé/.test(await t.toast()), 'A : N. Essai est créé (' + (await t.toast()).slice(0, 80) + ')');
    const nombre = p => p.evaluate(() => __piliqi.lire('users').filter(u => u.name === 'N. Essai').length);
    t.expect(await nombre(page) === 1, 'A : un seul compte N. Essai');
    await allerB('cferrand', EQUIPE('LYO'));
    const contenu = { role: 'vendeur', etablissement: lyo, nom: 'N. Essai' };
    const rejeu = await serveurDe(b, 'compte.creer', contenu, jeton);
    t.expect(rejeu.ok && await nombre(b) === 1, 'B : le même jeton et le même contenu, par le même compte, rendent le résultat enregistré sans second compte (' + rejeu.texte.slice(0, 80) + ')');
    const autre = await serveurDe(b, 'compte.creer', { ...contenu, nom: 'N. Autre' }, jeton);
    t.expect(!autre.ok && /jeton/.test(autre.cle) && await b.evaluate(() => __piliqi.lire('users').filter(u => u.name === 'N. Autre').length) === 0, 'B : le même jeton avec un autre contenu est refusé (' + autre.texte.slice(0, 100) + ')');
    await allerB('lfontaine', { v: 'soc', t: 'roles' });
    const autreCompte = await serveurDe(b, 'compte.creer', contenu, jeton);
    t.expect(!autreCompte.ok && await nombre(b) === 1, 'B : le même jeton par un autre compte est refusé (' + autreCompte.texte.slice(0, 100) + ')');
    t.expect(await nombre(page) === 1, 'A : toujours un seul compte N. Essai après les trois rejeux');
  });

  t.bilan();
  await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
