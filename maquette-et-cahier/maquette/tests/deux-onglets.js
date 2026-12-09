// Deux onglets du même navigateur (la base est partagée par IndexedDB, la session est propre à chaque onglet) : un geste
// fait dans un onglet est vu par l'autre, deux personnes connectées dans deux onglets ne se mélangent pas, une carte
// périmée (le compte a été retiré dans l'autre onglet) donne un refus du catalogue sans erreur technique, et un jeton
// rejoué depuis l'autre onglet rend le résultat déjà enregistré sans créer un second compte (même contenu, même compte),
// ou est refusé (autre contenu, autre compte) ; une fenêtre d'autorisations ouverte avant un changement fait dans l'autre
// onglet est refusée avec le message du catalogue, sans rien écrire ni défaire (m9) ; de même la portée d'un
// administrateur, lue à l'ouverture de « Modifier la portée et les autorisations de société » et changée depuis dans
// l'autre onglet (défaut 7).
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
    /* L'autre compte est M. Joseph, responsable de Lyon : même société, même établissement, et la création d'un vendeur lui
       est permise à Lyon ; seul le jeton, déjà pris par C. Ferrand, le refuse (refus.jeton.autre_demande). */
    await allerB('mjoseph', EQUIPE('LYO'));
    const permis = await b.evaluate(u => Autorisations.gestesSurLEtablissement(u).includes('compte.creer.vendeur'), lyo);
    t.expect(permis, 'B : M. Joseph, responsable de Lyon, peut créer un vendeur à Lyon (compte.creer.vendeur proposé)');
    const autreCompte = await serveurDe(b, 'compte.creer', contenu, jeton);
    t.expect(!autreCompte.ok && autreCompte.cle === 'refus.jeton.autre_demande' && await nombre(b) === 1, 'B : le même jeton, même contenu, par M. Joseph, du même établissement et autorisé au même geste, est refusé par la règle du jeton (' + autreCompte.cle + ' : ' + autreCompte.texte.slice(0, 100) + ')');
    t.expect(await nombre(page) === 1, 'A : toujours un seul compte N. Essai après les trois rejeux');
  });

  await t.step('autorisations changées dans l’autre onglet : « Rôle et autorisations » et « Modifier la portée et les autorisations de société », ouvertes avant le changement, sont refusées avec le message du catalogue, sans rien écrire ni défaire (m9)', async () => {
    const message = await page.evaluate(() => Messages.texte('refus.autorisations.changees_depuis_l_ouverture', {}));
    const appels = () => page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste).join());
    const casesDe = (p, nom) => p.evaluate(n => {
      const u = __piliqi.lire('users').find(x => x.name === n), a = __piliqi.lire('affectations').filter(x => x.user_id === u.id).map(x => x.id);
      return __piliqi.lire('autorisations_affectations').filter(x => a.includes(x.affectation_id)).map(x => x.autorisation).sort();
    }, nom);
    const casesDeSociete = (p, nom) => p.evaluate(n => { const u = __piliqi.lire('users').find(x => x.name === n); return __piliqi.lire('autorisations_societe').filter(x => x.user_id === u.id).map(x => x.autorisation).sort(); }, nom);
    /* La base de A rattrape celle de B (BroadcastChannel) : relue jusqu'à 8 s. */
    const attendreLaBase = async (lire, attendu) => {
      const debut = Date.now();
      while (JSON.stringify(await lire()) !== JSON.stringify(attendu) && Date.now() - debut < 8000) await page.waitForTimeout(100);
      return JSON.stringify(await lire()) === JSON.stringify(attendu);
    };
    const carte = '.carte-membre[aria-label="D. Roux"]';

    /* « Rôle et autorisations » de D. Roux (vendeur de Lyon), ouverte dans A, puis une case cochée dans B. */
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.clic(carte + ' [data-a="m1droits"]');
    const lues = await casesDe(page, 'D. Roux');
    await allerB('cferrand', EQUIPE('LYO'));
    await clicB(carte + ' [data-a="m1droits"]');
    const cochee = await b.evaluate(() => { const c = document.querySelector('#modal input[name="autorisations"]:not([disabled]):not(:checked)'); return c ? c.value : null; });
    t.expect(cochee !== null && !lues.includes(cochee), 'B : une case libre à cocher (' + cochee + ')');
    await clicB(`#modal label.puce-autorisation:has(input[value="${cochee}"])`);
    await clicB('#bouton-cases');
    const apresB = [...lues, cochee].sort();
    t.expect(await b.evaluate(() => document.getElementById('modal').childElementCount === 0) && JSON.stringify(await casesDe(b, 'D. Roux')) === JSON.stringify(apresB), 'B : la case est cochée et enregistrée, la fenêtre se ferme');
    t.expect(await attendreLaBase(() => casesDe(page, 'D. Roux'), apresB), 'A : la base de A a rattrapé le geste de B');
    t.expect(await t.existe('#modal #f-m1droits'), 'A : la fenêtre ouverte avant le changement est toujours là');
    const decochee = await page.evaluate(c => { const x = [...document.querySelectorAll('#modal input[name="autorisations"]:not([disabled]):checked')].find(i => i.value !== c); return x ? x.value : null; }, cochee);
    await t.clic(`#modal label.puce-autorisation:has(input[value="${decochee}"])`);
    await t.remettre(); await t.clic('#bouton-cases');
    t.expect(await appels() === 'autorisations.cocher' && await t.texte('#alerte-droits') === message && await t.existe('#modal #f-m1droits'), 'A : « Enregistrer » est refusé dans l’alerte de la fenêtre, avec le message du catalogue, la fenêtre reste ouverte (' + await t.texte('#alerte-droits') + ')');
    t.expect(JSON.stringify(await casesDe(page, 'D. Roux')) === JSON.stringify(apresB), 'A : rien n’est écrit, la case cochée dans B n’est pas défaite (' + decochee + ' toujours cochée, ' + cochee + ' aussi)');
    await page.evaluate(() => closeModal());
    await t.clic(carte + ' [data-a="m1droits"]');
    t.expect(await page.evaluate(c => document.querySelector(`#modal input[name="autorisations"][value="${c}"]`).checked, cochee), 'A : rouverte, la fenêtre montre la case cochée dans B');
    await t.clic(`#modal label.puce-autorisation:has(input[value="${decochee}"])`);
    await t.remettre(); await t.clic('#bouton-cases');
    t.expect(await appels() === 'autorisations.cocher' && !(await t.existe('#modal #f-m1droits')) && JSON.stringify(await casesDe(page, 'D. Roux')) === JSON.stringify(apresB.filter(k => k !== decochee)), 'A : rouverte puis enregistrée, elle est acceptée (' + decochee + ' décochée, ' + cochee + ' gardée)');

    /* « Modifier la portée et les autorisations de société » de L. Ferrand, ouverte dans A, puis une case de société changée dans B. */
    const ferrand = await t.uuidDuCompte('L. Ferrand');
    await t.aller('cferrand', { v: 'soc', t: 'roles', x: ferrand });
    await t.clic('[data-a="m1adminmod"]');
    const societeLue = await casesDeSociete(page, 'L. Ferrand');
    await allerB('cferrand', { v: 'soc', t: 'roles', x: ferrand });
    await clicB('[data-a="m1adminmod"]');
    const changeeB = await b.evaluate(() => document.querySelector('#f-m1adminsociete input[name="societe"]:not(:checked)').value);
    await clicB(`#f-m1adminsociete input[name="societe"][value="${changeeB}"]`);
    await clicB('button[form="f-m1adminsociete"]');
    const societeB = [...societeLue, changeeB].sort();
    t.expect(JSON.stringify(await casesDeSociete(b, 'L. Ferrand')) === JSON.stringify(societeB), 'B : la case de société ' + changeeB + ' est cochée et enregistrée');
    t.expect(await attendreLaBase(() => casesDeSociete(page, 'L. Ferrand'), societeB), 'A : la base de A a rattrapé le geste de B');
    const changeeA = await page.evaluate(c => [...document.querySelectorAll('#f-m1adminsociete input[name="societe"]')].find(i => i.value !== c).value, changeeB);
    await t.clic(`#f-m1adminsociete input[name="societe"][value="${changeeA}"]`);
    await t.remettre(); await t.clic('button[form="f-m1adminsociete"]');
    t.expect(await appels() === 'autorisations.cocher' && await t.texte('#alerte-societe') === message && await t.existe('#modal #f-m1adminsociete'), 'A : « Enregistrer les autorisations de société » est refusé dans l’alerte, avec le message du catalogue (' + await t.texte('#alerte-societe') + ')');
    t.expect(JSON.stringify(await casesDeSociete(page, 'L. Ferrand')) === JSON.stringify(societeB), 'A : rien n’est écrit, la case de société cochée dans B n’est pas défaite');
    await page.evaluate(() => closeModal());
    await t.clic('[data-a="m1adminmod"]');
    t.expect(await page.evaluate(c => document.querySelector(`#f-m1adminsociete input[name="societe"][value="${c}"]`).checked, changeeB), 'A : rouverte, la fenêtre montre la case cochée dans B');
    await page.evaluate(() => closeModal());
    await b.evaluate(() => closeModal());
  });

  await t.step('portée changée dans l’autre onglet : « Enregistrer la portée » de « Modifier la portée et les autorisations de société », ouverte avant le changement, est refusée avec le message du catalogue, sans rien écrire ni défaire ; rouverte, la fenêtre montre la portée de l’autre onglet et l’enregistre (défaut 7)', async () => {
    const message = await page.evaluate(() => Messages.texte('refus.autorisations.changees_depuis_l_ouverture', {}));
    t.expect(message === 'Ces autorisations ont changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir leur état.', 'le message du catalogue (' + message + ')');
    const appels = () => page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste).join());
    /* La portée d'un compte dans la base d'un onglet : l'accès à tous, et les codes de ses établissements. */
    const porteeDe = (p, nom) => p.evaluate(n => {
      const u = __piliqi.lire('users').find(x => x.name === n), etabs = __piliqi.lire('etablissements'), aff = __piliqi.lire('affectations').filter(x => x.user_id === u.id);
      return { tous: aff.some(x => x.etablissement_id === null), etablissements: aff.filter(x => x.etablissement_id !== null).map(x => etabs.find(e => e.id === x.etablissement_id).code).sort() };
    }, nom);
    const auditsDe = p => p.evaluate(() => __piliqi.lire('journal_audit').filter(x => x.action === 'administrateur_modifie').length);
    const attendreLaBase = async (lire, attendu) => {
      const debut = Date.now();
      while (JSON.stringify(await lire()) !== JSON.stringify(attendu) && Date.now() - debut < 8000) await page.waitForTimeout(100);
      return JSON.stringify(await lire()) === JSON.stringify(attendu);
    };
    /* Ce que la fenêtre ouverte montre : le choix d'accès coché, et les codes des établissements cochés. */
    const fenetreMontre = () => page.evaluate(() => {
      const f = document.getElementById('f-m1adminportee'), etabs = Lire.ici('etablissements');
      return { tous: f.querySelector('input[name="acces"]:checked').value === 'tous', etablissements: [...f.querySelectorAll('input[name="etabs"]:checked')].map(i => etabs.find(e => e.uuid === i.value).code).sort() };
    });

    const ferrand = await t.uuidDuCompte('L. Ferrand');
    await t.aller('cferrand', { v: 'soc', t: 'roles', x: ferrand });
    await t.clic('[data-a="m1adminmod"]');
    const lue = await porteeDe(page, 'L. Ferrand');
    t.expect(JSON.stringify(lue) === JSON.stringify({ tous: false, etablissements: ['FDF'] }) && JSON.stringify(await fenetreMontre()) === JSON.stringify(lue), 'A : la fenêtre ouverte montre la portée de L. Ferrand, Fort-de-France seul (' + JSON.stringify(lue) + ')');
    t.expect(await page.evaluate(() => { const f = document.getElementById('f-m1adminportee'); return f.querySelector('input[name="tous_lu"]').value === '0' && [...f.querySelectorAll('input[name="etablissements_lus"]')].length === 1; }), 'A : la portée lue à l’ouverture est dans le formulaire (tous_lu, etablissements_lus)');

    /* B, dans son onglet, ajoute un établissement à la portée de L. Ferrand. */
    await allerB('cferrand', { v: 'soc', t: 'roles', x: ferrand });
    await clicB('[data-a="m1adminmod"]');
    const ajoute = await b.evaluate(() => { const i = document.querySelector('#f-m1adminportee input[name="etabs"]:not(:checked)'); return i === null ? null : Lire.ici('etablissements').find(e => e.uuid === i.value).code; });
    t.expect(ajoute !== null && ajoute !== 'FDF', 'B : un établissement à ajouter (' + ajoute + ')');
    await clicB('#f-m1adminportee input[name="etabs"]:not(:checked)');
    await clicB('button[form="f-m1adminportee"]');
    const porteeB = { tous: false, etablissements: ['FDF', ajoute].sort() };
    t.expect(await b.evaluate(() => document.getElementById('modal').childElementCount === 0) && JSON.stringify(await porteeDe(b, 'L. Ferrand')) === JSON.stringify(porteeB), 'B : la portée est enregistrée, la fenêtre se ferme (' + JSON.stringify(await porteeDe(b, 'L. Ferrand')) + ')');
    t.expect(await attendreLaBase(() => porteeDe(page, 'L. Ferrand'), porteeB), 'A : la base de A a rattrapé le geste de B');
    t.expect(await t.existe('#modal #f-m1adminportee'), 'A : la fenêtre ouverte avant le changement est toujours là');

    /* A enregistre l'accès à tous avec la portée lue avant le changement : refusé, rien n'est écrit. */
    const auditsAvant = await auditsDe(page);
    await t.clic('#f-m1adminportee input[name="acces"][value="tous"]');
    await t.remettre(); await t.clic('button[form="f-m1adminportee"]');
    t.expect(await appels() === 'administrateur.portee' && await t.texte('#alerte-portee') === message && await t.existe('#modal #f-m1adminportee'), 'A : « Enregistrer la portée » est refusé dans l’alerte de la fenêtre, avec le message du catalogue, la fenêtre reste ouverte (' + await t.texte('#alerte-portee') + ')');
    t.expect(JSON.stringify(await porteeDe(page, 'L. Ferrand')) === JSON.stringify(porteeB) && await auditsDe(page) === auditsAvant, 'A : rien n’est écrit, l’établissement ajouté dans B n’est pas retiré, aucune ligne au journal d’audit');

    /* Rouverte, la fenêtre montre la portée de B ; l'accès à tous y est alors accepté. */
    await page.evaluate(() => closeModal());
    await t.clic('[data-a="m1adminmod"]');
    t.expect(JSON.stringify(await fenetreMontre()) === JSON.stringify(porteeB), 'A : rouverte, la fenêtre montre la portée enregistrée dans B (' + JSON.stringify(await fenetreMontre()) + ')');
    await t.clic('#f-m1adminportee input[name="acces"][value="tous"]');
    await t.remettre(); await t.clic('button[form="f-m1adminportee"]');
    t.expect(await appels() === 'administrateur.portee' && !(await t.existe('#modal #f-m1adminportee')) && JSON.stringify(await porteeDe(page, 'L. Ferrand')) === JSON.stringify({ tous: true, etablissements: [] }) && await auditsDe(page) === auditsAvant + 1, 'A : rouverte puis enregistrée, l’accès à tous est accepté, avec sa ligne au journal d’audit');
    await b.evaluate(() => closeModal());
  });

  t.bilan();
  await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
