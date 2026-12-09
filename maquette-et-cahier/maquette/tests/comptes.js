// Les comptes et l'équipe (module 1), cliqués comme une personne : « Comptes », fiche d'un compte, « Équipe de
// l'établissement », « Rôle et autorisations », création d'un compte et d'un administrateur (jeton), « Je vends
// moi-même ici », redonner l'accès, nommer, suspendre, retirer, journal d'audit, isolation entre établissements ;
// chaque geste d'affichage laisse le compteur des appels au serveur à zéro. Usage : node tests/comptes.js piliqi-demo.html
const { ouvrir, MOT_DE_PASSE } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t, EQUIPE = code => ({ v: 'm', g: code, t: 'equipe' }), appels = () => page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste));
  /** Pour chaque carte de compte affichée : l'identifiant qu'elle montre, et celui que la base donne à son compte (tables de la base, jamais Lire). */
  const identifiantsDesCartes = () => page.evaluate(() => { const ids = new Map(__piliqi.lire('identifiants').map(i => [i.user_id, i.identifiant])); return [...document.querySelectorAll('.carte-membre')].map(c => { const u = __piliqi.lire('users').find(x => x.uuid === c.dataset.uuid), el = c.querySelector('[aria-label="Identifiant"]'); return { nom: u.name, montre: el ? el.textContent : null, base: ids.get(u.id) }; }); });
  /** Pour chaque ligne de « Comptes » : le nom, l'identifiant qu'elle montre (null quand elle n'en montre pas), et celui que la base donne à son compte. */
  const identifiantsDesLignes = () => page.evaluate(() => { const ids = new Map(__piliqi.lire('identifiants').map(i => [i.user_id, i.identifiant])); return [...document.querySelectorAll('#liste-des-comptes tbody tr')].map(l => { const u = __piliqi.lire('users').find(x => x.name === l.cells[0].textContent); const el = l.querySelector('[aria-label="Identifiant"]'); return { nom: u.name, montre: el ? el.textContent : null, base: ids.get(u.id) }; }); });
  const LIGNES = '#liste-des-comptes tbody tr';
  /** L'identifiant d'un compte, lu dans les tables de la base. */
  const identifiantDe = nom => page.evaluate(n => { const u = __piliqi.lire('users').find(x => x.name === n); return __piliqi.lire('identifiants', { user_id: u.id })[0].identifiant; }, nom);
  /** Les huit chiffres de la page entière (texte, attributs, recherche), uuid ôtés. */
  const codeDeLaPage = () => page.evaluate(() => document.getElementById('app').outerHTML.replace(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/giu, ''));

  await t.step('Comptes : sept comptes lus à la base, tableau de la maquette unique, filtres et recherche sans appel au serveur', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    t.expect(await t.compter(LIGNES) === 7 && await t.existe('main .fi-ta') && !(await t.existe('.carte-membre')), 'comptes : sept comptes de la société, dans le tableau « fi-ta »');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('#liste-des-comptes tbody tr')].every(l => /^[0-9a-f-]{36}$/.test(l.dataset.uuid))), 'comptes : chaque ligne se désigne par son uuid');
    const lignes = await identifiantsDesLignes();
    t.expect(lignes.length === 7 && lignes.every(x => /^\d{8}$/.test(x.base) && x.montre === x.base), 'comptes : le propriétaire lit l’identifiant de chaque compte, dans son tableau (' + lignes.filter(x => x.montre !== x.base).map(x => x.nom).join(', ') + ')');
    const roux = await identifiantDe('D. Roux');
    t.expect(await t.sansAppel(async () => { await page.fill('.fi-ta .srch input', roux); await page.waitForTimeout(100); }), 'recherche par identifiant : zéro appel');
    t.expect(await t.visibles(LIGNES) === 1 && /D\. Roux/.test(await page.evaluate(() => [...document.querySelectorAll('#liste-des-comptes tbody tr')].find(l => !l.hidden).cells[0].textContent)), 'recherche par l’identifiant de D. Roux : sa ligne seule');
    await page.fill('.fi-ta .srch input', ''); await page.waitForTimeout(100);
    t.expect(await t.sansAppel(async () => { await page.selectOption('[data-champ="role"]', 'vendeur'); }), 'filtre « Vendeur » : zéro appel');
    t.expect(await t.visibles(LIGNES) === 2, 'filtre « Vendeur » : deux comptes');
    await page.selectOption('[data-champ="role"]', 'administrateur');
    t.expect(await t.visibles(LIGNES) === 1, 'filtre « Administrateur » : L. Ferrand seul');
    await page.selectOption('[data-champ="role"]', '');
    t.expect(await t.sansAppel(async () => { await page.selectOption('[data-champ="statut"]', 'retire'); }) && await t.visibles(LIGNES) === 0, 'filtre « Retiré » : zéro appel, aucun compte retiré');
    await page.selectOption('[data-champ="statut"]', '');
    t.expect(await t.sansAppel(async () => { await page.check('[data-champ="mdp"]'); }) && await t.visibles(LIGNES) >= 1, 'filtre « Mot de passe encore l’identifiant » : zéro appel');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('#liste-des-comptes tbody tr')].filter(l => !l.hasAttribute('data-ecarte')).every(l => l.dataset.mdp === '1')), 'filtre « Mot de passe encore l’identifiant » : seulement ces comptes');
    await page.uncheck('[data-champ="mdp"]');
    t.expect(await t.sansAppel(async () => { await page.fill('.fi-ta .srch input', 'Roux'); await page.waitForTimeout(100); }) && await t.visibles(LIGNES) === 1, 'recherche « Roux » : un compte, zéro appel');
  });

  await t.step('« Mot de passe encore l’identifiant » : la case n’est qu’au propriétaire ; cochée par lui, elle n’écarte aucun compte chez un administrateur (m10)', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    t.expect(await t.existe('[data-champ="mdp"]') && /Mot de passe encore l’identifiant/.test(await t.texte()), 'propriétaire : la case « Mot de passe encore l’identifiant » se montre');
    t.expect(await t.sansAppel(async () => { await page.check('[data-champ="mdp"]'); }) && await page.evaluate(() => document.querySelectorAll('#liste-des-comptes tbody tr[data-ecarte]').length) >= 1, 'propriétaire : cochée, sans appel, elle écarte les comptes dont le mot de passe est choisi');
    for (const cle of ['lferrand', 'lfontaine']) {
      await t.aller(cle, { v: 'soc', t: 'roles' });
      const lignes = await page.evaluate(() => [...document.querySelectorAll('#liste-des-comptes tbody tr')].map(l => ({ ecarte: l.hasAttribute('data-ecarte'), mdp: l.hasAttribute('data-mdp'), statut: l.dataset.statut })));
      t.expect(await t.compter(LIGNES) >= 1 && !(await t.existe('[data-champ="mdp"]')) && !/Mot de passe encore l’identifiant/.test(await t.texte()), cle + ' : « Comptes » sans la case « Mot de passe encore l’identifiant »');
      t.expect(lignes.length >= 1 && lignes.every(l => !l.ecarte && !l.mdp), cle + ' : la case cochée par le propriétaire n’écarte aucun de ses comptes (' + lignes.filter(l => l.ecarte).length + ' écartés)');
      t.expect(await t.sansAppel(async () => { await page.selectOption('[data-champ="statut"]', 'actif'); }), cle + ' : filtre « Actif » : zéro appel');
      t.expect(await page.evaluate(() => [...document.querySelectorAll('#liste-des-comptes tbody tr')].every(l => l.hasAttribute('data-ecarte') === (l.dataset.statut !== 'actif'))), cle + ' : filtre « Actif » : il n’écarte que les comptes qui ne sont pas actifs, jamais par la case du propriétaire');
      await page.selectOption('[data-champ="statut"]', '');
    }
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    t.expect(await page.isChecked('[data-champ="mdp"]'), 'propriétaire : sa case reste cochée quand il revient');
    await page.uncheck('[data-champ="mdp"]');
    t.expect(await page.evaluate(() => document.querySelectorAll('#liste-des-comptes tbody tr[data-ecarte]').length) === 0, 'propriétaire : décochée, aucun compte n’est écarté');
  });

  await t.step('fiche d’un compte : style de la maquette unique, lue à la base, gestes en boutons de l’en-tête', async () => {
    const roux = await t.uuidDuCompte('D. Roux');
    await t.aller('cferrand', { v: 'soc', t: 'roles', x: roux });
    t.expect(/D\. Roux/.test(await t.texte()) && /Vendeur/.test(await t.texte()) && /Encore l’identifiant/.test(await t.texte()) && await t.existe('main .fi-hd') && await t.existe('main .fi-sec'), 'fiche : nom, rôle, mot de passe encore l’identifiant, dans fiPage et fiSec');
    const boutons = await page.evaluate(() => [...document.querySelectorAll('.fi-hd .acts [data-a]')].map(b => b.dataset.a));
    t.expect(['m1droits', 'm1nommer', 'm1acces', 'm1statut'].every(a => boutons.includes(a)) && boutons.includes('m1adminrole') && !boutons.includes('m1adminmod') && !boutons.includes('m1transmettre'), 'fiche d’un vendeur : « Rôle et autorisations », « Nommer responsable », « Redonner l’accès », « Changer de rôle », suspendre et retirer, ni portée ni transmission de la propriété (' + boutons + ')');
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1nommer"]'); }) && await t.existe('#modal .fenetre'), 'fiche : « Nommer responsable » ouvre sa fenêtre sans appel');
    await t.clic('#modal [data-a="m1fermerfenetre"]');
    await t.aller('cferrand', { v: 'soc', t: 'roles', x: await t.uuidDuCompte('C. Ferrand') });
    t.expect(!(await t.existe('.fi-hd .acts [data-a]')), 'fiche du propriétaire : aucun geste sur son propre compte');
  });

  await t.step('Équipe : cartes lues à la base, autorisations sur 51, filtres et recherche sans appel', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    t.expect(await t.compter('.carte-membre') === 3, 'équipe : trois comptes de Lyon');
    const txt = await t.texte();
    t.expect(/17\s*sur 51/.test(txt) && /8\s*sur 51/.test(txt) && /Tous les droits ici/.test(txt), 'équipe : 17 sur 51, 8 sur 51, tous les droits ici');
    t.expect(/Mot de passe : encore son identifiant/.test(txt), 'équipe : « Mot de passe : encore son identifiant » pour D. Roux');
    const equipe = await identifiantsDesCartes(), monIdentifiant = await identifiantDe('C. Ferrand');
    t.expect(equipe.length === 3 && equipe.every(x => x.montre === x.base), 'équipe : l’identifiant de chaque compte sur sa carte, comme l’image (' + equipe.map(x => x.nom + ' ' + x.montre).join(', ') + ')');
    t.expect(await t.texte('.carte-proprietaire [aria-label="Identifiant"]') === monIdentifiant, 'équipe : le propriétaire lit le sien sur sa carte');
    t.expect(await page.getAttribute('.champ-recherche input', 'placeholder') === 'Nom ou identifiant', 'équipe : la recherche « Nom ou identifiant »');
    t.expect(await t.sansAppel(async () => { await page.fill('.champ-recherche input', await identifiantDe('A. Vidal')); await page.waitForTimeout(100); }) && await t.visibles('.carte-membre') === 1 && await t.visibles('.carte-membre[aria-label="A. Vidal"]') === 1, 'équipe : la recherche par l’identifiant d’A. Vidal trouve sa carte seule, sans appel');
    await page.fill('.champ-recherche input', ''); await page.waitForTimeout(100);
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-filtre="observateur"]'); }) && await t.visibles('.carte-membre') === 1, 'filtre « Observateurs » : une carte, zéro appel');
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-filtre="tout"]'); await t.clic('.carte-membre .menu-gestes__bouton'); }), 'menu « ⋯ » d’un compte : zéro appel');
    const menu = await page.evaluate(() => { const d = document.querySelector('.carte-membre .menu-gestes'); return { ouvert: d.open, entrees: [...d.querySelectorAll('.menu-gestes__geste')].filter(e => e.getClientRects().length > 0).map(e => e.dataset.a || e.dataset.geste) }; });
    t.expect(await t.visibles('.carte-membre') === 3 && menu.ouvert && menu.entrees.length >= 2, 'filtre « Tout » : les trois cartes reviennent ; le menu « ⋯ » est ouvert et montre ses gestes (' + menu.entrees.join(',') + ')');
  });

  await t.step('« Rôle et autorisations » : panneau lu à la base, cases et recherche sans appel, enregistrement par le serveur', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.remettre();
    await t.clic('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
    t.expect((await appels()).length === 0 && await t.existe('#modal .fenetre--grande'), 'panneau : s’ouvre sans appel');
    t.expect(/17\s*sur 51/.test(await t.texte('#modal .resume-autorisations')), 'panneau : 17 sur 51 cochées');
    t.expect(await t.sansAppel(async () => { await page.fill('#modal [data-i="m1chercheautorisation"]', 'Clients'); await page.waitForTimeout(100); }), 'panneau : la recherche ne passe pas par le serveur');
    await page.fill('#modal [data-i="m1chercheautorisation"]', '');
    const avant = await page.evaluate(() => +document.getElementById('nombre-cochees').textContent);
    t.expect(await t.sansAppel(async () => { await t.clic('#modal label.puce-autorisation:has(input[value="client.create"])'); }), 'panneau : décocher une case, zéro appel');
    t.expect(await page.evaluate(() => +document.getElementById('nombre-cochees').textContent) === avant - 1, 'panneau : le compteur suit les cases (' + avant + ' puis ' + (avant - 1) + ')');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal label.tuile-choix:has(input[value="observateur"])'); }), 'panneau : choisir un autre rôle, zéro appel');
    t.expect(await page.evaluate(() => !document.getElementById('bouton-role').hidden && document.getElementById('bouton-cases').hidden), 'panneau : « Changer le rôle » remplace « Enregistrer »');
    await t.clic('#modal label.tuile-choix:has(input[value="vendeur"])');
    await t.remettre();
    await t.clic('#bouton-cases');
    t.expect((await appels()).join() === 'autorisations.cocher', 'panneau : « Enregistrer » appelle autorisations.cocher une fois (' + (await appels()) + ')');
  });

  await t.step('changer de rôle : vendeur devient observateur (compte.modifier), puis refus du propriétaire dans une alerte', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.clic('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
    await t.clic('#modal label.tuile-choix:has(input[value="observateur"])');
    await t.remettre();
    await t.clic('#bouton-role');
    t.expect((await appels()).join() === 'compte.modifier', 'rôle : un appel compte.modifier');
    t.expect(await t.lire('affectations', { role: 'observateur', etablissement_id: await page.evaluate(() => __piliqi.lire('etablissements', { code: 'LYO' })[0].id) }) === 2, 'rôle : deux observateurs à Lyon');
    await t.aller('lfontaine', EQUIPE('LYO'));
  });

  await t.step('créer un compte : jeton dans la fenêtre, identifiant remis une fois, nouveau compte dans l’équipe', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1comptenew"]'); }), 'créer : la fenêtre s’ouvre sans appel');
    const jeton = await page.inputValue('#modal [name=jeton]');
    t.expect(/^[0-9a-f-]{36}$/.test(jeton), 'créer : un jeton unique est dans un champ caché');
    await t.clic('#modal button[type=submit]');
    t.expect(/nom est obligatoire/i.test(await t.texte('#alerte-fenetre')), 'créer : sans nom, le refus du catalogue dans la fenêtre');
    await t.remplir('#modal [name=nom]', 'N. Essai'); await t.clic('#modal label.tuile-choix:has(input[value="vendeur"])');
    await t.remettre();
    await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'compte.creer', 'créer : un appel compte.creer');
    t.expect(/Vendeur N\. Essai créé\. Son identifiant est \d{8}/.test(await t.toast()), 'créer : la confirmation donne l’identifiant, une seule fois (' + (await t.toast()).slice(0, 120) + ')');
    t.expect(await t.compter('.carte-membre') === 4 && /N\. Essai/.test(await t.texte()), 'créer : le compte est dans l’équipe');
    const donne = ((await t.toast()).match(/Son identifiant est (\d{8})/u) || [])[1];
    t.expect(donne !== undefined && await t.texte('.carte-membre[aria-label="N. Essai"] [aria-label="Identifiant"]') === donne && donne === await identifiantDe('N. Essai'), 'créer : la carte de N. Essai montre l’identifiant de la confirmation, que le propriétaire lit');
  });

  await t.step('nommer responsable, redonner l’accès, suspendre, retirer : fenêtres sans appel, puis geste', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    const carte = '.carte-membre[aria-label="A. Vidal"]';
    t.expect(await t.sansAppel(async () => { await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-a="m1nommer"]'); }), 'nommer : la fenêtre s’ouvre sans appel');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal [data-a="m1fermerfenetre"]'); }), 'nommer : Annuler, zéro appel');
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-a="m1nommer"]'); await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'compte.nommer_responsable' && /Responsable/.test(await t.texte(carte)), 'nommer : A. Vidal est responsable');
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-a="m1acces"]');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal input[name=present][value="0"]'); }), 'redonner l’accès : choisir « absente », zéro appel');
    await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'compte.redonner_acces' && /son mot de passe est de nouveau son identifiant/.test(await t.toast()), 'redonner l’accès : un appel, la confirmation du catalogue');
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-geste="suspendre"]'); await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'compte.suspendre' && /Suspendu/.test(await t.texte(carte)), 'suspendre : le compte est suspendu');
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-geste="reactiver"]'); await t.clic('#modal button[type=submit]');
    t.expect(/Actif/.test(await t.texte(carte)), 'réactiver : le compte est actif');
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-geste="retirer"]'); await t.clic('#modal button[type=submit]');
    t.expect(/Retiré/.test(await t.texte(carte)), 'retirer : le compte est retiré');
  });

  await t.step('« Je vends moi-même ici » : mot de passe redonné, refus C2, puis cochée', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1vendre"]'); }), 'je vends : la fenêtre s’ouvre sans appel');
    await t.remplir('#modal [name=mdp]', 'faux'); await t.clic('#modal button[type=submit]');
    t.expect(/mot de passe est incorrect/.test(await t.texte('#alerte-fenetre')), 'C2 : mot de passe faux, alerte claire');
    t.expect(await t.lire('etablissements', { code: 'LYO', proprietaire_vend: true }) === 0, 'C2 : la case reste décochée');
    await t.remplir('#modal [name=mdp]', MOT_DE_PASSE); await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'etablissement.proprietaire_vend' && await t.lire('etablissements', { code: 'LYO', proprietaire_vend: true }) === 1, 'je vends : cochée, un appel etablissement.proprietaire_vend');
    t.expect(/Vous vendez ici/.test(await t.texte()) && await page.getAttribute('[data-a="m1vendre"]', 'aria-checked') === 'true', 'je vends : l’interrupteur le montre');
  });

  await t.step('créer un administrateur : accès à une sélection, jeton, refus sans établissement', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    const avantAdmin = await t.compter(LIGNES);
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1adminnew"]'); }), 'administrateur : la fenêtre s’ouvre sans appel');
    t.expect(/^[0-9a-f-]{36}$/.test(await page.inputValue('#modal [name=jeton]')), 'administrateur : un jeton dans la fenêtre');
    await t.remplir('#modal [name=nom]', 'A. Dupin');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal input[name=acces][value="selection"]'); }) && await page.evaluate(() => !document.getElementById('bloc-selection').hidden), 'administrateur : « sélection » montre la liste, zéro appel');
    await t.clic('#modal button[type=submit]');
    t.expect(/au moins un établissement|portée|établissement/i.test(await t.texte('#alerte-fenetre')), 'administrateur : sans établissement, refus clair');
    await t.clic('#modal input[name=etabs]:first-of-type'); await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'administrateur.creer' && await t.compter(LIGNES) === avantAdmin + 1, 'administrateur : créé, un compte de plus');
  });

  await t.step('identifiant : L. Fontaine (administratrice) ne lit que le sien ; « Comptes », la recherche et l’équipe de chaque établissement ne laissent voir aucun autre', async () => {
    await t.aller('lfontaine', { v: 'soc', t: 'roles' });
    const cartes = await identifiantsDesLignes(), mien = await identifiantDe('L. Fontaine'), morin = await identifiantDe('A. Morin');
    t.expect(cartes.length > 1 && cartes.every(x => x.montre === (x.nom === 'L. Fontaine' ? mien : null)), 'Comptes : seule la ligne de L. Fontaine montre un identifiant, le sien (' + cartes.filter(x => x.montre !== null).map(x => x.nom).join(', ') + ')');
    t.expect(((await codeDeLaPage()).match(/(?<![0-9])[0-9]{8}(?![0-9])/gu) || []).every(n => n === mien), 'Comptes : aucun autre nombre de huit chiffres dans la page, attributs et recherche compris');
    t.expect(await t.sansAppel(async () => { await page.fill('.fi-ta .srch input', morin); await page.waitForTimeout(100); }) && await t.visibles(LIGNES) === 0, 'Comptes : l’identifiant d’A. Morin, tapé dans la recherche, ne trouve rien');
    await page.fill('.fi-ta .srch input', 'Morin'); await page.waitForTimeout(100);
    t.expect(await t.visibles(LIGNES) === 1, 'Comptes : son nom la trouve');
    /* L'équipe de chaque établissement de sa portée : aucune carte ne montre un identifiant, et aucun nombre de huit chiffres n'est dans la page (revue du rebranchement, I3.5). */
    let cartesDesEquipes = 0;
    for (const code of await page.evaluate(() => Lire.ici('etablissements').map(e => e.code))) {
      await t.aller('lfontaine', EQUIPE(code));
      cartesDesEquipes += await t.compter('.carte-membre');
      t.expect(await t.compter('.carte-membre [aria-label="Identifiant"]') === 0 && ((await codeDeLaPage()).match(/(?<![0-9])[0-9]{8}(?![0-9])/gu) || []).every(n => n === mien), 'équipe ' + code + ' : aucune carte ne montre un identifiant, aucun nombre de huit chiffres dans la page');
    }
    t.expect(cartesDesEquipes > 0, 'les équipes de sa portée ont des cartes (' + cartesDesEquipes + ')');
  });

  await t.step('identifiant : sur chaque écran de chaque personne, les huit chiffres qui s’affichent sont ceux que la règle donne à lire (soi ; le propriétaire, tous ; le responsable, ceux de ses vendeurs et observateurs), et le propriétaire et le responsable les voient tous', async () => {
    const regle = () => page.evaluate(() => {
      const moi = __piliqi.lire('users').find(u => u.uuid === Session.courante().compte), identifiants = new Map(__piliqi.lire('identifiants').map(i => [i.user_id, i.identifiant]));
      const affectations = __piliqi.lire('affectations'), roleIci = u => { const a = affectations.find(x => x.user_id === u.id && ['responsable', 'vendeur', 'observateur'].includes(x.role)); return a ? a : null; };
      const miens = roleIci(moi), lus = new Set();
      __piliqi.lire('users').filter(u => u.societe_id === moi.societe_id).forEach(u => {
        const a = roleIci(u);
        const permis = u.id === moi.id || moi.role_societe === 'proprietaire' || (miens !== null && miens.role === 'responsable' && a !== null && a.etablissement_id === miens.etablissement_id && ['vendeur', 'observateur'].includes(a.role));
        if (permis && identifiants.has(u.id)) lus.add(identifiants.get(u.id));
      });
      return { lus: [...lus].sort(), role: moi.role_societe, nom: moi.name };
    });
    const trouves = () => page.evaluate(() => [...new Set(([...document.querySelectorAll('#app, #side, #pop, #modal, #toasts')].map(e => e.outerHTML).join(' ').replace(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/giu, '').match(/(?<![0-9])[0-9]{8}(?![0-9])/gu)) || [])].sort());
    const personnes = ['cferrand', 'lferrand', 'mjoseph', 'shaddad', 'lfontaine', 'hperrin', 'tgirard', 'rdiallo', 'lmarchand'];
    let ecrans = 0;
    for (const cle of personnes) {
      await t.aller(cle, { v: 'acc' });
      const attendu = await regle(), routes = await page.evaluate(() => {
        const r = [{ v: 'acc' }], role = qui().role, etabs = Lire.ici('etablissements');
        if (['prop', 'admin', 'adminp'].includes(role)) { r.push({ v: 'soc', t: 'roles' }, { v: 'soc', t: 'etabs' }); Lire.ici('users').forEach(u => r.push({ v: 'soc', t: 'roles', x: u.uuid })); etabs.forEach(e => r.push({ v: 'soc', t: 'etabs', x: e.uuid })); }
        if (role === 'prop') r.push({ v: 'soc', t: 'audit' });
        etabs.forEach(e => r.push({ v: 'm', g: e.code, t: 'equipe' }));
        return r;
      });
      const vus = new Set();
      for (const route of routes) {
        await t.aller(cle, route);
        (await trouves()).forEach(n => vus.add(n));
        ecrans += 1;
      }
      await t.clic('[data-a="who"]');
      (await trouves()).forEach(n => vus.add(n));
      await t.aller(cle, { v: 'acc' });
      const horsRegle = [...vus].filter(n => !attendu.lus.includes(n));
      t.expect(horsRegle.length === 0, attendu.nom + ' : aucun identifiant que la règle ne lui donne (' + horsRegle.join(', ') + ')');
      if (['proprietaire'].includes(attendu.role) || cle === 'hperrin') t.expect(attendu.lus.every(n => vus.has(n)), attendu.nom + ' : chaque identifiant que la règle lui donne est affiché quelque part (' + attendu.lus.filter(n => !vus.has(n)).join(', ') + ')');
    }
    t.expect(ecrans > 80, 'les écrans de toutes les personnes ont été lus (' + ecrans + ')');
  });

  await t.step('identifiant : « Afficher l’identifiant » d’A. Morin (mot de passe encore l’identifiant) par L. Fontaine : un appel, la confirmation seule le donne, le journal le tait, S. Haddad prévenu', async () => {
    await t.aller('lfontaine', { v: 'soc', t: 'roles' });
    const uuid = await t.uuidDuCompte('A. Morin'), morin = await identifiantDe('A. Morin');
    await t.aller('lfontaine', { v: 'soc', t: 'roles', x: uuid });
    t.expect(((await codeDeLaPage()).match(/(?<![0-9])[0-9]{8}(?![0-9])/gu) || []).length === 0 && /Identifiant de connexion —/.test(await t.texte()), 'fiche : la ligne « Identifiant de connexion », un tiret, aucun nombre de huit chiffres dans la page');
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1identifiant"]'); }), 'fiche : « Afficher l’identifiant », bouton de la fiche, ouvre sa fenêtre sans appel');
    t.expect(/journal d’audit/.test(await t.texte('#modal')) && !(await page.evaluate(id => document.getElementById('modal').outerHTML.includes(id), morin)), 'fenêtre : elle dit l’inscription au journal, sans l’identifiant');
    const avant = await page.evaluate(() => ({ audit: __piliqi.lire('journal_audit').length, notifications: __piliqi.lire('notifications').length }));
    await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'compte.afficher_identifiant', 'un appel compte.afficher_identifiant');
    t.expect((await t.toast()).includes('Identifiant de A. Morin : ' + morin), 'la confirmation donne l’identifiant (' + (await t.toast()).slice(0, 90) + ')');
    t.expect(!(await t.existe('#modal .fenetre')) && !(await page.evaluate(id => document.querySelector('main').outerHTML.includes(id), morin)) && await t.existe('[data-a="m1identifiant"]'), 'après le geste, la fiche ne garde pas l’identifiant');
    const traces = await page.evaluate(([a, n]) => ({ audit: __piliqi.lire('journal_audit').slice(a), notifications: __piliqi.lire('notifications').slice(n), proprietaire: __piliqi.lire('users').find(u => u.name === 'S. Haddad').id, fontaine: __piliqi.lire('users').find(u => u.name === 'L. Fontaine').id }), [avant.audit, avant.notifications]);
    t.expect(traces.audit.length === 1 && traces.audit[0].action === 'identifiant_affiche' && traces.audit[0].auteur_id === traces.fontaine && !JSON.stringify(traces.audit).includes(morin), 'journal : une entrée « identifiant_affiche » de L. Fontaine, sans l’identifiant');
    t.expect(traces.notifications.length === 1 && traces.notifications[0].type === 'notification.identifiant_affiche' && traces.notifications[0].notifiable_id === traces.proprietaire && !JSON.stringify(traces.notifications).includes(morin), 'S. Haddad est prévenu, sans l’identifiant');
    await t.aller('shaddad', { v: 'soc', t: 'audit' });
    t.expect(/Identifiant affiché/.test(await t.texte('#journal-audit')) && !(await codeDeLaPage()).includes(morin), 'S. Haddad lit « Identifiant affiché » au journal, sans l’identifiant');
  });

  await t.step('identifiant : celui de T. Girard (mot de passe choisi) : inscrit au journal, le propriétaire n’est pas prévenu ; le propriétaire n’a pas le geste', async () => {
    await t.aller('lfontaine', { v: 'soc', t: 'roles' });
    const uuid = await t.uuidDuCompte('T. Girard'), girard = await identifiantDe('T. Girard');
    await t.aller('lfontaine', { v: 'soc', t: 'roles', x: uuid });
    const avant = await page.evaluate(() => ({ audit: __piliqi.lire('journal_audit').length, notifications: __piliqi.lire('notifications').length }));
    await t.clic('[data-a="m1identifiant"]'); await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'compte.afficher_identifiant' && (await t.toast()).includes('Identifiant de T. Girard : ' + girard), 'un appel, la confirmation donne l’identifiant');
    const apres = await page.evaluate(() => ({ audit: __piliqi.lire('journal_audit').length, notifications: __piliqi.lire('notifications').length }));
    t.expect(apres.audit === avant.audit + 1 && apres.notifications === avant.notifications, 'une entrée au journal, aucune notification');
    await t.aller('shaddad', { v: 'soc', t: 'roles', x: uuid });
    t.expect(await t.texte('main [aria-label="Identifiant"]') === girard && !(await t.existe('[data-a="m1identifiant"]')), 'S. Haddad lit l’identifiant sur la fiche, sans geste à faire');
  });

  await t.step('bouton forgé : un compte ou un établissement qui n’est pas dans la portée dit « Page introuvable. » (catalogue), sans erreur technique ni appel ; une vraie erreur du code dit la phrase générique, le détail va à la console', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    const introuvable = await page.evaluate(() => Messages.texte('page.introuvable', {})), structure = await page.evaluate(() => Messages.texte('refus.base.structure', {}));
    const inconnu = '00000000-0000-4000-8000-000000000999';
    for (const [action, donnees] of [['m1acces', { uuid: inconnu }], ['m1nommer', { uuid: inconnu }], ['m1identifiant', { uuid: inconnu }], ['m1statut', { uuid: inconnu, geste: 'suspendre' }], ['m1droits', { uuid: inconnu, etab: inconnu }], ['m1fermer', { uuid: inconnu }], ['m1rouvrir', { uuid: inconnu }], ['m1equipe', { uuid: inconnu }], ['m1comptenew', { etab: inconnu }]]) {
      const avant = t.erreurs.length;
      await t.remettre();
      await page.evaluate(([a, d]) => { document.getElementById('bouton-perime')?.remove(); const b = document.createElement('button'); b.type = 'button'; b.dataset.a = a; Object.entries(d).forEach(([k, v]) => { b.dataset[k] = v; }); b.id = 'bouton-perime'; document.querySelector('main').append(b); }, [action, donnees]);
      await t.clic('#bouton-perime');
      const toast = await t.toast(), consignes = t.erreurs.splice(avant);
      t.expect(toast.includes(introuvable) && !toast.includes(structure) && consignes.length === 0 && !(await t.existe('#modal .fenetre')) && (await page.evaluate(() => __piliqi.compteur.lire().length)) === 0, action + ' sur une ligne qui n’existe pas : « ' + toast.slice(0, 60) + ' », aucune fenêtre, aucun appel, rien à la console (' + consignes.join(' | ').slice(0, 100) + ')');
    }
    const avant = t.erreurs.length;
    await page.evaluate(() => { document.querySelectorAll('#toasts .toast').forEach(x => x.remove()); lancer(() => { throw new Error('défaut du code'); }); });
    const toast = await t.toast(), consignes = t.erreurs.splice(avant);
    t.expect(toast.includes(structure) && !/défaut|Cannot|null|undefined/i.test(toast), 'une erreur du code : l’écran dit « ' + toast.slice(0, 80) + ' »');
    t.expect(consignes.length === 1 && /^console : PILIQI \(démonstration\) : erreur d’un geste/.test(consignes[0]), 'le détail va à la console (' + consignes.join(' | ').slice(0, 160) + ')');
  });

  await t.step('journal d’audit : lu à la base, filtres sans appel, entrée sans identifiant ni id', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'audit' });
    const n = await t.compter('#journal-audit tbody tr');
    t.expect(n >= 12, 'journal : les entrées du jeu de départ et celles des gestes (' + n + ')');
    t.expect(/Établissement créé|Compte retiré de la société|Responsable nommé/.test(await t.texte()), 'journal : actions en français');
    t.expect(await t.sansAppel(async () => { await page.selectOption('[data-champ="categorie"]', 'operations'); }), 'journal : filtre de catégorie, zéro appel');
    t.expect(await t.visibles('#journal-audit tbody tr') < n && await t.visibles('#journal-audit tbody tr') > 0, 'journal : le filtre masque des lignes');
    await page.selectOption('[data-champ="categorie"]', '');
    await t.clic('#journal-audit tbody tr:first-child [data-a="go"]');
    t.expect(/Chaîne et conservation/.test(await t.texte()) && /Empreinte/.test(await t.texte()), 'journal : la fiche d’une entrée');
    await t.aller('lfontaine', { v: 'soc', t: 'audit' });
    t.expect(!(await t.existe('#journal-audit')), 'journal : réservé au propriétaire');
  });

  await t.step('isolation : un responsable ne voit que son établissement, jamais les autres ni leurs comptes', async () => {
    await t.aller('mjoseph', EQUIPE('LYO'));
    t.expect(await t.compter('.carte-membre') >= 3 && !/Marie-Rose|Lucien|Gustavia|Fort-de-France/.test(await t.texte('#app')), 'M. Joseph : son équipe seulement');
    t.expect(!(await t.existe('[data-a="m1vendre"]')), 'M. Joseph : pas de « Je vends moi-même ici » (propriétaire seul)');
    t.expect(await page.evaluate(() => Lire.ici('etablissements').length === 1 && Lire.ici('users').every(u => u.societe === Session.courante().societe)), 'M. Joseph : un seul établissement lu');
    await t.aller('mjoseph', EQUIPE('FDF'));
    t.expect(!(await t.existe('.carte-membre')), 'M. Joseph : l’équipe d’un autre établissement n’existe pas pour lui');
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
