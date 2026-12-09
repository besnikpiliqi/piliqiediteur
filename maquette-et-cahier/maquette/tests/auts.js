// Autorisations d'un compte d'établissement (module 1) : le panneau « Rôle et autorisations » lu à la base (toutes les
// cases valables de l'établissement), les modèles des rôles, les cases du propriétaire, la création d'un compte avec le
// modèle de son rôle, et les saisies forgées refusées par le serveur. Usage : node tests/auts.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2], 1440);
  const { page } = t, EQUIPE = code => ({ v: 'm', g: code, t: 'equipe' });
  /** Le code de l'établissement de H. Perrin, lu une fois connecté comme lui. */
  const codeDePerrin = async () => { await t.aller('hperrin', { v: 'acc' }); return page.evaluate(() => qui().mgs[0]); };
  const etat = () => page.evaluate(() => {
    const cases = [...document.querySelectorAll('#modal input[name="autorisations"]')];
    return {
      n: cases.length, cochees: cases.filter(c => c.checked).map(c => c.value).sort(), gelees: cases.filter(c => c.disabled).map(c => c.value).sort(),
      modeleVendeur: cases.filter(c => c.dataset.vendeur === 'true' && !c.disabled).map(c => c.value).sort(),
      modeleObservateur: cases.filter(c => c.dataset.observateur === 'true' && !c.disabled).map(c => c.value).sort(),
      resume: (document.querySelector('#modal .resume-autorisations') || { innerText: '' }).innerText.replace(/\s+/g, ' '),
    };
  });
  /** Le premier compte de l'équipe affichée qui n'est pas responsable. */
  const unVendeur = () => page.evaluate(() => [...document.querySelectorAll('.carte-membre')].find(c => !/Responsable/.test(c.innerText.split('\n').slice(0, 4).join(' '))).getAttribute('aria-label'));
  const ouvrirPanneau = async nom => { await t.clic(`.carte-membre[aria-label="${nom}"] [data-a="m1droits"]`); };
  const refus = (geste, donnees, jeton) => page.evaluate(async ([g, d, j]) => { const x = await serveur(g, d, j ? { jeton: j } : undefined); return x.ok ? 'ok' : x.refus.cle_message; }, [geste, donnees, jeton || null]);
  const CASES_DU_PROPRIETAIRE = ['charges.ajouter', 'documents.telecharger', 'tableau_de_bord.graphiques'];

  await t.step('responsable : le panneau d’un vendeur lit toutes les cases valables, les trois du propriétaire sont figées', async () => {
    const code = await codeDePerrin();
    await t.aller('hperrin', EQUIPE(code));
    await ouvrirPanneau(await unVendeur());
    const e = await etat();
    t.expect(e.n === 51, 'les cases valables de l’établissement : exactement 51 (' + e.n + ')');
    t.expect(JSON.stringify(e.gelees) === JSON.stringify(CASES_DU_PROPRIETAIRE), 'un responsable ne change pas les trois cases réservées au propriétaire (' + e.gelees + ')');
    t.expect(new RegExp('\\b' + e.cochees.length + ' sur ' + e.n + '\\b').test(e.resume), 'le compteur dit « ' + e.cochees.length + ' sur ' + e.n + ' » (' + e.resume + ')');
    t.expect(!(await t.existe('#modal label.tuile-choix:has(input[value="responsable"])')), 'un responsable ne nomme pas de responsable depuis le panneau');
  });

  await t.step('changer de rôle dans le panneau précoche le modèle, sans appel au serveur', async () => {
    const code = await codeDePerrin();
    await t.aller('hperrin', EQUIPE(code));
    await ouvrirPanneau(await unVendeur());
    const e = await etat();
    t.expect(await t.sansAppel(async () => { await t.clic('#modal label.tuile-choix:has(input[value="observateur"])'); }), 'choisir Observateur : zéro appel');
    const o = await etat();
    t.expect(JSON.stringify(o.cochees.filter(k => !e.gelees.includes(k))) === JSON.stringify(e.modeleObservateur), 'les cases cochées sont celles du modèle Observateur (' + e.modeleObservateur.length + ')');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal label.tuile-choix:has(input[value="vendeur"])'); }), 'choisir Vendeur : zéro appel');
    const v = await etat();
    t.expect(JSON.stringify(v.cochees.filter(k => !e.gelees.includes(k))) === JSON.stringify(e.modeleVendeur), 'les cases cochées sont celles du modèle Vendeur (' + e.modeleVendeur.length + ')');
    await t.clic('#modal [data-a="m1fermerfenetre"]');
  });

  await t.step('le panneau compte ses cases dans la page : domaine, groupe, écart avec le modèle, « Revenir au modèle »', async () => {
    const code = await codeDePerrin();
    await t.aller('hperrin', EQUIPE(code));
    await ouvrirPanneau(await unVendeur());
    t.expect(/Comme le modèle Vendeur/.test(await t.texte('#ecart-modele')) && await page.evaluate(() => document.getElementById('retour-modele').hidden), 'à l’ouverture : « Comme le modèle Vendeur », pas de « Revenir au modèle »');
    t.expect(await page.evaluate(() => ['Vente', 'Réservées au propriétaire'].every(titre => [...document.querySelectorAll('#modal .groupe-autorisations__titre')].some(h => h.textContent.trim() === titre))), 'les groupes « Vente » et « Réservées au propriétaire » sont à part');
    const avant = await page.evaluate(() => document.querySelector('#modal .ligne-autorisations [data-compte-domaine]').textContent);
    t.expect(await t.sansAppel(async () => { await t.clic('#modal label.puce-autorisation:has(input[value="client.archiver"])'); }), 'cocher une case : zéro appel');
    t.expect(/1 changement par rapport au modèle Vendeur/.test(await t.texte('#ecart-modele')) && !(await page.evaluate(() => document.getElementById('retour-modele').hidden)), 'un changement compté, « Revenir au modèle » visible');
    t.expect(await page.evaluate(() => document.querySelector('#modal .ligne-autorisations [data-compte-domaine]').textContent) !== avant, 'le compte du domaine suit la case (' + avant + ')');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal [data-a="m1retourmodele"]'); }), '« Revenir au modèle » : zéro appel');
    t.expect(/Comme le modèle Vendeur/.test(await t.texte('#ecart-modele')) && await page.evaluate(() => document.querySelector('#modal .ligne-autorisations [data-compte-domaine]').textContent) === avant, 'le modèle est revenu, les comptes aussi');
    await t.clic('#modal [data-a="m1fermerfenetre"]');
  });

  await t.step('la recherche ignore les accents et se vide', async () => {
    const code = await codeDePerrin();
    await t.aller('hperrin', EQUIPE(code));
    await ouvrirPanneau(await unVendeur());
    t.expect(await t.sansAppel(async () => { await page.fill('#modal [data-i="m1chercheautorisation"]', 'detaxe'); await page.waitForTimeout(100); }), 'chercher : zéro appel');
    const vues = await page.evaluate(() => [...document.querySelectorAll('#modal .ligne-autorisations')].filter(x => !x.hidden).length);
    const lignesVues = await page.evaluate(() => [...document.querySelectorAll('#modal .ligne-autorisations')].filter(x => !x.hidden).map(x => x.innerText.replace(/\s+/g, ' ').trim()));
    t.expect(vues === 1 && /détaxe/i.test(lignesVues[0]), '« detaxe » trouve exactement la ligne de détaxe, sans les accents (' + vues + ' : ' + lignesVues.join(' | ').slice(0, 120) + ')');
    await page.fill('#modal [data-i="m1chercheautorisation"]', '');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('#modal .ligne-autorisations')].every(x => !x.hidden)), 'recherche vidée : toutes les lignes reviennent');
    await t.clic('#modal [data-a="m1fermerfenetre"]');
  });

  await t.step('responsable : crée un observateur, qui reçoit le modèle Observateur', async () => {
    const code = await codeDePerrin();
    await t.aller('hperrin', EQUIPE(code));
    await t.clic('[data-a="m1comptenew"]');
    t.expect(await t.existe('#modal input[name="role"][value="vendeur"]') && await t.existe('#modal input[name="role"][value="observateur"]') && !(await t.existe('#modal input[name="role"][value="responsable"]')), 'un responsable ne crée pas de responsable');
    await t.remplir('#modal [name=nom]', 'C. Lambert'); await t.clic('#modal label.tuile-choix:has(input[value="observateur"])');
    await t.clic('#modal button[type=submit]');
    t.expect(await t.compter('.carte-membre[aria-label="C. Lambert"]') === 1, 'C. Lambert est dans l’équipe');
    await ouvrirPanneau('C. Lambert');
    const e = await etat();
    t.expect(JSON.stringify(e.cochees.filter(k => !e.gelees.includes(k))) === JSON.stringify(e.modeleObservateur), 'ses cases sont celles du modèle Observateur (' + e.modeleObservateur.length + ')');
    t.expect(!e.cochees.includes('facture.create') && !e.cochees.includes('paiement.creer'), 'un observateur ne vend ni n’encaisse');
  });

  await t.step('propriétaire : coche les cases réservées pour un responsable ; un vendeur n’a jamais les graphiques, même forcés', async () => {
    const code = await codeDePerrin();
    await t.aller('shaddad', EQUIPE(code));
    await ouvrirPanneau('H. Perrin');
    const r = await etat();
    t.expect(r.n === 51 && r.gelees.length === 48 && CASES_DU_PROPRIETAIRE.every(k => !r.gelees.includes(k)), 'pour un responsable, seules les trois cases réservées se modifient (' + r.gelees.length + ' figées sur ' + r.n + ')');
    await t.clic('#modal [data-a="m1fermerfenetre"]');
    const vendeur = await unVendeur();
    await ouvrirPanneau(vendeur);
    const v = await etat();
    t.expect(JSON.stringify(v.gelees) === JSON.stringify(['charges.ajouter', 'tableau_de_bord.graphiques']), 'pour un vendeur, le propriétaire coche toute case de la grille, sauf les graphiques et l’ajout des charges, que la base refuse à un vendeur : figées (' + v.gelees + ')');
    const uuid = await t.uuidDuCompte(vendeur), etab = await t.uuidDe(code);
    const reponse = await refus('autorisations.cocher', { compte: uuid, etablissement: etab, autorisations: ['client.view', 'tableau_de_bord.graphiques'] });
    t.expect(reponse === 'refus.autorisations.jamais_au_vendeur', 'graphiques forcés à un vendeur : refus du catalogue (' + reponse + ')');
    t.expect(await page.evaluate(u => { const compte = __piliqi.lire('users', { uuid: u })[0], a = __piliqi.lire('affectations', { user_id: compte.id })[0]; return __piliqi.lire('autorisations_affectations', { affectation_id: a.id, autorisation: 'tableau_de_bord.graphiques' }).length; }, uuid) === 0, 'rien n’a été enregistré');
  });

  await t.step('administrateur : modèle sans paramètres ni vente, par le geste de création', async () => {
    await t.aller('shaddad', { v: 'soc', t: 'roles' });
    await t.clic('[data-a="m1adminnew"]');
    t.expect(await t.existe('#modal input[name="acces"]') && !(await t.existe('#modal input[name="role"]')), 'créer un administrateur : le choix de l’accès, pas de choix de rôle');
    await t.clic('#modal [data-a="m1fermerfenetre"]');
  });

  t.bilan();
  await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
