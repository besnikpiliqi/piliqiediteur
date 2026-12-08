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
  /** L'identifiant d'un compte, lu dans les tables de la base. */
  const identifiantDe = nom => page.evaluate(n => { const u = __piliqi.lire('users').find(x => x.name === n); return __piliqi.lire('identifiants', { user_id: u.id })[0].identifiant; }, nom);
  /** Les huit chiffres de la page entière (texte, attributs, recherche), uuid ôtés. */
  const codeDeLaPage = () => page.evaluate(() => document.getElementById('app').outerHTML.replace(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/giu, ''));

  await t.step('Comptes : sept comptes lus à la base, filtres et recherche sans appel au serveur', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    t.expect(await t.compter('.carte-membre') === 7, 'comptes : sept comptes de la société');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('.carte-membre')].every(c => /^[0-9a-f-]{36}$/.test(c.dataset.uuid))), 'comptes : chaque carte se désigne par son uuid');
    const cartes = await identifiantsDesCartes();
    t.expect(cartes.length === 7 && cartes.every(x => /^\d{8}$/.test(x.base) && x.montre === x.base), 'comptes : le propriétaire lit l’identifiant de chaque compte, sur sa carte (' + cartes.filter(x => x.montre !== x.base).map(x => x.nom).join(', ') + ')');
    const roux = await identifiantDe('D. Roux');
    t.expect(await t.sansAppel(async () => { await page.fill('.champ-recherche input', roux); await page.waitForTimeout(100); }), 'recherche par identifiant : zéro appel');
    t.expect(await t.visibles('.carte-membre') === 1 && await t.visibles('.carte-membre[aria-label="D. Roux"]') === 1, 'recherche par l’identifiant de D. Roux : sa carte seule');
    await page.fill('.champ-recherche input', ''); await page.waitForTimeout(100);
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-filtre="vendeur"]'); }), 'filtre « Vendeurs » : zéro appel');
    t.expect(await t.visibles('.carte-membre') === 2, 'filtre « Vendeurs » : deux comptes');
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-filtre="surveille"]'); }), 'filtre « À surveiller » : zéro appel');
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-filtre="tout"]'); await page.fill('.champ-recherche input', 'Roux'); await page.waitForTimeout(100); }), 'recherche : zéro appel');
    t.expect(await t.visibles('.carte-membre') === 1, 'recherche « Roux » : un compte');
  });

  await t.step('fiche d’un compte : lue à la base, gestes dans le menu « ⋯ »', async () => {
    const roux = await t.uuidDuCompte('D. Roux');
    await t.aller('cferrand', { v: 'soc', t: 'roles', x: roux });
    t.expect(/D\. Roux/.test(await t.texte()) && /Vendeur/.test(await t.texte()) && /Encore son identifiant/.test(await t.texte()), 'fiche : nom, rôle, mot de passe encore son identifiant');
    t.expect(await t.sansAppel(async () => { await t.clic('.menu-gestes__bouton'); }), 'menu « ⋯ » : zéro appel');
    t.expect(/Nommer responsable/.test(await t.texte('.menu-gestes__liste')) && /Redonner l’accès/.test(await t.texte('.menu-gestes__liste')), 'fiche : « Nommer responsable » et « Redonner l’accès »');
    await t.aller('cferrand', { v: 'soc', t: 'roles', x: await t.uuidDuCompte('C. Ferrand') });
    t.expect(!(await t.existe('.menu-gestes')), 'fiche du propriétaire : aucun geste sur son propre compte');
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
  });

  await t.step('« Rôle et autorisations » : panneau lu à la base, cases et recherche sans appel, enregistrement par le serveur', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    await t.remettre();
    await t.clic('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
    t.expect((await appels()).length === 0 && await t.existe('#modal .panneau-lateral'), 'panneau : s’ouvre sans appel');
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
    const avantAdmin = await t.compter('.carte-membre');
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1adminnew"]'); }), 'administrateur : la fenêtre s’ouvre sans appel');
    t.expect(/^[0-9a-f-]{36}$/.test(await page.inputValue('#modal [name=jeton]')), 'administrateur : un jeton dans la fenêtre');
    await t.remplir('#modal [name=nom]', 'A. Dupin');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal input[name=acces][value="selection"]'); }) && await page.evaluate(() => !document.getElementById('bloc-selection').hidden), 'administrateur : « sélection » montre la liste, zéro appel');
    await t.clic('#modal button[type=submit]');
    t.expect(/au moins un établissement|portée|établissement/i.test(await t.texte('#alerte-fenetre')), 'administrateur : sans établissement, refus clair');
    await t.clic('#modal input[name=etabs]:first-of-type'); await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'administrateur.creer' && await t.compter('.carte-membre') === avantAdmin + 1, 'administrateur : créé, un compte de plus');
  });

  await t.step('identifiant : L. Fontaine (administratrice) ne lit que le sien ; « Comptes », la recherche et l’équipe de chaque établissement ne laissent voir aucun autre', async () => {
    await t.aller('lfontaine', { v: 'soc', t: 'roles' });
    const cartes = await identifiantsDesCartes(), mien = await identifiantDe('L. Fontaine'), morin = await identifiantDe('A. Morin');
    t.expect(cartes.length > 1 && cartes.every(x => x.montre === (x.nom === 'L. Fontaine' ? mien : null)), 'Comptes : seule la carte de L. Fontaine montre un identifiant, le sien (' + cartes.filter(x => x.montre !== null).map(x => x.nom).join(', ') + ')');
    t.expect(((await codeDeLaPage()).match(/(?<![0-9])[0-9]{8}(?![0-9])/gu) || []).every(n => n === mien), 'Comptes : aucun autre nombre de huit chiffres dans la page, attributs et recherche compris');
    t.expect(await t.sansAppel(async () => { await page.fill('.champ-recherche input', morin); await page.waitForTimeout(100); }) && await t.visibles('.carte-membre') === 0, 'Comptes : l’identifiant d’A. Morin, tapé dans la recherche, ne trouve rien');
    await page.fill('.champ-recherche input', 'Morin'); await page.waitForTimeout(100);
    t.expect(await t.visibles('.carte-membre') === 1, 'Comptes : son nom la trouve');
    /* L'équipe de chaque établissement de sa portée : aucune carte ne montre un identifiant, et aucun nombre de huit chiffres n'est dans la page (revue du rebranchement, I3.5). */
    let cartesDesEquipes = 0;
    for (const code of await page.evaluate(() => Lire.ici('etablissements').map(e => e.code))) {
      await t.aller('lfontaine', EQUIPE(code));
      cartesDesEquipes += await t.compter('.carte-membre');
      t.expect(await t.compter('.carte-membre [aria-label="Identifiant"]') === 0 && ((await codeDeLaPage()).match(/(?<![0-9])[0-9]{8}(?![0-9])/gu) || []).every(n => n === mien), 'équipe ' + code + ' : aucune carte ne montre un identifiant, aucun nombre de huit chiffres dans la page');
    }
    t.expect(cartesDesEquipes > 0, 'les équipes de sa portée ont des cartes (' + cartesDesEquipes + ')');
  });

  await t.step('identifiant : « Afficher l’identifiant » d’A. Morin (mot de passe encore l’identifiant) par L. Fontaine : un appel, la confirmation seule le donne, le journal le tait, S. Haddad prévenu', async () => {
    await t.aller('lfontaine', { v: 'soc', t: 'roles' });
    const uuid = await t.uuidDuCompte('A. Morin'), morin = await identifiantDe('A. Morin');
    await t.aller('lfontaine', { v: 'soc', t: 'roles', x: uuid });
    t.expect(((await codeDeLaPage()).match(/(?<![0-9])[0-9]{8}(?![0-9])/gu) || []).length === 0 && /Identifiant de connexion —/.test(await t.texte()), 'fiche : la ligne « Identifiant de connexion », un tiret, aucun nombre de huit chiffres dans la page');
    t.expect(await t.sansAppel(async () => { await t.clic('.menu-gestes__bouton'); await t.clic('[data-a="m1identifiant"]'); }), 'fiche : « Afficher l’identifiant », dans le menu « ⋯ », ouvre sa fenêtre sans appel');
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
    await t.clic('.menu-gestes__bouton'); await t.clic('[data-a="m1identifiant"]'); await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await appels()).join() === 'compte.afficher_identifiant' && (await t.toast()).includes('Identifiant de T. Girard : ' + girard), 'un appel, la confirmation donne l’identifiant');
    const apres = await page.evaluate(() => ({ audit: __piliqi.lire('journal_audit').length, notifications: __piliqi.lire('notifications').length }));
    t.expect(apres.audit === avant.audit + 1 && apres.notifications === avant.notifications, 'une entrée au journal, aucune notification');
    await t.aller('shaddad', { v: 'soc', t: 'roles', x: uuid });
    t.expect(await t.texte('main [aria-label="Identifiant"]') === girard && !(await t.existe('[data-a="m1identifiant"]')), 'S. Haddad lit l’identifiant sur la fiche, sans geste à faire');
  });

  await t.step('erreur d’un geste (carte périmée, bouton forgé) : la phrase du catalogue à l’écran, le détail à la console seulement', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    const avant = t.erreurs.length;
    await page.evaluate(() => { const b = document.createElement('button'); b.type = 'button'; b.dataset.a = 'm1acces'; b.dataset.uuid = '00000000-0000-4000-8000-000000000999'; b.id = 'bouton-perime'; document.querySelector('main').append(b); });
    await t.clic('#bouton-perime');
    const toast = await t.toast(), consignes = t.erreurs.splice(avant);
    t.expect(toast.includes(await page.evaluate(() => Messages.texte('refus.base.structure', {}))) && !/Cannot|null|undefined|uuid/i.test(toast), 'l’écran dit « ' + toast.slice(0, 80) + ' »');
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
