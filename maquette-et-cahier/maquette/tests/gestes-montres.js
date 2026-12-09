// Les gestes que les écrans du module 1 montrent sont ceux qu'Autorisations propose (gestesSur,
// gestesSurLEtablissement, gestesDeLaSociete), décidés par les gardes des gestes eux-mêmes ; aucun écran ne déduit un
// droit du nom d'un rôle (plan, 1.8 ; revue du rebranchement, I1). Pour chaque personne : chaque carte de l'équipe de
// chaque établissement qu'elle voit, chaque fiche de compte, chaque carte et chaque fiche d'établissement (dont
// l'adresse tapée d'un établissement en diffusion partielle), « Créer un établissement » et « Créer un administrateur »
// montrent exactement les gestes proposés ; puis une étape par ligne du tableau de la revue (le geste caché, et le serveur qui le
// refuse) et le geste permis qui manquait (L. Fontaine retire H. Perrin). L'égalité « proposé ⇔ accepté par le serveur »
// se prouve sur toutes les paires des données fictives dans tests/base/gestes-des-ecrans.test.js.
// Usage : node tests/gestes-montres.js piliqi-demo.html
const { ouvrir, MOT_DE_PASSE } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t, EQUIPE = code => ({ v: 'm', g: code, t: 'equipe' }), FICHE = uuid => ({ v: 'soc', t: 'roles', x: uuid });
  /** Le texte d'un menu « ⋯ », ouvert sans appel au serveur (un menu fermé n'a pas de texte visible). */
  const texteDuMenu = async (portee = '') => { if (await t.existe(portee + ' .menu-gestes')) { await t.clic(portee + ' .menu-gestes__bouton'); return t.texte(portee + ' .menu-gestes__liste'); } return ''; };
  /** Le texte des boutons de l'en-tête d'une fiche de compte (les gestes sont des boutons, sans menu « ⋯ »). */
  const boutonsDeLaFiche = () => t.texte('.fi-hd .acts');
  /** L'uuid d'un compte, lu dans la portée de la personne connectée `cle`. */
  const uuidPour = async (cle, nom) => { await t.aller(cle, { v: 'acc' }); return t.uuidDuCompte(nom); };
  /** Le code de l'établissement de H. Perrin, lu dans la portée de L. Fontaine. */
  const codeDePerrin = async () => { await t.aller('lfontaine', { v: 'acc' }); return page.evaluate(() => { const perrin = Lire.ici('users').find(u => u.name === 'H. Perrin'); const a = Lire.ici('affectations').find(x => x.user === perrin.uuid && x.role === 'responsable'); return Lire.ici('etablissements').find(e => e.uuid === a.etablissement).code; }); };
  const serveurDirect = (geste, donnees) => page.evaluate(async ([g, d]) => { const r = await serveur(g, d); return r.ok ? 'ok' : Messages.texte(r.refus.cle_message, r.refus.parametres); }, [geste, donnees]);
  /**
   * Les gestes d'un menu « ⋯ » (carte d'équipe, d'établissement) ou des boutons de l'en-tête d'une fiche, sous le nom de
   * leur geste du catalogue ; « regler » est « Rôle et autorisations ». « Changer de SIRET » et « Céder » ont leur garde
   * au registre (changement_de_siret.verifier, cession.verifier ; correction 6). Les entrées qui n'en ont pas
   * (« Équipe de l'établissement », les gestes d'un administrateur et « Indiquer comme principal ») ne s'y comptent
   * pas : leurs tests sont ceux de « les gestes d'un administrateur » et « les gestes d'un établissement qui attendent leur module ».
   */
  const gestesDuMenu = `el => [...el.querySelectorAll('.menu-gestes__geste, .fi-hd .acts [data-a]')].map(b => b.dataset.a === 'm1statut' ? 'compte.' + b.dataset.geste : ({ m1nommer: 'compte.nommer_responsable', m1acces: 'compte.redonner_acces', m1identifiant: 'compte.afficher_identifiant', m1fermer: 'etablissement.fermer', m1rouvrir: 'etablissement.rouvrir', m1siret: 'changement_de_siret.verifier', m1ceder: 'cession.verifier', m1droits: 'regler' })[b.dataset.a] || b.dataset.a).filter(g => !['m1equipe', 'm1adminmod', 'm1adminrole', 'm1transmettre', 'm1principal'].includes(g)).sort()`;
  /**
   * Les écarts entre les cartes de l'équipe affichée et Autorisations.gestesSur (« regler » : « Rôle et autorisations »).
   * « Afficher l'identifiant » est un geste de la fiche du compte seule, comme l'ancien « Afficher l'identifiant »
   * (décision du coordinateur ; l'image acceptée de l'équipe n'a pas cette entrée) : il n'est pas attendu sur une carte,
   * et une carte qui le porte est un écart.
   */
  const ecartsDeLEquipe = etab => page.evaluate(([etab, source]) => {
    const menu = eval(source), ecarts = [];
    document.querySelectorAll('.grille-membres .carte-membre').forEach(carte => {
      const montres = menu(carte).concat(carte.querySelector('[data-a="m1droits"]') ? ['regler'] : []).sort();
      const permis = Autorisations.gestesSur(carte.dataset.uuid, etab);
      const attendus = permis.filter(g => g !== 'autorisations.cocher' && g !== 'compte.modifier' && g !== 'compte.afficher_identifiant').concat(permis.includes('autorisations.cocher') || permis.includes('compte.modifier') ? ['regler'] : []).sort();
      if (carte.querySelector('[data-a="m1identifiant"]')) ecarts.push(carte.getAttribute('aria-label') + ' : « Afficher l’identifiant » sur la carte');
      if (JSON.stringify(montres) !== JSON.stringify(attendus)) ecarts.push(carte.getAttribute('aria-label') + ' : montrés ' + montres + ' ; proposés ' + attendus);
    });
    return { ecarts, cartes: document.querySelectorAll('.grille-membres .carte-membre').length };
  }, [etab, gestesDuMenu]);
  /** Les écarts entre le menu de la fiche d'un compte et Autorisations.gestesSur. */
  const ecartsDeLaFiche = (compte, etab) => page.evaluate(([compte, etab, source]) => {
    const montres = eval(source)(document), permis = Autorisations.gestesSur(compte, etab || undefined), membre = Lire.parUuid('users', compte).role_societe === 'membre';
    const attendus = permis.filter(g => g !== 'autorisations.cocher' && g !== 'compte.modifier').concat(etab && membre && (permis.includes('autorisations.cocher') || permis.includes('compte.modifier')) ? ['regler'] : []).sort();
    return JSON.stringify(montres) === JSON.stringify(attendus) ? null : 'montrés ' + montres + ' ; proposés ' + attendus;
  }, [compte, etab, gestesDuMenu]);
  /** Les comptes et les établissements que la personne lit, et l'établissement de chaque compte de membre. */
  const portee = () => page.evaluate(() => ({
    comptes: Lire.ici('users').map(u => { const a = Lire.ici('affectations').find(x => x.user === u.uuid && ['responsable', 'vendeur', 'observateur'].includes(x.role)); return { uuid: u.uuid, nom: u.name, etab: a ? a.etablissement : null }; }),
    etablissements: Lire.ici('etablissements').map(e => ({ uuid: e.uuid, code: e.code })),
  }));
  /** Pour une personne : chaque équipe, chaque fiche de compte, la liste et chaque fiche d'établissement de sa portée. */
  const verifierLaPersonne = async (cle, avecLaSociete) => {
    await t.aller(cle, { v: 'acc' });
    const lu = await portee();
    let cartes = 0, fiches = 0;
    for (const e of lu.etablissements) {
      await t.aller(cle, EQUIPE(e.code));
      const r = await ecartsDeLEquipe(e.uuid);
      cartes += r.cartes;
      t.expect(r.ecarts.length === 0, cle + ', équipe ' + e.code + ' : chaque carte montre les gestes proposés (' + r.ecarts.join(' | ') + ')');
    }
    if (!avecLaSociete) return { cartes, fiches };
    for (const c of lu.comptes) {
      await t.aller(cle, FICHE(c.uuid));
      const ecart = await ecartsDeLaFiche(c.uuid, c.etab);
      fiches += 1;
      t.expect(ecart === null, cle + ', fiche de ' + c.nom + ' : le menu montre les gestes proposés (' + ecart + ')');
    }
    await t.aller(cle, { v: 'soc', t: 'etabs' });
    const liste = await page.evaluate(source => [...document.querySelectorAll('.carte-etab')].map(carte => ({ code: carte.querySelector('.code-etab').textContent, montres: eval(source)(carte), attendus: [...Autorisations.gestesSurLEtablissement(carte.dataset.uuid)].filter(g => ['etablissement.fermer', 'etablissement.rouvrir', 'cession.verifier', 'changement_de_siret.verifier'].includes(g)).sort() })).concat([{ code: 'Créer un établissement', montres: document.querySelector('[data-a="m1nouveau"]') ? ['etablissement.creer'] : [], attendus: Autorisations.gestesDeLaSociete().filter(g => g === 'etablissement.creer') }]), gestesDuMenu);
    liste.forEach(x => t.expect(JSON.stringify(x.montres) === JSON.stringify(x.attendus), cle + ', Établissements, ' + x.code + ' : montrés ' + x.montres + ' ; proposés ' + x.attendus));
    await t.aller(cle, { v: 'soc', t: 'roles' });
    const administrateur = await page.evaluate(() => ({ montre: !!document.querySelector('[data-a="m1adminnew"]'), propose: Autorisations.gestesDeLaSociete().includes('administrateur.creer') }));
    t.expect(administrateur.montre === administrateur.propose, cle + ', Comptes, « Créer un administrateur » : montré ' + administrateur.montre + ' ; proposé ' + administrateur.propose);
    for (const e of lu.etablissements) {
      await t.aller(cle, { v: 'soc', t: 'etabs', x: e.uuid });
      const fiche = await page.evaluate(([uuid, source]) => {
        const g = Autorisations.gestesSurLEtablissement(uuid), nom = document.getElementById('champ-nom'), code = document.getElementById('champ-code'), email = document.getElementById('champ-email');
        const cases = [...document.querySelectorAll('#f-m1activites input[name="activites"]')];
        return [
          [JSON.stringify(eval(source)(document)), JSON.stringify(g.filter(x => ['etablissement.fermer', 'etablissement.rouvrir', 'cession.verifier', 'changement_de_siret.verifier'].includes(x)).sort()), 'menu'],
          [nom.readOnly, !g.includes('etablissement.modifier'), 'nom en lecture seule'],
          [email.readOnly, !g.includes('etablissement.modifier'), 'e-mail en lecture seule'],
          [code.readOnly, !g.includes('etablissement.modifier.code'), 'code en lecture seule'],
          [!!document.querySelector('#f-m1modifier button[type=submit]'), g.includes('etablissement.modifier'), '« Enregistrer »'],
          [cases.every(c => c.disabled), !g.includes('etablissement.activites'), 'activités verrouillées'],
          [!!document.querySelector('#f-m1activites button[type=submit]'), g.includes('etablissement.activites'), '« Enregistrer les activités »'],
          [!!document.querySelector('#f-m1adresse button[type=submit]'), g.includes('etablissement.modifier.adresse'), '« Enregistrer l’adresse » d’un établissement en diffusion partielle'],
        ].filter(([montre, propose]) => montre !== propose).map(([montre, propose, quoi]) => quoi + ' : ' + montre + ' au lieu de ' + propose);
      }, [e.uuid, gestesDuMenu]);
      t.expect(fiche.length === 0, cle + ', fiche de ' + e.code + ' : les champs, les activités et le menu suivent les gestes proposés (' + fiche.join(' | ') + ')');
    }
    return { cartes, fiches };
  };

  await t.step('chaque personne : chaque carte d’équipe, chaque fiche de compte, chaque carte et chaque fiche d’établissement montrent les gestes proposés', async () => {
    for (const [cle, avecLaSociete] of [['cferrand', true], ['lferrand', true], ['mjoseph', false], ['shaddad', true], ['lfontaine', true], ['hperrin', false]]) {
      const { cartes, fiches } = await verifierLaPersonne(cle, avecLaSociete);
      t.expect(cartes > 0 && (!avecLaSociete || fiches > 0), cle + ' : ' + cartes + ' cartes d’équipe et ' + fiches + ' fiches de compte vérifiées');
    }
  });

  await t.step('M. Joseph (responsable), équipe de Lyon, sa propre carte : ni « Suspendre », ni « Retirer de la société », ni « Redonner l’accès »', async () => {
    await t.aller('mjoseph', EQUIPE('LYO'));
    t.expect(!(await t.existe('.carte-membre[aria-label="M. Joseph"] .menu-gestes')) && !(await t.existe('.carte-membre[aria-label="M. Joseph"] [data-a="m1droits"]')), 'M. Joseph : aucun geste sur son propre compte');
    t.expect(/ni votre propre compte/.test(await serveurDirect('compte.suspendre', { compte: await t.uuidDuCompte('M. Joseph') })), 'M. Joseph : le serveur refuse de le suspendre lui-même');
  });

  await t.step('M. Joseph, équipe de Lyon, A. Vidal nommée responsable : ni « Suspendre », ni « Retirer de la société », ni « Redonner l’accès »', async () => {
    await t.aller('cferrand', EQUIPE('LYO'));
    t.expect(await serveurDirect('compte.nommer_responsable', { compte: await t.uuidDuCompte('A. Vidal') }) === 'ok', 'C. Ferrand nomme A. Vidal responsable');
    await t.aller('mjoseph', EQUIPE('LYO'));
    const carte = '.carte-membre[aria-label="A. Vidal"]';
    t.expect(/Responsable/.test(await t.texte(carte)) && !(await t.existe(carte + ' .menu-gestes')), 'M. Joseph : aucun geste sur A. Vidal, responsable');
    const vidal = await t.uuidDuCompte('A. Vidal');
    t.expect(/Propriétaire de la société/.test(await serveurDirect('compte.suspendre', { compte: vidal })) && /Propriétaire de la société/.test(await serveurDirect('compte.retirer', { compte: vidal })) && /Propriétaire de la société/.test(await serveurDirect('compte.redonner_acces', { compte: vidal, present: true, mot_de_passe: 'Essai-de-l-ecran-7' })), 'M. Joseph : le serveur refuse les trois gestes (« Propriétaire de la société »)');
  });

  await t.step('L. Ferrand (administratrice, sans « nommer »), équipe de Fort-de-France, P. Lucien (responsable) : pas de « Redonner l’accès »', async () => {
    await t.aller('lferrand', EQUIPE('FDF'));
    const carte = '.carte-membre[aria-label="P. Lucien"]';
    t.expect(await t.existe(carte) && !(await t.existe(carte + ' [data-a="m1acces"]')), 'L. Ferrand : pas de « Redonner l’accès » sur P. Lucien');
    t.expect(/Responsables : nommer/.test(await serveurDirect('compte.redonner_acces', { compte: await t.uuidDuCompte('P. Lucien'), present: true, mot_de_passe: 'Essai-de-l-ecran-7' })), 'L. Ferrand : le serveur refuse (« Responsables : nommer et retirer… »)');
    t.expect(/Redonner l’accès/.test(await texteDuMenu('.carte-membre[aria-label="J. Marie-Rose"]')), 'L. Ferrand : « Redonner l’accès » sur J. Marie-Rose, vendeuse de sa portée (autorisée)');
  });

  await t.step('L. Ferrand, fiche de J. Marie-Rose : ni « Nommer responsable », ni « Suspendre », ni « Retirer de la société »', async () => {
    const uuid = await uuidPour('lferrand', 'J. Marie-Rose');
    await t.aller('lferrand', FICHE(uuid));
    const menu = await boutonsDeLaFiche();
    t.expect(!/Nommer responsable|Suspendre|Retirer de la société/.test(menu) && /Redonner l’accès/.test(menu), 'L. Ferrand : seulement « Redonner l’accès » (' + menu + ')');
    t.expect(/Responsables : nommer/.test(await serveurDirect('compte.nommer_responsable', { compte: uuid })), 'L. Ferrand : le serveur refuse de nommer (« Responsables : nommer et retirer… »)');
  });

  await t.step('L. Fontaine (administratrice), fiche de T. Girard (vendeur) : pas de « Suspendre »', async () => {
    const uuid = await uuidPour('lfontaine', 'T. Girard');
    await t.aller('lfontaine', FICHE(uuid));
    const menu = await boutonsDeLaFiche();
    t.expect(!/Suspendre|Retirer de la société/.test(menu) && /Nommer responsable/.test(menu) && /Redonner l’accès/.test(menu), 'L. Fontaine : « Nommer responsable » et « Redonner l’accès », sans « Suspendre » (' + menu + ')');
    t.expect(/Gérer les vendeurs et les observateurs/.test(await serveurDirect('compte.suspendre', { compte: uuid })), 'L. Fontaine : le serveur refuse de suspendre T. Girard');
  });

  await t.step('L. Fontaine, fiches d’E. Caron (suspendu) et de B. Lemaire (retiré) par le propriétaire : ni « Réactiver », ni « Réintégrer »', async () => {
    for (const [nom, geste] of [['E. Caron', 'compte.reactiver'], ['B. Lemaire', 'compte.reintegrer']]) {
      const uuid = await uuidPour('lfontaine', nom);
      await t.aller('lfontaine', FICHE(uuid));
      t.expect(!(await t.existe('[data-geste="reactiver"]')) && !(await t.existe('[data-geste="reintegrer"]')), 'L. Fontaine, fiche de ' + nom + ' : ni « Réactiver » ni « Réintégrer »');
      t.expect(/Gérer les vendeurs et les observateurs/.test(await serveurDirect(geste, { compte: uuid })), 'L. Fontaine : le serveur refuse ' + geste + ' pour ' + nom);
    }
  });

  await t.step('L. Ferrand (« Établissements : créer… » sans l’accès à tous), Établissements : « Fermer » sur la carte et la fiche de Fort-de-France, le nom modifiable, ni le code, ni « Créer un établissement », ni « Indiquer comme principal », ni « Changer de SIRET »', async () => {
    await t.aller('lferrand', { v: 'soc', t: 'etabs' });
    const fdf = await t.uuidDe('FDF'), carte = `.carte-etab[data-uuid="${fdf}"]`;
    t.expect(await t.existe(carte) && !(await t.existe('[data-a="m1nouveau"]')), 'L. Ferrand : la carte de Fort-de-France, pas de « Créer un établissement »');
    const menu = await texteDuMenu(carte);
    t.expect(/Fermer l’établissement/.test(menu) && !/Indiquer comme principal|Changer de SIRET|Céder/.test(menu), 'L. Ferrand : seulement « Fermer l’établissement » sur la carte (' + menu + ')');
    await t.aller('lferrand', { v: 'soc', t: 'etabs', x: fdf });
    const etat = await page.evaluate(() => ({ nom: document.getElementById('champ-nom').readOnly, code: document.getElementById('champ-code').readOnly, enregistrer: !!document.querySelector('#f-m1modifier button[type=submit]') }));
    t.expect(!etat.nom && etat.code && etat.enregistrer && await t.existe('[data-a="m1fermer"]') && !(await t.existe('[data-a="m1siret"], [data-a="m1principal"], [data-a="m1ceder"]')), 'L. Ferrand, fiche de Fort-de-France : nom modifiable, code en lecture seule, « Fermer », ni SIRET, ni principal, ni cession (' + JSON.stringify(etat) + ')');
    t.expect(/Accès à tous les établissements/.test(await serveurDirect('etablissement.modifier', { etablissement: fdf, code: 'FDX' })), 'L. Ferrand : le serveur refuse le code (« Accès à tous les établissements »)');
    const creation = await serveurDirect('etablissement.creer', { nom: 'Essai', code: 'ESS', siret: '12345678900091', activites: ['revente_articles'] });
    t.expect(creation !== 'ok' && /Accès à tous les établissements/.test(creation), 'L. Ferrand : le serveur refuse la création d’un établissement (' + creation + ')');
    await t.aller('cferrand', { v: 'soc', t: 'etabs' });
    t.expect(await t.existe(`.carte-etab[data-uuid="${fdf}"] [data-a="m1fermer"]`) && await t.existe(`.carte-etab[data-uuid="${await t.uuidDe('GUS')}"] [data-a="m1rouvrir"]`), 'C. Ferrand : « Fermer » sur Fort-de-France, « Rouvrir » sur Gustavia (fermé temporairement)');
  });

  await t.step('« Rôle et autorisations » d’un responsable : une case que le propriétaire a cochée et qu’il ne peut pas changer reste cochée, figée, et l’enregistrement passe', async () => {
    const code = await codeDePerrin();
    await t.aller('shaddad', EQUIPE(code));
    const vendeur = await page.evaluate(c => { const e = Lire.ici('etablissements').find(x => x.code === c); const a = Lire.ici('affectations').find(x => x.etablissement === e.uuid && x.role === 'vendeur'); return Lire.ici('users').find(u => u.uuid === a.user).name; }, code);
    const reponse = await page.evaluate(async ([c, nom]) => {
      const e = Lire.ici('etablissements').find(x => x.code === c), u = Lire.ici('users').find(x => x.name === nom), a = Lire.ici('affectations').find(x => x.user === u.uuid);
      const cases = Lire.ici('autorisations_affectations').filter(x => x.affectation === a.uuid).map(x => x.autorisation).filter(k => k !== 'documents.telecharger');
      const r = await serveur('autorisations.cocher', { compte: u.uuid, etablissement: e.uuid, autorisations: cases.concat(['documents.telecharger']) });
      return r.ok ? 'ok' : r.refus.cle_message;
    }, [code, vendeur]);
    t.expect(reponse === 'ok', 'S. Haddad coche « Documents : télécharger » à ' + vendeur + ' (' + reponse + ')');
    await t.aller('hperrin', EQUIPE(code));
    await t.clic(`.carte-membre[aria-label="${vendeur}"] [data-a="m1droits"]`);
    const telecharger = await page.evaluate(() => { const c = document.querySelector('#modal input[name="autorisations"][value="documents.telecharger"]'); return { coche: c.checked, fige: c.disabled }; });
    t.expect(telecharger.coche && telecharger.fige, 'H. Perrin : « Documents : télécharger » cochée et figée (' + JSON.stringify(telecharger) + ')');
    const libre = await page.evaluate(() => { const c = document.querySelector('#modal input[name="autorisations"]:not([disabled])'); return c.value; });
    await t.clic(`#modal label.puce-autorisation:has(input[value="${libre}"])`);
    await t.remettre(); await t.clic('#bouton-cases');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'autorisations.cocher' && !(await t.existe('#modal .fenetre--grande')), 'H. Perrin : la case ' + libre + ' change, l’enregistrement passe (' + await t.texte('#alerte-droits') + ')');
    t.expect(await page.evaluate(nom => { const u = __piliqi.lire('users', { name: nom })[0], a = __piliqi.lire('affectations', { user_id: u.id })[0]; return __piliqi.lire('autorisations_affectations', { affectation_id: a.id, autorisation: 'documents.telecharger' }).length; }, vendeur) === 1, 'H. Perrin : « Documents : télécharger » reste cochée à ' + vendeur);
  });

  await t.step('L. Fontaine, équipe de Montreuil : « Créer un compte » ne propose que « Responsable » (elle nomme, elle ne crée pas de vendeur)', async () => {
    const code = await codeDePerrin();
    await t.aller('lfontaine', EQUIPE(code));
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1comptenew"]'); }), 'L. Fontaine : la fenêtre s’ouvre sans appel');
    const roles = await page.evaluate(() => [...document.querySelectorAll('#modal input[name="role"]')].map(r => r.value));
    t.expect(JSON.stringify(roles) === JSON.stringify(['responsable']), 'L. Fontaine : seulement « Responsable » (' + roles + ')');
    await t.clic('#modal [data-a="m1fermerfenetre"]');
  });

  await t.step('L. Fontaine retire H. Perrin (responsable) : « Retirer de la société » est montré dans l’équipe et sur la fiche, et le serveur l’accepte', async () => {
    const code = await codeDePerrin();
    await t.aller('lfontaine', EQUIPE(code));
    const carte = '.carte-membre[aria-label="H. Perrin"]';
    const menu = await texteDuMenu(carte);
    t.expect(/Retirer de la société/.test(menu) && !/Suspendre/.test(menu), 'L. Fontaine, équipe : « Retirer de la société » sans « Suspendre » sur H. Perrin (' + menu + ')');
    const uuid = await t.uuidDuCompte('H. Perrin');
    await t.aller('lfontaine', FICHE(uuid));
    t.expect(/Retirer de la société/.test(await boutonsDeLaFiche()), 'L. Fontaine, fiche : « Retirer de la société » sur H. Perrin');
    await t.clic('[data-geste="retirer"]'); await t.remettre(); await t.clic('#modal button[type=submit]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'compte.retirer' && /Le compte est retiré/.test(await t.toast()), 'L. Fontaine : un appel compte.retirer, accepté (' + (await t.toast()).slice(0, 80) + ')');
    t.expect(/Retiré/.test(await t.texte()) && await t.existe('[data-geste="reintegrer"]'), 'L. Fontaine : H. Perrin retiré, « Réintégrer » montré (elle nomme et retire les responsables)');
  });

  await t.step('L. Ferrand autorisée à gérer les établissements et à nommer les responsables, sans l’accès à tous : à Fort-de-France, le nom et « Fermer », ni le code ni les activités', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    const reponse = await page.evaluate(async () => {
      const ferrand = Lire.ici('users').find(u => u.name === 'L. Ferrand'), fdf = Lire.ici('etablissements').find(e => e.code === 'FDF');
      const affectation = Lire.ici('affectations').find(x => x.user === ferrand.uuid && x.etablissement === fdf.uuid);
      const cases = Lire.ici('autorisations_affectations').filter(c => c.affectation === affectation.uuid).map(c => c.autorisation);
      const r = await serveur('autorisations.cocher', { compte: ferrand.uuid, etablissement: fdf.uuid, autorisations: cases, autorisations_societe: ['societe.acces.redonner', 'societe.etablissements.gerer', 'societe.responsables.nommer'] });
      return r.ok ? 'ok' : r.refus.cle_message;
    });
    t.expect(reponse === 'ok', 'C. Ferrand donne à L. Ferrand « Établissements » et « Responsables » (' + reponse + ')');
    const { cartes, fiches } = await verifierLaPersonne('lferrand', true);
    t.expect(cartes > 0 && fiches > 0, 'L. Ferrand : ' + cartes + ' cartes d’équipe et ' + fiches + ' fiches de compte vérifiées de nouveau');
    const fdf = await t.uuidDe('FDF');
    await t.aller('lferrand', { v: 'soc', t: 'etabs', x: fdf });
    const etat = await page.evaluate(() => ({ nom: document.getElementById('champ-nom').readOnly, code: document.getElementById('champ-code').readOnly, activites: [...document.querySelectorAll('#f-m1activites input[name="activites"]')].every(c => c.disabled), fermer: !!document.querySelector('[data-a="m1fermer"]') }));
    t.expect(!etat.nom && etat.code && etat.activites && etat.fermer, 'L. Ferrand, fiche de Fort-de-France : nom modifiable, code en lecture seule, activités verrouillées, « Fermer » (' + JSON.stringify(etat) + ')');
    t.expect(/Accès à tous les établissements/.test(await serveurDirect('etablissement.modifier', { etablissement: fdf, code: 'FDX' })), 'L. Ferrand : le serveur refuse le code (« Accès à tous les établissements »)');
    await t.aller('lferrand', EQUIPE('FDF'));
    const lucien = '.carte-membre[aria-label="P. Lucien"]';
    t.expect(await t.existe(lucien + ' [data-a="m1acces"]'), 'L. Ferrand autorisée à nommer : « Redonner l’accès » sur P. Lucien, responsable');
    t.expect(await serveurDirect('compte.redonner_acces', { compte: await t.uuidDuCompte('P. Lucien'), present: true, mot_de_passe: 'Essai-de-l-ecran-7' }) === 'ok', 'L. Ferrand autorisée à nommer : le serveur accepte de redonner l’accès à P. Lucien');
  });

  await t.step('L. Fontaine (accès à tous) sans « Établissements : créer… » : ni « Créer un établissement », ni la page de création, et le serveur refuse', async () => {
    await t.aller('shaddad', { v: 'soc', t: 'roles' });
    const reponse = await page.evaluate(async () => {
      const fontaine = Lire.ici('users').find(u => u.name === 'L. Fontaine');
      const affectation = Lire.ici('affectations').find(x => x.user === fontaine.uuid && x.etablissement === null);
      const cases = Lire.ici('autorisations_affectations').filter(c => c.affectation === affectation.uuid).map(c => c.autorisation);
      const societe = Lire.ici('autorisations_societe').filter(c => c.user === fontaine.uuid).map(c => c.autorisation).sort();
      const r = await serveur('autorisations.cocher', { compte: fontaine.uuid, autorisations: cases, autorisations_societe: societe.filter(c => c !== 'societe.etablissements.gerer') });
      const restantes = Lire.ici('autorisations_societe').filter(c => c.user === fontaine.uuid).map(c => c.autorisation).sort();
      return { reponse: r.ok ? 'ok' : r.refus.cle_message, avant: societe, restantes };
    });
    t.expect(reponse.reponse === 'ok', 'S. Haddad retire « Établissements : créer… » à L. Fontaine (' + reponse.reponse + ')');
    t.expect(reponse.avant.includes('societe.etablissements.gerer') && reponse.restantes.length > 0 && JSON.stringify(reponse.restantes) === JSON.stringify(reponse.avant.filter(c => c !== 'societe.etablissements.gerer')), 'L. Fontaine garde ses autres autorisations de la société (' + reponse.restantes + ')');
    await t.aller('lfontaine', { v: 'soc', t: 'etabs' });
    t.expect(await page.evaluate(() => qui().role === 'admin' && Autorisations.gestesDeLaSociete().length === 0), 'L. Fontaine : administratrice de tous les établissements, aucun geste de la société proposé');
    t.expect(await t.existe('.carte-etab') && !(await t.existe('[data-a="m1nouveau"]')), 'L. Fontaine : la liste des établissements, sans « Créer un établissement »');
    await t.aller('lfontaine', { v: 'soc', t: 'etabs', x: 'new' });
    t.expect(!(await t.existe('#f-m1assistant')) && await t.existe('[data-page="pas-ouverte"]'), 'L. Fontaine : la page de création ne s’ouvre pas (' + (await t.texte()).slice(0, 60) + ')');
    t.expect(/Établissements : créer/.test(await serveurDirect('etablissement.creer', { nom: 'Essai', code: 'ESS', siret: '12345678900091', activites: ['revente_articles'] })), 'L. Fontaine : le serveur refuse la création (« Établissements : créer… »)');
  });

  await t.step('le panneau de Fort-de-France ouvert par espace.ouvrir (C. Ferrand, propriétaire ; L. Ferrand, administratrice) : aucune page ni aucun menu de la société, « Créer un administrateur » ni montré ni accepté ; l’équipe montre les gestes proposés dans cet espace', async () => {
    /** Affiche une route sans reconnecter le compte (t.aller rouvrirait l'espace de la société). */
    const afficher = route => page.evaluate(r => { S.route[qui().cle] = r; S.tourOpen = false; closeModal(); closePop(); render(); }, route).then(() => t.attendre());
    await t.aller('cferrand', { v: 'acc' });
    const portee = await page.evaluate(async () => {
      const ferrand = Lire.ici('users').find(u => u.name === 'L. Ferrand'), uuids = Lire.ici('etablissements').filter(e => e.code === 'FDF' || e.code === 'LYO').map(e => e.uuid);
      const r = await serveur('administrateur.portee', { compte: ferrand.uuid, tous: false, etablissements: uuids });
      return r.ok ? 'ok' : r.refus.cle_message;
    });
    t.expect(portee === 'ok', 'C. Ferrand donne à L. Ferrand Lyon et Fort-de-France (' + portee + ')');
    for (const cle of ['cferrand', 'lferrand']) {
      await t.aller(cle, { v: 'acc' });
      const fdf = await t.uuidDe('FDF');
      const autres = await page.evaluate(() => __piliqi.lire('etablissements').filter(e => e.code !== 'FDF').flatMap(e => [e.nom, e.code]));
      const ouvert = await page.evaluate(async uuid => { const r = await serveur('espace.ouvrir', { espace: 'etablissement', etablissement: uuid }); return r.ok ? Session.courante().espace : r.refus.cle_message; }, fdf);
      t.expect(ouvert === 'etablissement', cle + ' : espace.ouvrir ouvre le panneau de Fort-de-France (' + ouvert + ')');
      await afficher({ v: 'm', g: 'FDF', t: 'dash' });
      for (const ouvreur of ['.top .who', '#side .fi-ten']) {
        await afficher(EQUIPE('FDF'));
        await t.remettre();
        await t.clic(ouvreur);
        const menu = await page.evaluate(() => { const pop = document.querySelector('#pop'); return pop ? pop.innerText.replace(/\s+/g, ' ').trim() : ''; });
        const nommes = autres.filter(x => new RegExp('(^|[^\\p{L}\\d])' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^\\p{L}\\d])', 'u').test(menu));
        const appels = await page.evaluate(() => __piliqi.compteur.lire().length);
        t.expect(appels === 0 && !/Administration de la société|Changer d’établissement|établissements/.test(menu) && nommes.length === 0, cle + ', panneau de Fort-de-France, ' + ouvreur + ' : ni la société, ni aucun autre établissement, ni « établissements » au pluriel (' + menu.slice(0, 160) + ' ; nommés : ' + JSON.stringify(nommes) + ')');
        if (ouvreur === '#side .fi-ten') {
          /* Dans le panneau, il n'y a pas d'autre établissement où aller : le nom de l'établissement mène à son tableau de bord, sans menu. */
          const ici = await page.evaluate(() => JSON.stringify(route()));
          t.expect(menu === '' && ici === JSON.stringify({ v: 'm', g: 'FDF', t: 'dash' }), cle + ', panneau de Fort-de-France : le nom de l’établissement mène à son tableau de bord, sans ouvrir de menu (' + ici + ' ; menu : « ' + menu.slice(0, 80) + ' »)');
        }
        await page.evaluate(() => closePop());
      }
      const barre = await t.texte('.top');
      const dansLaBarre = autres.filter(x => new RegExp('(^|[^\\p{L}\\d])' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^\\p{L}\\d])', 'u').test(barre));
      t.expect(dansLaBarre.length === 0 && !/établissements/.test(barre), cle + ', panneau de Fort-de-France : la barre du haut ne nomme aucun autre établissement et ne dit pas « établissements » au pluriel (' + barre.slice(0, 160) + ')');
      for (const route of [{ v: 'acc' }, { v: 'soc', t: 'roles' }, { v: 'soc', t: 'roles', x: await page.evaluate(() => qui().uuid) }, { v: 'soc', t: 'etabs' }, { v: 'soc', t: 'etabs', x: fdf }, { v: 'soc', t: 'etabs', x: 'new' }, { v: 'soc', t: 'audit' }, { v: 'soc', t: 'id' }]) {
        await afficher(route);
        const etat = await page.evaluate(() => ({
          pasOuverte: !!document.querySelector('main [data-page="pas-ouverte"]'),
          administrateur: !!document.querySelector('[data-a="m1adminnew"]'),
          menuDeLaSociete: [...document.querySelectorAll('#side [data-r]')].map(b => JSON.parse(b.dataset.r)).filter(r => r.v !== 'm').length,
          menuDeLEtablissement: [...document.querySelectorAll('#side [data-r]')].some(b => JSON.parse(b.dataset.r).g === 'FDF'),
          contexte: document.querySelector('.top .bctx').innerText,
        }));
        t.expect(etat.pasOuverte && !etat.administrateur && etat.menuDeLaSociete === 0 && etat.menuDeLEtablissement && etat.contexte === 'Établissement', cle + ', ' + JSON.stringify(route) + ' dans le panneau de Fort-de-France : « pas ouverte », sans menu de la société (' + JSON.stringify(etat) + ')');
      }
      t.expect(await page.evaluate(() => Autorisations.gestesDeLaSociete().length === 0), cle + ' : aucun geste de la société proposé dans le panneau d’un établissement');
      /* L'écran « Comptes » lui-même, appelé hors de sa route : son bouton suit la garde du geste, jamais le rôle (D7). */
      const comptes = await page.evaluate(() => { const html = pgComptes(); return { montre: /data-a="m1adminnew"/.test(html), propose: Autorisations.gestesDeLaSociete().includes('administrateur.creer'), role: qui().role }; });
      t.expect(comptes.montre === comptes.propose && !comptes.montre, cle + ' (' + comptes.role + '), la fonction de l’écran « Comptes » dans le panneau de Fort-de-France : « Créer un administrateur » montré ⇔ proposé par la garde (' + JSON.stringify(comptes) + ')');
      const refus = await page.evaluate(async jeton => { const r = await serveur('administrateur.creer', { nom: 'N. Essai', tous: true, etablissements: [] }, { jeton }); return r.ok ? 'ok' : r.refus.cle_message; }, cle === 'cferrand' ? '00000000-0000-4000-8000-00000000c501' : '00000000-0000-4000-8000-00000000c502');
      t.expect(refus === 'page.pas_ouverte', cle + ' : le serveur refuse « Créer un administrateur » dans ce panneau (' + refus + ')');
      await afficher(EQUIPE('FDF'));
      const r = await ecartsDeLEquipe(fdf);
      t.expect(r.cartes > 0 && r.ecarts.length === 0, cle + ', équipe de Fort-de-France dans son panneau : ' + r.cartes + ' cartes, chacune avec les gestes proposés (' + r.ecarts.join(' | ') + ')');
      const lien = await page.evaluate(() => { const l = [...document.querySelectorAll('#side [data-r]')].find(b => JSON.parse(b.dataset.r).t === 'dash'); l.setAttribute('data-essai-tableau', '1'); return true; });
      t.expect(lien, cle + ' : le menu du panneau a son « Tableau de bord »');
      await t.clic('[data-essai-tableau="1"]');
      t.expect(!(await t.existe('main [data-page="pas-ouverte"]')) && await page.evaluate(() => Session.courante().espace === 'etablissement' && route().v === 'm' && route().g === 'FDF'), cle + ' : un clic du menu du panneau ouvre le tableau de bord de Fort-de-France');
    }
    /* Une société dont seuls les écrans du module 1 sont rebranchés (L. Marchand) : son panneau d'établissement n'a pas
       encore de menu, et ne montre jamais celui de la société, ni sur l'équipe ni sur une page de la société. */
    await t.aller('lmarchand', { v: 'acc' });
    const sien = await page.evaluate(() => Lire.ici('etablissements')[0]);
    const ouvert = await page.evaluate(async uuid => { const r = await serveur('espace.ouvrir', { espace: 'etablissement', etablissement: uuid }); return r.ok ? Session.courante().espace : r.refus.cle_message; }, sien.uuid);
    t.expect(ouvert === 'etablissement', 'lmarchand : espace.ouvrir ouvre le panneau de son établissement (' + ouvert + ')');
    for (const route of [{ v: 'acc' }, { v: 'soc', t: 'roles' }, { v: 'soc', t: 'etabs' }, EQUIPE(sien.code)]) {
      await afficher(route);
      const etat = await page.evaluate(() => ({ pasOuverte: !!document.querySelector('main [data-page="pas-ouverte"]'), equipe: !!document.querySelector('.grille-membres'), menu: document.querySelectorAll('#side [data-r]').length, administrateur: !!document.querySelector('[data-a="m1adminnew"]') }));
      const attendu = route.v === 'm' ? etat.equipe && !etat.pasOuverte : etat.pasOuverte && !etat.equipe;
      t.expect(attendu && etat.menu === 0 && !etat.administrateur, 'lmarchand, ' + JSON.stringify(route) + ' dans le panneau de son établissement : ' + (route.v === 'm' ? 'l’équipe' : '« pas ouverte »') + ', sans menu de la société (' + JSON.stringify(etat) + ')');
    }
    const r = await ecartsDeLEquipe(sien.uuid);
    t.expect(r.ecarts.length === 0, 'lmarchand, équipe dans son panneau : chaque carte avec les gestes proposés (' + r.ecarts.join(' | ') + ')');
  });

  await t.step('le panneau de Fort-de-France ouvert par espace.ouvrir (C. Ferrand, propriétaire ; L. Ferrand, administratrice de Lyon et de Fort-de-France) : la route d’un autre établissement, de sa portée ou non, et celle d’un établissement absent donnent « Page introuvable. », avec le menu de Fort-de-France et aucun lien de la société', async () => {
    /** Affiche une route sans reconnecter le compte (t.aller rouvrirait l'espace de la société). */
    const afficher = route => page.evaluate(r => { S.route[qui().cle] = r; S.tourOpen = false; closeModal(); closePop(); render(); }, route).then(() => t.attendre());
    /** Ce que montrent la page, le menu latéral et la barre du haut. */
    const etatDeLaPage = () => page.evaluate(() => {
      const liens = [...document.querySelectorAll('#side [data-r]')].map(b => JSON.parse(b.dataset.r));
      return {
        introuvable: !!document.querySelector('main [data-page="introuvable"]'),
        page: document.querySelector('main').innerHTML,
        texte: document.querySelector('main').innerText.replace(/\s+/g, ' ').trim(),
        menu: document.querySelector('#side').innerHTML,
        liens: liens.map(x => JSON.stringify(x)),
        liensDeLaSociete: liens.filter(x => x.v !== 'm').length,
        autresEtablissements: [...new Set(liens.filter(x => x.v === 'm' && x.g !== 'FDF').map(x => x.g))],
        cote: document.querySelector('#side').innerText.replace(/\s+/g, ' ').trim(),
        barre: document.querySelector('.top').innerText.replace(/\s+/g, ' ').trim(),
        contexte: document.querySelector('.top .bctx').innerText,
      };
    });
    const nomme = (textes, texte) => textes.filter(x => new RegExp('(^|[^\\p{L}\\d])' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^\\p{L}\\d])', 'u').test(texte));
    await t.aller('cferrand', { v: 'acc' });
    const portee = await page.evaluate(async () => {
      const ferrand = Lire.ici('users').find(u => u.name === 'L. Ferrand'), uuids = Lire.ici('etablissements').filter(e => e.code === 'FDF' || e.code === 'LYO').map(e => e.uuid);
      const r = await serveur('administrateur.portee', { compte: ferrand.uuid, tous: false, etablissements: uuids });
      return r.ok ? 'ok' : r.refus.cle_message;
    });
    t.expect(portee === 'ok', 'C. Ferrand donne à L. Ferrand Lyon et Fort-de-France (' + portee + ')');
    for (const cle of ['cferrand', 'lferrand']) {
      await t.aller(cle, { v: 'acc' });
      const lus = await page.evaluate(() => Lire.ici('etablissements').map(e => e.code).sort());
      t.expect(lus.includes('LYO') && lus.includes('FDF') && (cle === 'cferrand') === lus.includes('MAR'), cle + ' : Lyon est dans sa portée, Marseille ' + (cle === 'cferrand' ? 'aussi' : 'n’y est pas') + ' (' + lus.join(', ') + ')');
      const fdf = await t.uuidDe('FDF');
      const autres = await page.evaluate(() => __piliqi.lire('etablissements').filter(e => e.code !== 'FDF').flatMap(e => [e.nom, e.code]));
      const ouvert = await page.evaluate(async uuid => { const r = await serveur('espace.ouvrir', { espace: 'etablissement', etablissement: uuid }); return r.ok ? Session.courante().espace : r.refus.cle_message; }, fdf);
      t.expect(ouvert === 'etablissement', cle + ' : espace.ouvrir ouvre le panneau de Fort-de-France (' + ouvert + ')');
      await afficher({ v: 'm', g: 'FDF', t: 'dash' });
      const reference = await etatDeLaPage();
      t.expect(!reference.introuvable && reference.liens.length > 0 && reference.liensDeLaSociete === 0 && reference.autresEtablissements.length === 0, cle + ' : sur la route de Fort-de-France, le menu de Fort-de-France (' + reference.liens.length + ' liens)');
      await afficher({ v: 'm', g: 'ZZZ', t: 'dash' });
      const absent = await etatDeLaPage();
      for (const route of [{ v: 'm', g: 'LYO', t: 'dash' }, { v: 'm', g: 'LYO', t: 'equipe' }, { v: 'm', g: 'MAR', t: 'dash' }, { v: 'm', g: 'MAR', t: 'equipe' }, { v: 'm', g: 'ZZZ', t: 'dash' }, { v: 'm', g: 'ZZZ', t: 'equipe' }]) {
        await t.remettre();
        await afficher(route);
        const etat = await etatDeLaPage();
        const appels = await page.evaluate(() => __piliqi.compteur.lire().length);
        const nommes = nomme(autres, etat.cote + ' ' + etat.barre + ' ' + etat.texte);
        t.expect(etat.introuvable && etat.texte === 'Page introuvable.' && etat.page === absent.page, cle + ', ' + JSON.stringify(route) + ' dans le panneau de Fort-de-France : « Page introuvable. », la même page que pour un établissement absent (' + etat.texte.slice(0, 80) + ')');
        t.expect(etat.liensDeLaSociete === 0 && etat.autresEtablissements.length === 0 && JSON.stringify(etat.liens) === JSON.stringify(reference.liens) && etat.menu === reference.menu, cle + ', ' + JSON.stringify(route) + ' : le menu est celui de Fort-de-France, sans aucun lien de la société (' + etat.liensDeLaSociete + ' liens de la société ; ' + JSON.stringify(etat.autresEtablissements) + ' ; ' + etat.cote.slice(0, 120) + ')');
        t.expect(nommes.length === 0 && etat.contexte === 'Établissement' && !/établissements/.test(etat.cote + ' ' + etat.barre), cle + ', ' + JSON.stringify(route) + ' : ni le menu, ni la barre du haut, ni la page ne nomment un autre établissement ou ne disent « établissements » (' + JSON.stringify(nommes) + ' ; ' + etat.contexte + ')');
        t.expect(appels === 0, cle + ', ' + JSON.stringify(route) + ' : l’affichage n’appelle pas le serveur (' + appels + ')');
      }
    }
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
