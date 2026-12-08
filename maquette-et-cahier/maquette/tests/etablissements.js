// Les établissements de la société (module 1), cliqués comme une personne : liste, création en quatre étapes, fiche,
// activités, retrait d'une activité, fermeture et réouverture, refus C2, C4 et C5 ; les gestes qui ne changent que
// l'affichage ne laissent aucun appel au serveur. Usage : node tests/etablissements.js piliqi-demo.html
const { ouvrir, MOT_DE_PASSE } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t, LISTE = { v: 'soc', t: 'etabs' };

  await t.step('liste : cinq cartes lues à la base, chiffres de LP-01, uuid et jamais d’id', async () => {
    await t.aller('cferrand', LISTE);
    t.expect(await t.compter('.carte-etab') === 5, 'liste : cinq établissements');
    const txt = await t.texte();
    t.expect(/Ouverts\s*4\s*sur 5 établissements/.test(txt) && /Fermés\s*1/.test(txt) && /Territoires\s*5\s*dont 3 sans TVA/.test(txt), 'liste : les quatre chiffres du haut');
    t.expect(/2 membres de l’équipe/.test(txt) && /0 membre de l’équipe/.test(txt), 'liste : « N membres de l’équipe »');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('.carte-etab')].every(c => /^[0-9a-f-]{36}$/.test(c.dataset.uuid) && !/\bid=|data-id=/.test(c.outerHTML))), 'liste : chaque carte se désigne par son uuid');
    t.expect(await page.evaluate(() => document.querySelector('.carte-etab').dataset.statut === 'ouvert' && document.querySelector('.carte-etab .code-etab').textContent === 'LYO'), 'liste : l’établissement principal d’abord');
  });

  await t.step('liste : filtres, recherche, menu « ⋯ » et bulle « i » sans appel au serveur', async () => {
    await t.aller('cferrand', LISTE);
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-f="statut"][data-v="ferme"]'); }), 'filtre « Fermés » : zéro appel au serveur');
    t.expect(await t.visibles('.carte-etab') === 1, 'filtre « Fermés » : une carte');
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-f="statut"][data-v=""]'); }), 'filtre « Tout » : zéro appel au serveur');
    t.expect(await t.sansAppel(async () => { await page.fill('.champ-recherche input', 'Gustavia'); await page.waitForTimeout(100); }), 'recherche : zéro appel au serveur');
    t.expect(await t.visibles('.carte-etab') === 1, 'recherche « Gustavia » : une carte');
    await page.fill('.champ-recherche input', '');
    t.expect(await t.sansAppel(async () => { await t.clic('.carte-etab .menu-gestes__bouton'); }), 'menu « ⋯ » : zéro appel au serveur');
  });

  await t.step('création : étapes sans appel, puis geste unique, avertissement de Guyane', async () => {
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]');
    t.expect(await t.compter('.tuile-sirene:not(.tuile-sirene--saisie)') === 2 && await t.compter('.tuile-sirene--saisie') === 1, 'création : deux établissements du répertoire Sirene disponibles, et la tuile « Saisir un NIC »');
    t.expect(await t.sansAppel(async () => { await t.clic('label.tuile-sirene:has(input[value="00053"])'); }), 'choisir dans le répertoire : zéro appel');
    t.expect(/Guyane/.test(await t.texte()) && /octroi de mer/.test(await t.texte()), 'création : territoire Guyane et avertissement de l’octroi de mer');
    t.expect(await page.inputValue('#champ-code') === 'CAY', 'création : code proposé CAY');
    t.expect(await t.sansAppel(async () => { await t.clic('.bulle-i__bouton'); }), 'bulle « i » : zéro appel au serveur');
    t.expect(await t.sansAppel(async () => { for (const v of [2, 3, 4]) await t.clic(`[data-a="m1etape"][data-vers="${v}"]`); }), 'les trois étapes suivantes : zéro appel');
    t.expect(/Récapitulatif/.test(await t.texte()) && /007 788 995 00053/.test(await t.texte()), 'récapitulatif : le SIRET');
    await t.remettre();
    await t.clic('[data-a="m1creer"]');
    const appels = await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste));
    t.expect(appels.length === 1 && appels[0] === 'etablissement.creer', 'création : un seul appel, etablissement.creer (' + appels + ')');
    t.expect(/Établissement Cayenne/.test(await t.texte()) && /Guyane/.test(await t.texte()) && /Lecture seule|Répertoire Sirene/.test(await t.texte()), 'fiche de l’établissement créé');
    t.expect(await t.lire('etablissements', { code: 'CAY' }) === 1, 'création : la ligne est dans la base');
    t.expect(/47\.29Z/.test(await t.texte()) && /Vérifié le/.test(await t.texte()), 'fiche : code d’activité et date de vérification lus au répertoire');
  });

  await t.step('création : refus d’un code déjà pris, dans l’alerte de l’étape', async () => {
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]');
    await t.clic('label.tuile-sirene:has(input[value="00038"])');
    await page.fill('#champ-code', 'LYO');
    for (const v of [2, 3, 4]) await t.clic(`[data-a="m1etape"][data-vers="${v}"]`);
    await t.clic('[data-a="m1creer"]');
    t.expect(/Un établissement de la société a déjà ce code/.test(await t.texte('#alerte-assistant')), 'code pris : l’alerte du catalogue');
    t.expect(await t.lire('etablissements', { code: 'LYO' }) === 1, 'code pris : rien n’est écrit');
  });

  await t.step('création : « Saisir un NIC », champs sans appel, refus du serveur, puis établissement en diffusion partielle', async () => {
    const nics = await page.evaluate(() => {
      const siren = String(Lire.parUuid('societes', qui().societe).siren);
      const luhn = siret => [...siret].reverse().reduce((somme, c, i) => { let n = +c; if (i % 2 === 1) { n *= 2; if (n > 9) n -= 9; } return somme + n; }, 0) % 10 === 0;
      const pris = new Set(Lire.ici('etablissements').map(e => e.siret));
      const valides = [], invalides = [];
      for (let n = 1; n < 99999 && (!valides.length || !invalides.length); n++) { const nic = String(n).padStart(5, '0'); if (pris.has(siren + nic)) continue; (luhn(siren + nic) ? valides : invalides).push(nic); }
      return { valide: valides[0], invalide: invalides[0], lyo: Lire.ici('etablissements').find(e => e.code === 'LYO').siret.slice(9) };
    });
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]');
    t.expect(await t.sansAppel(async () => { await t.clic('label.tuile-sirene--saisie'); }), 'Saisir un NIC : zéro appel');
    t.expect(await t.existe('#champ-nic') && await t.existe('#champ-cp') && await t.existe('#champ-adr') && await t.existe('#champ-ville') && await t.existe('#champ-code'), 'Saisir un NIC : NIC, code postal, adresse, ville, nom et code à saisir');
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1etape"][data-vers="2"]'); }), 'Continuer sans NIC : zéro appel');
    t.expect(/Saisissez le NIC à cinq chiffres/.test(await t.texte('#alerte-assistant')), 'Continuer sans NIC : alerte claire');
    const remplir = async (nic, code) => {
      await page.fill('#champ-nic', nic); await page.fill('#champ-cp', '69001'); await page.fill('#champ-adr', '8 rue des Capucins'); await page.fill('#champ-ville', 'Villeurbanne Gratte-Ciel');
      await page.fill('#champ-nom', 'Cave des Capucins'); await page.fill('#champ-code', code);
    };
    const jusqueAuRecapitulatif = async () => { for (const v of [2, 3, 4]) await t.clic(`[data-a="m1etape"][data-vers="${v}"]`); };
    await remplir(nics.invalide, 'CAP');
    await page.fill('#champ-adr', '');
    await t.clic('[data-a="m1etape"][data-vers="2"]');
    t.expect(/^69001 Villeurbanne Gratte-Ciel/.test(await t.texte('.rappel-choix__ligne')), 'étape Activités : sans adresse tapée, la ligne commence au code postal, sans virgule seule');
    t.expect(await t.compter('.rappel-choix__marques .pastille--contour') === 0 && !/Proposées d’après le code d’activité/.test(await t.texte()), 'étape Activités : sans code d’activité du répertoire, ni pastille vide ni phrase sans suite');
    t.expect(/Villeurbanne Gratte-Ciel/.test(await t.texte('.rappel-choix')), 'étape Activités : la ville est écrite comme elle a été tapée');
    await t.clic('[data-a="m1etape"][data-vers="1"]');
    t.expect(await page.inputValue('#champ-ville') === 'Villeurbanne Gratte-Ciel' && await page.inputValue('#champ-nic') === nics.invalide, 'retour à l’étape 1 : les saisies sont gardées');
    t.expect(await t.sansAppel(jusqueAuRecapitulatif), 'Saisir un NIC : les trois étapes suivantes sans appel');
    t.expect(/Cave des Capucins/.test(await t.texte()) && /Villeurbanne Gratte-Ciel/.test(await t.texte()) && /Métropole|France métropolitaine/i.test(await t.texte()), 'récapitulatif : le nom, la ville et le territoire du code postal');
    await t.remettre();
    await t.clic('[data-a="m1creer"]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.creer', 'NIC invalide : un appel etablissement.creer');
    t.expect(/Ce SIRET n’est pas valide\./.test(await t.texte('#alerte-assistant')), 'NIC invalide : l’alerte du catalogue');
    t.expect(await t.lire('etablissements', { code: 'CAP' }) === 0, 'NIC invalide : rien n’est écrit');
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]'); await t.clic('label.tuile-sirene--saisie');
    await remplir(nics.lyo, 'CAP'); await jusqueAuRecapitulatif(); await t.clic('[data-a="m1creer"]');
    t.expect(/déjà ce SIRET/.test(await t.texte('#alerte-assistant')), 'NIC déjà pris : l’alerte du catalogue');
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]'); await t.clic('label.tuile-sirene--saisie');
    await remplir(nics.valide, 'CAP'); await jusqueAuRecapitulatif();
    await t.remettre();
    await t.clic('[data-a="m1creer"]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.creer', 'NIC valide : un seul appel, etablissement.creer');
    t.expect(await t.lire('etablissements', { code: 'CAP', ville: 'Villeurbanne Gratte-Ciel', diffusion_partielle: true, territoire: 'metropole', etablissement_verifie_le: null }) === 1, 'NIC valide : établissement en diffusion partielle, non vérifié au répertoire, territoire de son code postal');
    t.expect(/Cave des Capucins/.test(await t.texte()), 'NIC valide : la fiche de l’établissement créé');
  });

  await t.step('création : « Continuer » sans choix dit pourquoi, sans appel', async () => {
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]');
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1etape"][data-vers="2"]'); }), 'Continuer sans choix : zéro appel');
    t.expect(/Choisissez l’établissement/.test(await t.texte('#alerte-assistant')), 'Continuer sans choix : alerte claire');
  });

  await t.step('fiche : activités, compteur sans appel, enregistrement par le serveur', async () => {
    const lyo = await t.uuidDe('LYO');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    t.expect(await t.sansAppel(async () => { await t.clic('label.tuile-activite:has(input[value="location"])'); }), 'cocher une activité : zéro appel');
    t.expect(/2 cochées/.test(await t.texte()), 'cocher une activité : le compteur passe à 2');
    await t.remettre();
    await t.clic('#f-m1activites button[type=submit]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.activites', 'enregistrer : un appel etablissement.activites');
    t.expect(await t.lire('etablissements', { code: 'LYO', location: true }) === 1, 'enregistrer : « Location » cochée dans la base');
    t.expect(/activités de l’établissement sont enregistrées/i.test(await t.toast()), 'enregistrer : confirmation du catalogue');
  });

  await t.step('retrait d’une activité : fenêtre des autorisations retirées, annuler sans appel, confirmer par le serveur', async () => {
    const lyo = await t.uuidDe('LYO');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    await t.clic('label.tuile-activite:has(input[value="revente_articles"])');
    await t.remettre();
    await t.clic('#f-m1activites button[type=submit]');
    t.expect(await t.existe('#modal .fenetre--retrait') && /Autorisations qui seront retirées/.test(await t.texte('#modal')), 'retrait : la fenêtre liste les comptes et leurs autorisations');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire())).length === 0, 'retrait : la fenêtre s’ouvre sans appel au serveur');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal [data-a="m1fermerfenetre"]'); }), 'retrait : Annuler, zéro appel');
    t.expect(await t.lire('etablissements', { code: 'LYO', revente_articles: true }) === 1, 'retrait annulé : la base est inchangée');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    await t.clic('label.tuile-activite:has(input[value="revente_articles"])');
    await t.clic('#f-m1activites button[type=submit]');
    await t.remettre();
    await t.clic('#modal [data-a="m1activitesok"]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.activites', 'retrait confirmé : un appel etablissement.activites');
    t.expect(await t.lire('etablissements', { code: 'LYO', revente_articles: false }) === 1, 'retrait confirmé : « Revente d’articles » décochée');
    const cases = await page.evaluate(() => { const lyo = __piliqi.lire('etablissements', { code: 'LYO' })[0].id, a = __piliqi.lire('affectations').filter(x => x.etablissement_id === lyo); const articles = __piliqi.lire('referentiel_autorisations_etablissement', { famille: 'articles' }).map(l => l.cle); return __piliqi.lire('autorisations_affectations').filter(c => a.some(x => x.id === c.affectation_id) && articles.includes(c.autorisation)).length; });
    t.expect(cases === 0, 'retrait confirmé : les autorisations de la famille « articles » sont retirées avec l’activité');
  });

  await t.step('C4 : « Objets d’occasion » sans « Revente d’articles » est refusé, dans l’alerte de l’activité', async () => {
    const lyo = await t.uuidDe('LYO');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    await t.clic('label.tuile-activite:has(input[value="objets_occasion"])');
    await t.clic('#f-m1activites button[type=submit]');
    t.expect(/« Objets d’occasion » demande aussi « Revente d’articles »/.test(await t.texte('#alerte-activites')), 'C4 : le refus du catalogue');
    t.expect(await t.lire('etablissements', { code: 'LYO', objets_occasion: true }) === 0, 'C4 : rien n’est écrit');
  });

  await t.step('fermer et rouvrir : mot de passe redemandé, refus C2, puis réussite', async () => {
    const gus = await t.uuidDe('GUS'), fdf = await t.uuidDe('FDF');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: fdf });
    t.expect(await t.sansAppel(async () => { await t.clic('.menu-gestes__bouton'); await t.clic('[data-a="m1fermer"]'); }), 'fermer : la fenêtre s’ouvre sans appel');
    await t.clic('#modal label:has(input[value=temporaire])');
    await t.remplir('#modal [name=mdp]', 'mauvais'); await t.clic('#modal button[type=submit]');
    t.expect(/mot de passe est incorrect/.test(await t.texte('#alerte-fenetre')), 'C2 : mot de passe faux, alerte claire dans la fenêtre');
    t.expect(await t.lire('etablissements', { code: 'FDF', statut: 'actif' }) === 1, 'C2 : l’établissement reste ouvert');
    await t.remplir('#modal [name=mdp]', MOT_DE_PASSE); await t.clic('#modal button[type=submit]');
    t.expect(await t.lire('etablissements', { code: 'FDF', statut: 'actif' }) === 0 && /Fermé temporairement/.test(await t.texte()), 'fermer : fermé temporairement');
    await t.clic('.menu-gestes__bouton'); await t.clic('[data-a="m1rouvrir"]');
    await t.remplir('#modal [name=mdp]', MOT_DE_PASSE); await t.clic('#modal button[type=submit]');
    t.expect(await t.lire('etablissements', { code: 'FDF', statut: 'actif' }) === 1 && /Ouvert/.test(await t.texte()), 'rouvrir : rouvert');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: gus });
    t.expect(/Fermé temporairement/.test(await t.texte()), 'un établissement fermé au départ le dit');
  });

  await t.step('C5 : un administrateur n’a ni création ni cases d’activités', async () => {
    await t.aller('lferrand', LISTE);
    t.expect(!(await t.existe('[data-a="m1nouveau"]')), 'C5 : pas de « Créer un établissement »');
    t.expect(await t.compter('.carte-etab') >= 1, 'C5 : ses établissements de portée sont lus');
    const code = await page.evaluate(() => Lire.ici('etablissements')[0].uuid);
    await t.aller('lferrand', { v: 'soc', t: 'etabs', x: code });
    t.expect(await page.evaluate(() => [...document.querySelectorAll('#f-m1activites input[name=activites]')].every(i => i.disabled)), 'C5 : les cases d’activités sont verrouillées');
    const r = await page.evaluate(async uuid => { const x = await serveur('etablissement.activites', { etablissement: uuid, activites: { revente_articles: true } }); return x.ok ? 'ok' : x.refus.cle_message; }, code);
    t.expect(r !== 'ok', 'C5 : le serveur refuse aussi (' + r + ')');
  });

  await t.step('isolation : un compte d’établissement ne voit ni la liste ni les autres établissements', async () => {
    await t.aller('mjoseph', LISTE);
    t.expect(await t.compter('.carte-etab') === 0 && !(await t.existe('[data-a="m1nouveau"]')), 'M. Joseph : pas la liste de la société');
    t.expect(!/Gustavia|Marigot|Fort-de-France/.test(await t.texte('#app')), 'M. Joseph : aucun autre établissement dans la page');
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
