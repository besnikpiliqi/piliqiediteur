// Les gestes d'un administrateur et ceux d'un établissement qui attendent leur module, un à un, comme les montrent les
// écrans fi (fiche d'un compte, carte et fiche d'un établissement) : « Modifier la portée et les autorisations de
// société » (administrateur.portee, autorisations.cocher), « Changer de rôle » (compte.modifier), « Transmettre la
// propriété » (son mot de passe vérifié par le serveur, transmission.verifier, puis transition.mem), « Changer de SIRET »
// (sa garde et le mot de passe vérifiés par le serveur, changement_de_siret.verifier), « Indiquer comme principal »
// (transition.etabst) et « Céder » (sa garde, le nom retapé et le mot de passe vérifiés par le serveur,
// cession.verifier, puis transition.etabst).
// Pour chacun : le bouton est montré au compte que la garde autorise et caché aux autres ; la fenêtre s'ouvre sans appel ;
// chaque refus se dit dans l'alerte de la fenêtre ; le geste permis fait son effet ; un geste vérifié par le serveur
// n'écrit rien dans la base, accepté ou refusé (correction 6).
// Usage : node tests/administrateur.js piliqi-demo.html
const fs = require('fs');
const path = require('path');
const { ouvrir, MOT_DE_PASSE } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t, FICHE = uuid => ({ v: 'soc', t: 'roles', x: uuid }), ETABS = { v: 'soc', t: 'etabs' };
  const GESTES_D_ADMINISTRATEUR = ['m1adminmod', 'm1adminrole', 'm1transmettre'];
  /** Les gestes d'administrateur montrés sur la fiche ouverte. */
  const montres = () => page.evaluate(liste => liste.filter(a => document.querySelector(`.fi-hd .acts [data-a="${a}"]`)), GESTES_D_ADMINISTRATEUR);
  const uuidPour = async (cle, nom) => { await t.aller(cle, { v: 'acc' }); return t.uuidDuCompte(nom); };
  const appels = () => page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste).join());
  const alerte = () => t.texte('#modal [role="alert"]');
  const fenetreOuverte = () => t.existe('#modal .fenetre');
  /** L'établissement principal, et un établissement ouvert qui ne l'est pas, lus sur la liste de C. Ferrand. */
  const principalEtAutre = () => page.evaluate(() => { const cartes = [...document.querySelectorAll('.carte-etab')]; return { principal: cartes.find(c => /Établissement principal/.test(c.innerText)).dataset.uuid, autre: cartes.find(c => c.dataset.statut === 'ouvert' && !/Établissement principal/.test(c.innerText)).dataset.uuid }; });
  const fermerLaFenetre = async () => { if (await fenetreOuverte()) await t.clic('#modal [data-a="m1fermerfenetre"]'); };
  /** La base entière, table par table (les tables en service), pour dire qu'un geste n'a rien écrit. */
  const TABLES_LUES = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'demo', 'base', 'tables-en-service.json'), 'utf8'));
  const TABLES = Array.isArray(TABLES_LUES) ? TABLES_LUES : Object.keys(TABLES_LUES);
  const empreinte = () => page.evaluate(ts => JSON.stringify(ts.map(nom => [nom, __piliqi.lire(nom).map(l => JSON.stringify(l)).sort()])), TABLES);

  await t.step('fiche d’un compte : « Modifier la portée », « Changer de rôle » et « Transmettre la propriété » à C. Ferrand sur un administrateur ; « Changer de rôle » seul sur un membre ; rien sur son propre compte', async () => {
    const ferrand = await uuidPour('cferrand', 'L. Ferrand'), lucien = await t.uuidDuCompte('P. Lucien'), proprietaire = await t.uuidDuCompte('C. Ferrand');
    await t.aller('cferrand', FICHE(ferrand));
    t.expect(JSON.stringify(await montres()) === JSON.stringify(GESTES_D_ADMINISTRATEUR), 'C. Ferrand, fiche de L. Ferrand : les trois gestes (' + (await montres()) + ')');
    await t.aller('cferrand', FICHE(lucien));
    t.expect(JSON.stringify(await montres()) === JSON.stringify(['m1adminrole']), 'C. Ferrand, fiche de P. Lucien (responsable) : « Changer de rôle » seul (' + (await montres()) + ')');
    await t.aller('cferrand', FICHE(proprietaire));
    t.expect((await montres()).length === 0, 'C. Ferrand, sa propre fiche : aucun des trois');
    await t.aller('shaddad', { v: 'acc' });
    const blemaire = await t.uuidDuCompte('B. Lemaire'), ecaron = await t.uuidDuCompte('E. Caron'), fontaine = await t.uuidDuCompte('L. Fontaine');
    await t.aller('shaddad', FICHE(blemaire));
    t.expect((await montres()).length === 0, 'S. Haddad, fiche de B. Lemaire (retiré) : aucun des trois');
    await t.aller('shaddad', FICHE(ecaron));
    t.expect(JSON.stringify(await montres()) === JSON.stringify(['m1adminrole']), 'S. Haddad, fiche d’E. Caron (suspendu) : « Changer de rôle » seul (' + (await montres()) + ')');
    await t.aller('shaddad', FICHE(fontaine));
    t.expect(JSON.stringify(await montres()) === JSON.stringify(GESTES_D_ADMINISTRATEUR), 'S. Haddad, fiche de L. Fontaine : les trois gestes (' + (await montres()) + ')');
  });

  await t.step('fiche d’un compte : un administrateur ne voit aucun des trois gestes, sur aucune fiche, et le serveur refuse chacun', async () => {
    for (const cle of ['lferrand', 'lfontaine']) {
      await t.aller(cle, { v: 'acc' });
      const comptes = await page.evaluate(() => Lire.ici('users').map(u => ({ uuid: u.uuid, nom: u.name })));
      let nombre = 0;
      for (const c of comptes) {
        await t.aller(cle, FICHE(c.uuid));
        const m = await montres();
        nombre += 1;
        t.expect(m.length === 0, cle + ', fiche de ' + c.nom + ' : aucun geste d’administrateur (' + m + ')');
      }
      t.expect(nombre > 1, cle + ' : ' + nombre + ' fiches vérifiées');
    }
    await t.aller('lfontaine', { v: 'acc' });
    const refus = await page.evaluate(async () => {
      const autre = Lire.ici('users').find(u => u.name === 'H. Perrin'), moi = Lire.ici('users').find(u => u.name === 'S. Haddad') || null;
      const sorties = [];
      for (const [geste, donnees] of [['administrateur.portee', { compte: autre.uuid, tous: true, etablissements: [] }], ['compte.modifier', { compte: autre.uuid, role: 'administrateur', tous: true, etablissements: [] }]]) {
        const r = await serveur(geste, donnees);
        sorties.push(geste + ' : ' + (r.ok ? 'accepté' : 'refusé'));
      }
      return sorties.concat(moi === null ? [] : ['propriétaire lu']);
    });
    t.expect(refus.slice(0, 2).every(x => /refusé$/.test(x)), 'L. Fontaine : le serveur refuse « Modifier la portée » et « Changer de rôle » (' + refus + ')');
  });

  await t.step('établissements : S. Haddad (propriétaire) a « Céder » sur chaque carte ; L. Fontaine (accès à tous) a « Changer de SIRET » et « Indiquer comme principal » mais jamais « Céder »', async () => {
    await t.aller('shaddad', ETABS);
    const cartes = await t.compter('.carte-etab'), cessions = await t.compter('.carte-etab [data-a="m1ceder"]');
    t.expect(cartes > 0 && cessions === cartes, 'S. Haddad : « Céder » sur chacune des ' + cartes + ' cartes (' + cessions + ')');
    await t.aller('lfontaine', ETABS);
    const entrees = await page.evaluate(() => [...document.querySelectorAll('.carte-etab')].map(c => [c.querySelector('.code-etab').textContent, [...c.querySelectorAll('.menu-gestes__geste')].map(b => b.dataset.a).sort().join()]));
    t.expect(entrees.length === 3 && entrees.every(([code, e]) => (code === 'PAR' ? e === 'm1fermer,m1siret' : e === 'm1fermer,m1principal,m1siret')), 'L. Fontaine : « Changer de SIRET » et « Fermer » partout, « Indiquer comme principal » sauf sur l’établissement principal (PAR), jamais « Céder » (' + JSON.stringify(entrees) + ')');
  });

  await t.step('« Modifier la portée et les autorisations de société » : la fenêtre s’ouvre sans appel ; une sélection vide est refusée dans l’alerte ; la portée et les cases changent chacune par son geste', async () => {
    const fontaine = await uuidPour('shaddad', 'L. Fontaine');
    await t.aller('shaddad', FICHE(fontaine));
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1adminmod"]'); }) && await t.existe('#f-m1adminportee') && await t.existe('#f-m1adminsociete'), 'S. Haddad : la fenêtre s’ouvre sans appel, avec la portée et les autorisations de société');
    t.expect(await page.evaluate(() => document.querySelector('#f-m1adminportee input[name="acces"][value="tous"]').checked), 'L. Fontaine a l’accès à tous les établissements : « Tous » est coché');
    await t.clic('#f-m1adminportee input[name="acces"][value="selection"]');
    t.expect(await t.visibles('#f-m1adminportee #bloc-selection') === 1, 'la liste des établissements apparaît sans appel');
    await t.remettre(); await t.clic('button[form="f-m1adminportee"]');
    t.expect(await appels() === 'administrateur.portee' && /\S/.test(await alerte()) && await fenetreOuverte(), 'une sélection vide : un appel, refusé, dit dans l’alerte (' + await alerte() + ')');
    const etab = await page.evaluate(() => document.querySelector('#f-m1adminportee input[name="etabs"]').value);
    await t.clic(`#f-m1adminportee input[name="etabs"][value="${etab}"]`);
    await t.remettre(); await t.clic('button[form="f-m1adminportee"]');
    t.expect(await appels() === 'administrateur.portee' && !(await fenetreOuverte()), 'un établissement choisi : un appel accepté, la fenêtre se ferme (' + await appels() + ')');
    t.expect(await page.evaluate(([u, e]) => { const a = Lire.ici('affectations').filter(x => x.user === u); return a.length === 1 && a[0].etablissement === e; }, [fontaine, etab]) && /^(?!.*Tous les établissements, présents et futurs)/.test(await t.texte()), 'la fiche : L. Fontaine n’a plus que cet établissement');
    await t.clic('[data-a="m1adminmod"]');
    const avant = await page.evaluate(() => [...document.querySelectorAll('#f-m1adminsociete input[name="societe"]:checked')].map(c => c.value));
    t.expect(avant.length > 0, 'les autorisations de société de L. Fontaine sont cochées (' + avant.length + ')');
    await t.clic(`#f-m1adminsociete input[name="societe"][value="${avant[0]}"]`);
    await t.remettre(); await t.clic('button[form="f-m1adminsociete"]');
    t.expect(await appels() === 'autorisations.cocher' && !(await fenetreOuverte()), 'une autorisation décochée : un appel accepté, la fenêtre se ferme (' + await appels() + ')');
    t.expect(await page.evaluate(([u, k]) => !Lire.ici('autorisations_societe').some(x => x.user === u && x.autorisation === k), [fontaine, avant[0]]), 'la base : l’autorisation ' + avant[0] + ' est retirée');
    await t.clic('[data-a="m1adminmod"]'); await fermerLaFenetre();
    t.expect(!(await fenetreOuverte()), '« Annuler » ferme la fenêtre');
  });

  await t.step('« Changer de rôle » : un membre devient administrateur, puis l’administrateur redevient membre de l’établissement de son identifiant ; chaque geste est un appel de compte.modifier', async () => {
    const lucien = await uuidPour('cferrand', 'P. Lucien');
    await t.aller('cferrand', FICHE(lucien));
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1adminrole"]'); }) && /Devenir administrateur/.test(await t.texte('#modal')), 'C. Ferrand : la fenêtre « Changer de rôle » de P. Lucien s’ouvre sans appel');
    await t.clic('#f-m1adminrole input[name="acces"][value="selection"]');
    await t.remettre(); await t.clic('button[form="f-m1adminrole"]');
    t.expect(await appels() === 'compte.modifier' && /\S/.test(await alerte()) && await fenetreOuverte(), 'sélection vide : refusée dans l’alerte (' + await alerte() + ')');
    await t.clic('#f-m1adminrole input[name="acces"][value="tous"]');
    await t.remettre(); await t.clic('button[form="f-m1adminrole"]');
    t.expect(await appels() === 'compte.modifier' && !(await fenetreOuverte()), 'tous les établissements : un appel accepté');
    t.expect(await page.evaluate(u => Lire.parUuid('users', u).role_societe === 'administrateur', lucien) && /Rôle dans la société Administrateur/.test(await t.texte()), 'la fiche de P. Lucien : administrateur');
    t.expect(JSON.stringify(await montres()) === JSON.stringify(GESTES_D_ADMINISTRATEUR), 'les trois gestes d’administrateur apparaissent sur sa fiche (' + (await montres()) + ')');
    await t.clic('[data-a="m1adminrole"]');
    t.expect(await t.existe('#f-m1adminrole input[name="role"]') && /Changer le rôle/.test(await t.texte('#modal')), 'l’administrateur redevient membre : les rôles vendeur, observateur, responsable sont proposés');
    await t.clic('#f-m1adminrole label:has(input[name="role"][value="vendeur"])');
    await t.remettre(); await t.clic('button[form="f-m1adminrole"]');
    t.expect(await appels() === 'compte.modifier' && !(await fenetreOuverte()) && await page.evaluate(u => Lire.parUuid('users', u).role_societe === 'membre', lucien), 'vendeur : un appel accepté, le compte est de nouveau un membre');
    t.expect(await page.evaluate(u => Lire.ici('identifiants').some(i => i.user === u), lucien), 'le compte garde son identifiant');
  });

  await t.step('« Transmettre la propriété » : un mot de passe faux est refusé par le serveur (transmission.verifier), dit dans l’alerte de la fenêtre, qui reste ouverte ; rien n’est écrit dans la base, rien n’est gardé dans la page, aucune annonce, la fiche ne montre aucun lien envoyé (défaut 3)', async () => {
    const fontaine = await uuidPour('shaddad', 'L. Fontaine');
    await t.aller('shaddad', FICHE(fontaine));
    t.expect(TABLES.length > 10 && TABLES.includes('journal_audit') && TABLES.includes('users'), 'les tables en service sont lues (' + TABLES.length + ')');
    t.expect(!/Lien envoyé/.test(await t.texte()), 'la fiche de L. Fontaine : aucune transmission en attente');
    const avant = await empreinte();
    await t.clic('[data-a="m1transmettre"]');
    for (const faux of ['faux-mot-de-passe', MOT_DE_PASSE + 'x', MOT_DE_PASSE.slice(1)]) {
      await page.evaluate(() => document.querySelectorAll('#toasts .toast').forEach(x => x.remove()));
      await t.remettre(); await t.remplir('#f-m1transmettre input[name="mdp"]', faux); await t.clic('button[form="f-m1transmettre"]');
      t.expect(await appels() === 'transmission.verifier' && await alerte() === 'Le mot de passe est incorrect.' && await fenetreOuverte(), 'un mot de passe faux : un appel, refusé par le serveur, l’alerte de la fenêtre le dit, la fenêtre reste ouverte (' + await appels() + ' : ' + await alerte() + ')');
      t.expect(await empreinte() === avant, 'un mot de passe faux : rien n’est écrit dans la base, table par table');
      t.expect(await page.evaluate(u => !Object.prototype.hasOwnProperty.call(transitionsM1().transmissions, u), fontaine), 'un mot de passe faux : rien n’est gardé dans la page');
      t.expect(!/Un lien a été envoyé/.test(await t.toast()), 'un mot de passe faux : aucune annonce de lien envoyé (' + await t.toast() + ')');
    }
    await fermerLaFenetre();
    t.expect(!/Lien envoyé/.test(await t.texte()) && await empreinte() === avant, 'la fenêtre fermée : la fiche ne montre aucun lien envoyé, la base est celle d’avant');
  });

  await t.step('« Transmettre la propriété » : la fenêtre s’ouvre sans appel au serveur ; sans mot de passe ou sans adresse e-mail, l’alerte le dit, sans appel ; le bon mot de passe est vérifié par le serveur (transmission.verifier), qui n’écrit rien ; accepté, la fiche montre le lien envoyé', async () => {
    const ferrand = await uuidPour('cferrand', 'L. Ferrand');
    await t.aller('cferrand', FICHE(ferrand));
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1transmettre"]'); }), 'C. Ferrand : la fenêtre s’ouvre sans appel');
    await t.remplir('#f-m1transmettre input[name="mdp"]', MOT_DE_PASSE); await t.clic('button[form="f-m1transmettre"]');
    t.expect(/adresse e-mail/.test(await alerte()) && await fenetreOuverte(), 'L. Ferrand n’a pas d’adresse e-mail : l’alerte le dit (' + await alerte() + ')');
    await fermerLaFenetre();
    const fontaine = await uuidPour('shaddad', 'L. Fontaine');
    await t.aller('shaddad', FICHE(fontaine));
    await t.clic('[data-a="m1transmettre"]');
    await t.remettre(); await t.clic('button[form="f-m1transmettre"]');
    t.expect(/mot de passe/.test(await alerte()) && await fenetreOuverte() && await appels() === '', 'sans mot de passe : l’alerte le dit, sans appel (' + await alerte() + ')');
    const avant = await empreinte();
    await t.remettre(); await t.remplir('#f-m1transmettre input[name="mdp"]', MOT_DE_PASSE); await t.clic('button[form="f-m1transmettre"]');
    t.expect(await appels() === 'transmission.verifier' && !(await fenetreOuverte()) && /Un lien a été envoyé/.test(await t.toast()), 'accepté : un appel, le mot de passe vérifié par le serveur ; la fenêtre se ferme, l’annonce est faite (' + (await t.toast()).slice(0, 60) + ')');
    t.expect(await empreinte() === avant, 'accepté : le serveur n’écrit rien dans la base (la transmission en attente est gardée dans la page jusqu’au module 2)');
    t.expect(/Transmission de la propriété Lien envoyé, valable jusqu’au/.test(await t.texte()), 'la fiche montre la transmission en attente');
  });

  await t.step('« Changer de SIRET » : montré à qui a l’accès à tous les établissements, sur un établissement ouvert ; un NIC faux ou inconnu du répertoire est refusé dans l’alerte, sans appel ; un mot de passe absent ou faux est refusé par le serveur (changement_de_siret.verifier), « Le mot de passe est incorrect. », sans rien écrire ; un NIC connu et le bon mot de passe sont acceptés, sans rien écrire (correction 6)', async () => {
    await t.aller('cferrand', ETABS);
    const lyo = (await principalEtAutre()).autre;
    await t.clic(`.carte-etab[data-uuid="${lyo}"] .menu-gestes__bouton`);
    t.expect(await t.sansAppel(async () => { await t.clic(`.carte-etab[data-uuid="${lyo}"] [data-a="m1siret"]`); }) && /Changer de SIRET/.test(await t.texte('#modal')), 'C. Ferrand : la fenêtre s’ouvre sans appel');
    const avant = await empreinte();
    await t.remplir('#f-m1siret input[name="nic"]', '12'); await t.remplir('#f-m1siret input[name="mdp"]', MOT_DE_PASSE); await t.remettre(); await t.clic('button[form="f-m1siret"]');
    t.expect(/5 chiffres/.test(await alerte()) && await appels() === '', 'un NIC de 2 chiffres : « Le NIC compte 5 chiffres. », sans appel (' + await alerte() + ')');
    const inconnu = await page.evaluate(() => { const connus = new Set(Services.insee.etablissements().map(x => x.siret.slice(9))); for (let n = 99990; n < 99999; n++) if (!connus.has(String(n))) return String(n); return null; });
    await t.remplir('#f-m1siret input[name="nic"]', inconnu); await t.remettre(); await t.clic('button[form="f-m1siret"]');
    t.expect(/répertoire/.test(await alerte()) && await fenetreOuverte() && await appels() === '', 'un NIC absent du répertoire : refusé, sans appel (' + await alerte() + ')');
    const connu = await page.evaluate(() => Services.insee.etablissements()[0].siret.slice(9));
    for (const [cas, mdp] of [['sans mot de passe', ''], ['un mot de passe faux', MOT_DE_PASSE + 'x'], ['un autre mot de passe', 'mauvais-mot-de-passe']]) {
      await t.remplir('#f-m1siret input[name="nic"]', connu); await t.remplir('#f-m1siret input[name="mdp"]', mdp); await t.remettre(); await t.clic('button[form="f-m1siret"]');
      t.expect(await alerte() === 'Le mot de passe est incorrect.' && await fenetreOuverte() && await appels() === 'changement_de_siret.verifier' && !/libre/.test(await t.toast()), cas + ' : un appel, refusé par le serveur, « Le mot de passe est incorrect. » dans l’alerte, la fenêtre reste ouverte (' + await appels() + ' : ' + await alerte() + ')');
      t.expect(await empreinte() === avant, cas + ' : rien n’est écrit dans la base');
    }
    await t.remplir('#f-m1siret input[name="mdp"]', MOT_DE_PASSE); await t.remettre(); await t.clic('button[form="f-m1siret"]');
    t.expect(!(await fenetreOuverte()) && await appels() === 'changement_de_siret.verifier' && /libre/.test(await t.toast()), 'un NIC connu et le bon mot de passe : un appel, accepté par le serveur, la fenêtre se ferme (' + (await t.toast()).slice(0, 70) + ')');
    t.expect(await empreinte() === avant, 'accepté : le serveur n’écrit rien dans la base');
  });

  await t.step('« Changer de SIRET », « Indiquer comme principal » et « Céder » : montrés selon la garde de la fiche et de la carte, cachés aux autres', async () => {
    const lignes = [['cferrand', ['m1siret', 'm1principal', 'm1fermer', 'm1ceder'], 'propriétaire, établissement ouvert'], ['lferrand', ['m1fermer'], 'administratrice d’une sélection']];
    for (const [cle, attendus, qui] of lignes) {
      await t.aller(cle, ETABS);
      const carte = cle === 'cferrand' ? (await principalEtAutre()).autre : await t.uuidDe('FDF');
      await t.clic(`.carte-etab[data-uuid="${carte}"] .menu-gestes__bouton`);
      const entrees = await page.evaluate(c => [...document.querySelectorAll(`.carte-etab[data-uuid="${c}"] .menu-gestes__geste`)].map(b => b.dataset.a).sort(), carte);
      t.expect(JSON.stringify(entrees) === JSON.stringify(attendus.slice().sort()), cle + ' (' + qui + ') : ' + entrees + ' attendues ' + attendus);
    }
    await t.aller('cferrand', ETABS);
    const { principal } = await principalEtAutre();
    await t.clic(`.carte-etab[data-uuid="${principal}"] .menu-gestes__bouton`);
    t.expect(!(await t.existe(`.carte-etab[data-uuid="${principal}"] [data-a="m1principal"]`)) && await t.existe(`.carte-etab[data-uuid="${principal}"] [data-a="m1siret"]`), 'l’établissement principal : « Changer de SIRET » sans « Indiquer comme principal »');
    const gus = await t.uuidDe('GUS');
    await t.clic(`.carte-etab[data-uuid="${gus}"] .menu-gestes__bouton`);
    const fermee = await page.evaluate(c => [...document.querySelectorAll(`.carte-etab[data-uuid="${c}"] .menu-gestes__geste`)].map(b => b.dataset.a).sort(), gus);
    t.expect(JSON.stringify(fermee) === JSON.stringify(['m1ceder', 'm1rouvrir']), 'un établissement fermé : « Rouvrir » et « Céder » seuls (' + fermee + ')');
    /* Le bouton suit la garde de son geste (correction 6) : sur chaque carte et chaque fiche d'établissement, pour chaque
       compte de l'espace de la société, « Changer de SIRET » ⇔ changement_de_siret.verifier, « Céder » ⇔ cession.verifier. */
    for (const cle of ['cferrand', 'lferrand', 'shaddad', 'lfontaine']) {
      await t.aller(cle, ETABS);
      const ecarts = await page.evaluate(() => [...document.querySelectorAll('.carte-etab')].flatMap(carte => {
        const g = Autorisations.gestesSurLEtablissement(carte.dataset.uuid), a = sel => !!carte.querySelector(`[data-a="${sel}"]`);
        return [['m1siret', 'changement_de_siret.verifier'], ['m1ceder', 'cession.verifier']].filter(([b, geste]) => a(b) !== g.includes(geste)).map(([b, geste]) => carte.querySelector('.code-etab').textContent + ' : ' + b + ' ' + a(b) + ', ' + geste + ' ' + g.includes(geste));
      }));
      const proposes = await page.evaluate(() => Lire.ici('etablissements').map(e => Autorisations.gestesSurLEtablissement(e.uuid).filter(g => g === 'changement_de_siret.verifier' || g === 'cession.verifier').join('+')).join(' '));
      t.expect(ecarts.length === 0, cle + ', Établissements : « Changer de SIRET » et « Céder » suivent la garde de leur geste (' + ecarts.join(' | ') + ' ; proposés : ' + proposes + ')');
      for (const uuid of await page.evaluate(() => Lire.ici('etablissements').map(e => e.uuid))) {
        await t.aller(cle, { v: 'soc', t: 'etabs', x: uuid });
        const fiche = await page.evaluate(u => { const g = Autorisations.gestesSurLEtablissement(u), a = sel => !!document.querySelector(`main [data-a="${sel}"]`); return [['m1siret', 'changement_de_siret.verifier'], ['m1ceder', 'cession.verifier']].filter(([b, geste]) => a(b) !== g.includes(geste)).map(([b, geste]) => b + ' ' + a(b) + ', ' + geste + ' ' + g.includes(geste)); }, uuid);
        t.expect(fiche.length === 0, cle + ', fiche ' + uuid.slice(0, 8) + ' : les boutons suivent la garde (' + fiche.join(' | ') + ')');
      }
    }
    await t.aller('lferrand', ETABS);
    const refusAdministratrice = await page.evaluate(async ([mdp]) => { const e = Lire.ici('etablissements').find(x => x.statut === 'actif'); const r = await serveur('cession.verifier', { etablissement: e.uuid, nom: e.nom, mot_de_passe: mdp }); return r.ok ? 'accepté' : Messages.texte(r.refus.cle_message, r.refus.parametres); }, [MOT_DE_PASSE]);
    t.expect(refusAdministratrice === 'Votre compte n’a pas l’autorisation « Propriétaire de la société ».', 'L. Ferrand (administratrice) : le serveur refuse la cession, même avec son mot de passe (' + refusAdministratrice + ')');
    const refusSiret = await page.evaluate(async ([mdp]) => { const e = Lire.ici('etablissements').find(x => x.statut === 'actif'); const r = await serveur('changement_de_siret.verifier', { etablissement: e.uuid, mot_de_passe: mdp }); return r.ok ? 'accepté' : Messages.texte(r.refus.cle_message, r.refus.parametres); }, [MOT_DE_PASSE]);
    t.expect(/^Votre compte n’a pas l’autorisation « Accès à tous les établissements de la société »\.$/.test(refusSiret), 'L. Ferrand (une sélection) : le serveur refuse le changement de SIRET (' + refusSiret + ')');
  });

  await t.step('« Indiquer comme principal » : sans appel, l’établissement porte la pastille, l’ancien la perd et retrouve l’entrée', async () => {
    await t.aller('cferrand', ETABS);
    const { principal: ancien, autre: lyo } = await principalEtAutre();
    await t.clic(`.carte-etab[data-uuid="${lyo}"] .menu-gestes__bouton`);
    t.expect(await t.sansAppel(async () => { await t.clic(`.carte-etab[data-uuid="${lyo}"] [data-a="m1principal"]`); }), 'la fenêtre s’ouvre sans appel');
    await t.remettre(); await t.clic('button[form="f-m1principal"]');
    t.expect(!(await fenetreOuverte()) && await appels() === '', 'confirmé : la fenêtre se ferme, aucun appel');
    t.expect(/Établissement principal/.test(await t.texte(`.carte-etab[data-uuid="${lyo}"]`)) && !/Établissement principal/.test(await t.texte(`.carte-etab[data-uuid="${ancien}"]`)), 'la pastille passe de l’ancien à Lyon');
    await t.clic(`.carte-etab[data-uuid="${ancien}"] .menu-gestes__bouton`);
    t.expect(await t.existe(`.carte-etab[data-uuid="${ancien}"] [data-a="m1principal"]`) && !(await t.existe(`.carte-etab[data-uuid="${lyo}"] [data-a="m1principal"]`)), 'l’ancien retrouve « Indiquer comme principal », Lyon ne l’a plus');
  });

  await t.step('« Céder l’établissement » : le nom retapé et le mot de passe sont vérifiés par le serveur (cession.verifier) ; un nom faux, un mot de passe absent ou faux sont refusés dans l’alerte, sans rien écrire ni rien céder ; accepté, rien n’est écrit dans la base, la cession se lit sur la carte et retire les gestes de l’établissement (correction 6)', async () => {
    await t.aller('cferrand', ETABS);
    const lyo = (await principalEtAutre()).autre;
    const avant = await empreinte();
    const cede = () => page.evaluate(u => estCedeM1(Lire.parUuid('etablissements', u)), lyo);
    await t.clic(`.carte-etab[data-uuid="${lyo}"] .menu-gestes__bouton`);
    t.expect(await t.sansAppel(async () => { await t.clic(`.carte-etab[data-uuid="${lyo}"] [data-a="m1ceder"]`); }), 'la fenêtre s’ouvre sans appel');
    await t.remplir('#f-m1ceder input[name="nom"]', 'Autre nom'); await t.remplir('#f-m1ceder input[name="mdp"]', MOT_DE_PASSE); await t.remettre(); await t.clic('button[form="f-m1ceder"]');
    t.expect(await alerte() === 'Le nom retapé n’est pas celui de l’établissement.' && await fenetreOuverte() && await appels() === 'cession.verifier' && !(await cede()), 'un nom faux : un appel, refusé par le serveur dans l’alerte, rien n’est cédé (' + await alerte() + ')');
    const nom = await page.evaluate(u => Lire.parUuid('etablissements', u).nom, lyo);
    for (const [cas, mdp] of [['sans mot de passe', ''], ['un mot de passe faux', MOT_DE_PASSE + 'x'], ['un autre mot de passe', 'mauvais-mot-de-passe']]) {
      await t.remplir('#f-m1ceder input[name="nom"]', nom); await t.remplir('#f-m1ceder input[name="mdp"]', mdp); await t.remettre(); await t.clic('button[form="f-m1ceder"]');
      t.expect(await alerte() === 'Le mot de passe est incorrect.' && await fenetreOuverte() && await appels() === 'cession.verifier' && !(await cede()), cas + ' : un appel, refusé par le serveur, « Le mot de passe est incorrect. » dans l’alerte, rien n’est cédé (' + await appels() + ' : ' + await alerte() + ')');
    }
    t.expect(await empreinte() === avant, 'les refus n’écrivent rien dans la base');
    await t.remplir('#f-m1ceder input[name="mdp"]', MOT_DE_PASSE); await t.remettre(); await t.clic('button[form="f-m1ceder"]');
    t.expect(!(await fenetreOuverte()) && await appels() === 'cession.verifier' && /Cession enregistrée/.test(await t.texte(`.carte-etab[data-uuid="${lyo}"]`)), 'la cession : un appel, accepté par le serveur ; la fenêtre se ferme, la carte dit « Cession enregistrée » (' + await appels() + ')');
    t.expect(await empreinte() === avant, 'accepté : le serveur n’écrit rien dans la base (la cession est gardée dans la page jusqu’à son module)');
    t.expect(!(await t.existe(`.carte-etab[data-uuid="${lyo}"] [data-a="m1siret"], .carte-etab[data-uuid="${lyo}"] [data-a="m1principal"], .carte-etab[data-uuid="${lyo}"] [data-a="m1ceder"]`)), 'l’établissement cédé n’a plus ni « Changer de SIRET », ni « Indiquer comme principal », ni « Céder »');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    t.expect(!(await t.existe('[data-a="m1siret"], [data-a="m1principal"], [data-a="m1ceder"]')) && /Cession enregistrée/.test(await t.texte()), 'sa fiche : la même chose');
  });

  await t.step('une carte périmée, un bouton forgé : un compte ou un établissement qui n’existe plus dans la portée dit « introuvable » sans erreur technique', async () => {
    await t.aller('cferrand', ETABS);
    for (const a of ['m1adminmod', 'm1adminrole', 'm1transmettre', 'm1siret', 'm1principal', 'm1ceder']) {
      const rendu = await page.evaluate(a => { A[a]({ uuid: '00000000-0000-4000-8000-000000000000' }); return document.querySelector('#modal .fenetre') === null; }, a);
      t.expect(rendu, a + ' sur un uuid inconnu : aucune fenêtre ne s’ouvre');
    }
    t.expect(/Page introuvable\./.test(await t.toast()), 'l’alerte du catalogue « Page introuvable. » est dite (' + await t.toast() + ')');
    for (const [formulaire, champs] of [['m1adminportee', { compte: 'x', acces: 'tous' }], ['m1adminsociete', { compte: 'x' }], ['m1adminrole', { compte: 'x' }], ['m1transmettre', { compte: 'x', mdp: 'a' }], ['m1siret', { etab: 'x', nic: '00038', mdp: 'a' }], ['m1principal', { etab: 'x' }], ['m1ceder', { etab: 'x', nom: 'a', mdp: 'a' }]]) {
      await page.evaluate(() => document.querySelectorAll('#toasts .toast').forEach(x => x.remove()));
      await t.remettre();
      await page.evaluate(([f, c]) => { document.getElementById('formulaire-perime')?.remove(); const form = document.createElement('form'); form.id = 'formulaire-perime'; form.dataset.f = f; Object.entries(c).forEach(([k, v]) => { const i = document.createElement('input'); i.name = k; i.value = k === 'compte' || k === 'etab' ? '00000000-0000-4000-8000-000000000999' : v; form.append(i); }); document.querySelector('main').append(form); form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true })); }, [formulaire, champs]);
      await t.attendre();
      const toast = await t.toast();
      const nombre = await page.evaluate(() => __piliqi.compteur.lire().length), serveurLit = ['m1adminportee', 'm1adminsociete'].includes(formulaire);
      t.expect(/Page introuvable\./.test(toast) && nombre === (serveurLit ? 1 : 0), 'le formulaire ' + formulaire + ' d’une ligne qui n’existe plus : « Page introuvable. »' + (serveurLit ? ' dite par le serveur (un appel)' : ', aucun appel') + ' (' + toast.slice(0, 60) + ', ' + nombre + ')');
    }
    t.expect(!/Erreur|erreur technique/.test(await t.toast()), 'aucune erreur technique n’est affichée');
  });

  await t.step('un administrateur ne lit pas la fiche d’un autre administrateur, et le serveur refuse les deux gestes sur lui', async () => {
    await t.aller('shaddad', { v: 'soc', t: 'roles' });
    const cree = await page.evaluate(async () => { const r = await serveur('administrateur.creer', { nom: 'A. Second', tous: true, etablissements: [] }, { jeton: '00000000-0000-4000-8000-00000000a201' }); return r.ok; });
    t.expect(cree === true, 'S. Haddad crée un second administrateur (A. Second)');
    const second = await t.uuidDuCompte('A. Second');
    await t.aller('lfontaine', FICHE(second));
    t.expect(/Page introuvable\./.test(await t.texte('main')) && (await montres()).length === 0, 'L. Fontaine, fiche d’un autre administrateur : un administrateur ne lit pas la fiche d’un autre administrateur (« Page introuvable. »), donc aucun geste d’administrateur (' + (await montres()) + ')');
    const refus = await page.evaluate(async u => { const sorties = []; for (const [geste, donnees] of [['administrateur.portee', { compte: u, tous: true, etablissements: [] }], ['compte.modifier', { compte: u, role: 'administrateur', tous: true, etablissements: [] }]]) { const r = await serveur(geste, donnees); sorties.push(r.ok ? 'accepté' : 'refusé'); } return sorties; }, second);
    t.expect(refus.every(x => x === 'refusé'), 'L. Fontaine : le serveur refuse les deux gestes sur cet administrateur (' + refus + ')');
  });

  await t.step('« Céder » et « Transmettre la propriété » : chaque condition que contrôle l’écran ou le serveur, refusée et permise (le mot de passe de la transmission et la garde de la cession sont vérifiés par le serveur ; la maquette ne compare l’adresse qu’au propriétaire de la société et ne lit pas les caisses personnelles) ; un établissement cédé n’a plus ni « Fermer » ni « Rouvrir » (m5, m6)', async () => {
    /* Chaque condition que contrôle l'écran de la transmission, une à une, sur des lignes faites par le test : les
       données fictives n'ont ni inscription close, ni administrateur dont l'adresse est celle du propriétaire. Les
       conditions de la cession (le propriétaire seul, une société validée, un établissement pas encore cédé) sont celles
       de la garde de cession.verifier, que tests/base/gestes.test.js éprouve une à une (correction 6). */
    const conditions = await page.evaluate(() => {
      const prop = { role: 'prop', uuid: 'u-prop' }, validee = { validee_le: '2026-01-05T09:00:00.000Z', close_le: null };
      const admin = { uuid: 'u-adm', role_societe: 'administrateur', statut: 'actif', mot_de_passe_est_l_identifiant: false, email: 'a.dupont@exemple.example' };
      const T = o => refusDeLaTransmissionM1({ moi: prop, societe: validee, compte: admin, proprietaires: [{ email: 'p.martin@exemple.example' }], motDePasse: 'x', ...o });
      return {
        transmission: [T({}), T({ moi: { role: 'admin', uuid: 'u-x' } }), T({ societe: { ...validee, close_le: '2027-01-01T00:00:00.000Z' } }), T({ societe: null }), T({ compte: { ...admin, role_societe: 'membre' } }), T({ compte: { ...admin, uuid: 'u-prop' } }),
          T({ compte: { ...admin, statut: 'suspendu' } }), T({ compte: { ...admin, statut: 'retire' } }), T({ motDePasse: '' }), T({ compte: { ...admin, mot_de_passe_est_l_identifiant: true } }), T({ compte: { ...admin, mot_de_passe_est_l_identifiant: null } }),
          T({ compte: { ...admin, email: null } }), T({ compte: { ...admin, email: '' } }), T({ proprietaires: [{ email: ' A.Dupont@Exemple.example ' }] }), T({ proprietaires: [{ email: null }, { email: 'p.martin@exemple.example' }] })],
      };
    });
    const [tOk, tAdmin, tClose, tSansSociete, tMembre, tSoi, tSuspendu, tRetire, tMdp, tIdent, tIdentNul, tSansEmail, tEmailVide, tAdresse, tAutreAdresse] = conditions.transmission;
    t.expect(tOk === null && tAutreAdresse === null, 'Transmettre : permis pour un administrateur actif, avec son mot de passe et son adresse, différente de celle du propriétaire');
    t.expect(/Seul le propriétaire/.test(tAdmin), 'Transmettre : refusé à un autre compte que le propriétaire (' + tAdmin + ')');
    t.expect(/inscription de votre société est close/.test(tClose) && tSansSociete === tClose, 'Transmettre : refusé quand l’inscription de la société est close (' + tClose + ')');
    t.expect(/administrateur de la société/.test(tMembre) && tSoi === tMembre, 'Transmettre : refusé à un compte de membre et à soi-même (' + tMembre + ')');
    t.expect(/administrateur actif/.test(tSuspendu) && tRetire === tSuspendu, 'Transmettre : refusé à un administrateur suspendu ou retiré (' + tSuspendu + ')');
    t.expect(tMdp === 'Saisissez votre mot de passe.', 'Transmettre : refusé sans le mot de passe du propriétaire');
    t.expect(/pas encore choisi son propre mot de passe/.test(tIdent) && tIdentNul === tIdent, 'Transmettre : refusé tant que son mot de passe est son identifiant, ou que l’état n’est pas lu (' + tIdent + ')');
    t.expect(/adresse e-mail/.test(tSansEmail) && tEmailVide === tSansEmail, 'Transmettre : refusé sans adresse e-mail (' + tSansEmail + ')');
    t.expect(/votre adresse de connexion/.test(tAdresse), 'Transmettre : refusé quand son adresse est celle du propriétaire, à la casse et aux blancs près (' + tAdresse + ')');

    /* Céder, à l'écran : un établissement cédé n'a plus ni « Fermer » ni « Rouvrir ». */
    await t.aller('cferrand', ETABS);
    const entreesDe = code => page.evaluate(c => { const carte = [...document.querySelectorAll('.carte-etab')].find(x => x.querySelector('.code-etab').textContent === c); return carte ? [...carte.querySelectorAll('.menu-gestes__geste')].map(b => b.dataset.a).sort() : null; }, code);
    const gus = await t.uuidDe('GUS'), avantGus = await entreesDe('GUS');
    t.expect(JSON.stringify(avantGus) === JSON.stringify(['m1ceder', 'm1rouvrir']), 'Gustavia, fermé, pas encore cédé : « Rouvrir » et « Céder » (' + avantGus + ')');
    await t.clic(`.carte-etab[data-uuid="${gus}"] .menu-gestes__bouton`); await t.clic(`.carte-etab[data-uuid="${gus}"] [data-a="m1ceder"]`);
    await t.remplir('#f-m1ceder input[name="nom"]', await page.evaluate(u => Lire.parUuid('etablissements', u).nom, gus)); await t.remplir('#f-m1ceder input[name="mdp"]', MOT_DE_PASSE);
    await t.remettre(); await t.clic('button[form="f-m1ceder"]');
    t.expect(!(await fenetreOuverte()) && await appels() === 'cession.verifier' && /Cession enregistrée/.test(await t.texte(`.carte-etab[data-uuid="${gus}"]`)), 'Gustavia, déjà fermé : la cession est permise par le serveur, sans le rouvrir (' + await appels() + ')');
    const apresGus = await entreesDe('GUS');
    t.expect(apresGus !== null && apresGus.length === 0, 'Gustavia cédé : ni « Rouvrir », ni « Fermer », ni « Céder » (' + apresGus + ')');
    const cedeOuvert = await page.evaluate(() => { const e = Lire.ici('etablissements').find(x => estCedeM1(x) && x.statut === 'actif'); return e ? { uuid: e.uuid, code: e.code, fermer: Autorisations.gestesSurLEtablissement(e.uuid).includes('etablissement.fermer') } : null; });
    const entreesCede = cedeOuvert === null ? null : await entreesDe(cedeOuvert.code);
    t.expect(cedeOuvert !== null && cedeOuvert.fermer && entreesCede !== null && !entreesCede.includes('m1fermer') && !entreesCede.includes('m1rouvrir'), 'l’établissement cédé à l’étape d’avant, encore ouvert pour la base (' + (cedeOuvert && cedeOuvert.code) + ') : la garde permet « Fermer », la carte ne le montre pas (' + entreesCede + ')');
    /* La base ne connaît pas encore la cession que la page garde : sa garde propose encore « Céder » et « Changer de
       SIRET », la carte ne les montre pas, et leur formulaire, envoyé quand même, est refusé par l'écran sans appel. */
    const gardesDuCede = await page.evaluate(u => Autorisations.gestesSurLEtablissement(u).filter(g => g === 'cession.verifier' || g === 'changement_de_siret.verifier').sort().join(), cedeOuvert.uuid);
    t.expect(gardesDuCede === 'cession.verifier,changement_de_siret.verifier' && !entreesCede.includes('m1ceder') && !entreesCede.includes('m1siret'), 'l’établissement cédé par la page : la garde de la base propose encore « Céder » et « Changer de SIRET », la carte ne les montre pas (' + gardesDuCede + ' ; ' + entreesCede + ')');
    for (const [formulaire, champs] of [['m1ceder', { nom: await page.evaluate(u => Lire.parUuid('etablissements', u).nom, cedeOuvert.uuid), mdp: MOT_DE_PASSE }], ['m1siret', { nic: await page.evaluate(() => Services.insee.etablissements()[0].siret.slice(9)), mdp: MOT_DE_PASSE }]]) {
      await t.remettre();
      await page.evaluate(([f, u, c]) => { closeModal(); fenetreSimple({ compte: '', etab: u, titre: 'Essai', sousTitre: '', ton: 'attention', icone: 'lock', formulaire: f, bouton: 'Envoyer', champs: Object.keys(c).map(k => `<input name="${k}" value="${c[k]}">`).join('') }); }, [formulaire, cedeOuvert.uuid, champs]);
      await t.clic(`button[form="f-${formulaire}"]`);
      t.expect(await alerte() === 'Cet établissement est déjà cédé.' && await appels() === '', formulaire + ' sur l’établissement que la page a cédé, envoyé quand même : refusé par l’écran, « Cet établissement est déjà cédé. », sans appel (' + await alerte() + ' ; ' + await appels() + ')');
      await fermerLaFenetre();
    }
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: gus });
    t.expect(!(await t.existe('[data-a="m1rouvrir"], [data-a="m1fermer"], [data-a="m1ceder"]')), 'la fiche de Gustavia : la même chose');

    /* Céder dans une société qui n'est pas validée : les données fictives n'en ont pas, et la page n'en fabrique pas ;
       la garde et le refus de cession.verifier (« Votre société n'est pas encore validée… ») sont éprouvés par
       tests/base/gestes.test.js, et le bouton suit la garde (étape « montrés selon la garde »). La société de la session
       remplacée à l'écran par une copie sans validee_le ne change rien : seul le serveur décide. */
    await t.aller('cferrand', ETABS);
    const spm = await page.evaluate(() => Lire.ici('etablissements').find(x => !estCedeM1(x) && x.statut === 'actif').uuid);
    await page.evaluate(() => { window.vraieSocieteDeLaSession = societeDeLaSessionM1; societeDeLaSessionM1 = () => ({ ...window.vraieSocieteDeLaSession(), validee_le: null }); render(); });
    t.expect(await t.existe(`.carte-etab[data-uuid="${spm}"] [data-a="m1ceder"]`), 'une société « non validée » fabriquée à l’écran : « Céder » suit toujours la garde de la base');
    await page.evaluate(() => { societeDeLaSessionM1 = window.vraieSocieteDeLaSession; render(); });

    /* Transmettre, à l'écran : un administrateur suspendu, un administrateur dont le mot de passe est encore l'identifiant, une inscription close. */
    await t.aller('shaddad', { v: 'acc' });
    const fontaine = await t.uuidDuCompte('L. Fontaine'), second = await t.uuidDuCompte('A. Second');
    const statut = (geste, u) => page.evaluate(async ([g, c]) => (await serveur(g, { compte: c })).ok, [geste, u]);
    t.expect(await statut('compte.suspendre', fontaine), 'S. Haddad suspend L. Fontaine');
    await t.aller('shaddad', FICHE(fontaine));
    t.expect(JSON.stringify(await montres()) === JSON.stringify(['m1adminmod', 'm1adminrole']), 'L. Fontaine suspendue : ni « Transmettre la propriété » (' + (await montres()) + ')');
    t.expect(await statut('compte.reactiver', fontaine), 'S. Haddad la réactive');
    await t.aller('shaddad', FICHE(fontaine));
    t.expect(JSON.stringify(await montres()) === JSON.stringify(GESTES_D_ADMINISTRATEUR), 'L. Fontaine réactivée : « Transmettre la propriété » revient (' + (await montres()) + ')');
    await t.clic('[data-a="m1transmettre"]');
    t.expect(await statut('compte.suspendre', fontaine), 'la fenêtre ouverte, L. Fontaine est suspendue');
    await t.remplir('#f-m1transmettre input[name="mdp"]', MOT_DE_PASSE); await t.remettre(); await t.clic('button[form="f-m1transmettre"]');
    t.expect(/administrateur actif/.test(await alerte()) && await fenetreOuverte() && await appels() === '', 'la fenêtre ouverte avant la suspension refuse dans son alerte, sans appel (' + await alerte() + ')');
    await fermerLaFenetre();
    t.expect(await statut('compte.reactiver', fontaine), 'L. Fontaine est réactivée');
    await t.aller('shaddad', FICHE(second));
    t.expect(JSON.stringify(await montres()) === JSON.stringify(GESTES_D_ADMINISTRATEUR) && await page.evaluate(u => Lire.parUuid('users', u).mot_de_passe_est_l_identifiant === true, second), 'A. Second, actif, a encore son identifiant pour mot de passe : le bouton est montré');
    await t.clic('[data-a="m1transmettre"]'); await t.remplir('#f-m1transmettre input[name="mdp"]', MOT_DE_PASSE); await t.clic('button[form="f-m1transmettre"]');
    t.expect(/pas encore choisi son propre mot de passe/.test(await alerte()) && await fenetreOuverte(), 'A. Second : refusé tant qu’il n’a pas choisi son mot de passe (' + await alerte() + ')');
    await fermerLaFenetre();
    await t.aller('shaddad', FICHE(fontaine));
    await t.clic('[data-a="m1transmettre"]');
    await page.evaluate(() => { window.vraieSocieteDeLaSession = societeDeLaSessionM1; societeDeLaSessionM1 = () => ({ ...window.vraieSocieteDeLaSession(), close_le: '2027-12-01T09:00:00.000Z' }); });
    await t.remplir('#f-m1transmettre input[name="mdp"]', MOT_DE_PASSE); await t.clic('button[form="f-m1transmettre"]');
    t.expect(/inscription de votre société est close/.test(await alerte()) && await fenetreOuverte(), 'inscription close : refusé (' + await alerte() + ')');
    await page.evaluate(() => { societeDeLaSessionM1 = window.vraieSocieteDeLaSession; });
    await t.remettre(); await t.clic('button[form="f-m1transmettre"]');
    t.expect(!(await fenetreOuverte()) && await appels() === 'transmission.verifier' && /Un lien a été envoyé/.test(await t.toast()), 'L. Fontaine, active, avec son mot de passe et son adresse : un appel, le mot de passe vérifié par le serveur, la transmission est acceptée (' + await appels() + ' ; ' + (await t.toast()).slice(0, 60) + ')');
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
