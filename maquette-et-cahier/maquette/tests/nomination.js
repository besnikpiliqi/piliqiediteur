// La carte de la nomination d'un responsable par un administrateur, dans l'« À faire » de l'espace de la société
// (comptes-et-equipe.md : elle prend effet aussitôt ; le propriétaire la garde ou l'annule en un clic, chaque geste
// inscrit au journal d'audit), comme l'image p20 acceptée par l'éditeur le 09/12/2026 : la marque « En attente », le
// groupe « Équipe », le texte et sa précision, « Annuler la nomination » (compte.annuler_nomination) et « Garder »
// (compte.garder_nomination). Pour chaque geste, à 1280 et à 390 px, en thème clair et sombre : la carte, sans
// débordement ; un clic, un appel ; la carte disparaît ; la base est écrite ; le journal d'audit a sa ligne. Puis : la
// carte n'est qu'au propriétaire ; dans un établissement fermé, seul « Garder » reste, et la carte le dit ; une carte
// périmée (la nomination décidée, ou changée, dans l'autre onglet) est refusée avec le message du catalogue, sans rien
// écrire. Usage : node tests/nomination.js piliqi-demo.html
const fs = require('fs');
const path = require('path');
const { ouvrir, MOT_DE_PASSE } = require('./m1-outils');
const PHRASE = 'K. Benali a été nommé responsable de Paris 11e · Oberkampf par L. Fontaine le 09/01/2027 : la nomination a pris effet.';
const PRECISION = 'Gardez-la, ou annulez-la : K. Benali redevient vendeur, avec ses autorisations d’avant. Votre choix est inscrit au journal d’audit.';
const PRECISION_FERME = 'Cet établissement est fermé : son équipe ne change plus. Gardez la nomination : elle quitte l’« À faire ». Votre choix est inscrit au journal d’audit.';
const TABLES_LUES = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'demo', 'base', 'tables-en-service.json'), 'utf8'));
const TABLES = Array.isArray(TABLES_LUES) ? TABLES_LUES : Object.keys(TABLES_LUES);
const CARTE = '[data-a-faire="nomination"]';

(async () => {
  const fichier = process.argv[2];
  const erreurs = [];
  const fonds = { light: new Set(), dark: new Set() };

  /** Les outils d'une page ouverte : la carte telle qu'elle se montre, la nomination de K. Benali dans la base, l'empreinte de la base. */
  const outilsDe = t => {
    const { page } = t;
    return {
      appels: () => page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste).join()),
      carte: () => page.evaluate(sel => {
        const li = document.querySelector(sel);
        if (li === null) return null;
        const texte = s => { const e = li.querySelector(s); return e === null ? null : e.innerText.replace(/\s+/g, ' ').trim(); };
        return {
          nombre: document.querySelectorAll(sel).length, compte: li.dataset.compte, marque: texte('.fi-badge'), marqueEnAttente: li.querySelector('.fi-badge.warning') !== null, groupe: texte('.gr'),
          phrase: texte('.ph'), precision: texte('.pr'), boutons: [...li.querySelectorAll('.pg-afaire__gestes button')].map(b => [b.innerText.trim(), b.dataset.a]),
          /* l'ancienne ligne « Garder ou annuler », qui menait à la fiche du compte (Page introuvable.), n'est plus nulle part */
          ancienne: [...document.querySelectorAll('.pg-afaire li')].filter(l => /garder ou annuler|gardez ou annulez/iu.test(l.innerText) || [...l.querySelectorAll('[data-r]')].some(b => /m41e|"t":"roles","x"/u.test(b.dataset.r))).length,
        };
      }, CARTE),
      /* Aucun débordement : ni la page, ni un élément de la carte hors de la carte, ni un bouton coupé. */
      debordements: () => page.evaluate(sel => {
        const sorties = [];
        if (document.documentElement.scrollWidth > window.innerWidth) sorties.push('la page déborde (' + document.documentElement.scrollWidth + ' > ' + window.innerWidth + ')');
        const li = document.querySelector(sel);
        if (li !== null) {
          const boite = li.getBoundingClientRect();
          li.querySelectorAll('*').forEach(e => {
            const r = e.getBoundingClientRect();
            if (r.width > 0 && (r.left < boite.left - 0.5 || r.right > boite.right + 0.5)) sorties.push((e.className || e.tagName) + ' sort de la carte');
          });
          li.querySelectorAll('button').forEach(b => { if (b.scrollWidth > b.clientWidth + 1) sorties.push('« ' + b.innerText.trim() + ' » est coupé'); });
        }
        return sorties;
      }, CARTE),
      nomination: () => page.evaluate(() => {
        const benali = __piliqi.lire('users').find(u => u.name === 'K. Benali'), haddad = __piliqi.lire('users').find(u => u.name === 'S. Haddad');
        const a = __piliqi.lire('affectations').find(x => x.user_id === benali.id && x.etablissement_id !== null);
        const audits = __piliqi.lire('journal_audit').filter(x => x.cible_id === benali.id && ['nomination_annulee', 'nomination_gardee'].includes(x.action));
        return { uuid: benali.uuid, role: a.role, attend: a.avant_la_nomination !== null, avant: a.avant_la_nomination, audits: audits.map(x => [x.action, x.auteur_id === haddad.id]) };
      }),
      empreinte: () => page.evaluate(ts => JSON.stringify(ts.map(nom => [nom, __piliqi.lire(nom).map(l => JSON.stringify(l)).sort()])), TABLES),
      effacerLesMessages: () => page.evaluate(() => document.querySelectorAll('#toasts .toast').forEach(x => x.remove())),
    };
  };

  /* Chaque geste, à chaque largeur, dans chaque thème : une page neuve à chaque fois (la base de départ des données fictives). */
  for (const [geste, bouton, attendu] of [
    ['compte.annuler_nomination', 'Annuler la nomination', { role: 'vendeur', action: 'nomination_annulee', message: 'confirmation.compte.annuler_nomination' }],
    ['compte.garder_nomination', 'Garder', { role: 'responsable', action: 'nomination_gardee', message: 'confirmation.compte.garder_nomination' }],
  ]) {
    for (const [largeur, schema] of [[1280, 'light'], [1280, 'dark'], [390, 'light'], [390, 'dark']]) {
      const t = await ouvrir(fichier, largeur, schema);
      const o = outilsDe(t);
      const ici = `${bouton} (${largeur} px, ${schema === 'light' ? 'clair' : 'sombre'})`;
      await t.step(`${ici} : la carte de l’image p20, sans débordement ; un clic, un appel ; la carte disparaît, la base est écrite, le journal d’audit a sa ligne`, async () => {
        t.expect(await t.page.evaluate(s => window.matchMedia('(prefers-color-scheme: dark)').matches === (s === 'dark'), schema), ici + ' : le thème demandé');
        await t.aller('shaddad', { v: 'acc' });
        /* le fond sur lequel se lit la carte : le premier fond non transparent, de la carte vers la page */
        fonds[schema].add(await t.page.evaluate(() => {
          let fond = 'rgba(0, 0, 0, 0)';
          for (let el = document.querySelector('.pg-afaire li[data-compte]'); el && /rgba\(0, 0, 0, 0\)|transparent/.test(fond); el = el.parentElement) fond = getComputedStyle(el).backgroundColor;
          return fond;
        }));
        const avant = await o.nomination();
        t.expect(avant.role === 'responsable' && avant.attend && avant.audits.length === 0, ici + ' : K. Benali est responsable, la nomination attend, aucune décision au journal');
        const carte = await o.carte();
        t.expect(carte !== null && carte.nombre === 1 && carte.compte === avant.uuid, ici + ' : une carte, celle de K. Benali');
        t.expect(carte !== null && carte.ancienne === 0, ici + ' : plus de ligne « Garder ou annuler » vers la fiche du compte (' + (carte && carte.ancienne) + ')');
        t.expect(carte !== null && carte.marque === 'En attente' && carte.marqueEnAttente && carte.groupe === 'Équipe', ici + ' : la marque « En attente » et le groupe « Équipe » (' + (carte && carte.marque) + ', ' + (carte && carte.groupe) + ')');
        t.expect(carte !== null && carte.phrase === PHRASE, ici + ' : le texte de l’image (' + (carte && carte.phrase) + ')');
        t.expect(carte !== null && carte.precision === PRECISION, ici + ' : la précision de l’image (' + (carte && carte.precision) + ')');
        t.expect(carte !== null && JSON.stringify(carte.boutons) === JSON.stringify([['Annuler la nomination', 'm1nomannuler'], ['Garder', 'm1nomgarder']]), ici + ' : « Annuler la nomination » puis « Garder » (' + JSON.stringify(carte && carte.boutons) + ')');
        await t.page.$eval(CARTE, li => li.scrollIntoView({ block: 'center' }));
        const sorties = await o.debordements();
        t.expect(sorties.length === 0, ici + ' : aucun débordement (' + sorties.join(' ; ') + ')');
        await o.effacerLesMessages();
        await t.remettre();
        await t.clic(`${CARTE} .pg-afaire__gestes button[data-a="${geste === 'compte.annuler_nomination' ? 'm1nomannuler' : 'm1nomgarder'}"]`);
        t.expect(await o.appels() === geste, ici + ' : un clic, un appel (' + await o.appels() + ')');
        t.expect(await o.carte() === null, ici + ' : la carte disparaît de l’« À faire »');
        const apres = await o.nomination();
        t.expect(apres.role === attendu.role && !apres.attend, ici + ' : la base est écrite (' + apres.role + ', nomination ' + (apres.attend ? 'en attente' : 'décidée') + ')');
        t.expect(JSON.stringify(apres.audits) === JSON.stringify([[attendu.action, true]]), ici + ' : le journal d’audit a sa ligne, au nom de S. Haddad (' + JSON.stringify(apres.audits) + ')');
        const confirmation = await t.page.evaluate(c => Messages.texte(c, {}), attendu.message);
        t.expect((await t.toast()).includes(confirmation), ici + ' : la confirmation du catalogue est dite (' + await t.toast() + ')');
        const sortiesApres = await o.debordements();
        t.expect(sortiesApres.length === 0, ici + ' : aucun débordement après le geste (' + sortiesApres.join(' ; ') + ')');
      });
      t.bilan();
      erreurs.push(...t.erreurs);
      await t.fermer();
    }
  }
  if (fonds.light.size === 0 || fonds.dark.size === 0 || [...fonds.light].some(f => fonds.dark.has(f))) erreurs.push('ÉCHEC : les thèmes clair et sombre ont le même fond (' + [...fonds.light] + ' / ' + [...fonds.dark] + ')');
  else console.log('les thèmes clair et sombre ont chacun leur fond (' + [...fonds.light] + ' / ' + [...fonds.dark] + ')');

  /* La carte n'est qu'au propriétaire ; dans un établissement fermé, seul « Garder » reste. */
  {
    const t = await ouvrir(fichier);
    const o = outilsDe(t);
    await t.step('la carte n’est qu’au propriétaire : ni à L. Fontaine, qui a nommé, ni au propriétaire d’une autre société', async () => {
      for (const cle of ['lfontaine', 'cferrand']) {
        await t.aller(cle, { v: 'acc' });
        t.expect(await o.carte() === null, cle + ' : aucune carte de nomination dans son « À faire »');
      }
      await t.aller('shaddad', { v: 'acc' });
      t.expect((await o.carte()) !== null, 'S. Haddad : la carte');
    });
    await t.step('l’établissement de la nomination fermé : la carte le dit, seul « Garder » reste, et il est accepté avec sa ligne au journal d’audit', async () => {
      const par = await t.page.evaluate(() => Lire.ici('etablissements').find(e => e.code === 'PAR').uuid);
      const ferme = await t.page.evaluate(async ([u, m]) => (await serveur('etablissement.fermer', { etablissement: u, motif: 'temporaire', mot_de_passe: m })).ok, [par, MOT_DE_PASSE]);
      t.expect(ferme, 'S. Haddad ferme Paris 11e · Oberkampf');
      await t.aller('shaddad', { v: 'acc' });
      const carte = await o.carte();
      t.expect(carte !== null && carte.phrase === PHRASE && carte.precision === PRECISION_FERME, 'la carte dit que l’établissement est fermé (' + (carte && carte.precision) + ')');
      t.expect(carte !== null && JSON.stringify(carte.boutons) === JSON.stringify([['Garder', 'm1nomgarder']]), 'seul « Garder » reste (' + JSON.stringify(carte && carte.boutons) + ')');
      await t.remettre();
      await t.clic(`${CARTE} button[data-a="m1nomgarder"]`);
      const apres = await o.nomination();
      t.expect(await o.appels() === 'compte.garder_nomination' && await o.carte() === null && !apres.attend && apres.role === 'responsable' && JSON.stringify(apres.audits) === JSON.stringify([['nomination_gardee', true]]), 'gardée : la carte disparaît, la base est écrite, sa ligne au journal d’audit (' + JSON.stringify(apres) + ')');
    });
    t.bilan();
    erreurs.push(...t.erreurs);
    await t.fermer();
  }

  /* Une carte périmée : la nomination décidée, puis changée, dans l'autre onglet. */
  {
    const t = await ouvrir(fichier);
    const o = outilsDe(t);
    const b = await t.contexte.newPage();
    b.on('pageerror', e => t.erreurs.push('onglet B, pageerror : ' + e.message));
    b.on('console', m => { if (m.type() === 'error') t.erreurs.push('onglet B, console : ' + m.text()); });
    await b.goto('file://' + fichier + '?test=1');
    await b.evaluate(() => Demonstration.prete());
    const allerB = async (cle, route) => { await b.evaluate(async ([c, r]) => { await Pont.regarder(c); S.route[c] = r; S.tourOpen = false; closeModal(); render(); }, [cle, route]); await b.waitForFunction(() => !document.body.hasAttribute('data-occupe'), null, { timeout: 8000 }); };
    const serveurB = (geste, donnees) => b.evaluate(async ([g, d]) => { const r = await serveur(g, d); return r.ok ? 'ok' : r.refus.cle_message; }, [geste, donnees]);
    /* La base de A rattrape celle de B (BroadcastChannel) : relue jusqu'à 8 s. */
    const attendreLaBase = async condition => { const debut = Date.now(); while (!(await condition()) && Date.now() - debut < 8000) await t.page.waitForTimeout(100); return condition(); };

    await t.step('carte périmée : la nomination annulée dans l’autre onglet, « Annuler la nomination » est refusé avec le message du catalogue, sans rien écrire ; la page relue n’a plus de carte', async () => {
      await t.aller('shaddad', { v: 'acc' });
      const benali = (await o.nomination()).uuid;
      t.expect((await o.carte()) !== null, 'A : la carte est affichée');
      await allerB('shaddad', { v: 'acc' });
      t.expect(await serveurB('compte.annuler_nomination', { compte: benali }) === 'ok', 'B : S. Haddad annule la nomination');
      t.expect(await attendreLaBase(async () => !(await o.nomination()).attend), 'A : la base de A a rattrapé le geste de B');
      const avant = await o.empreinte();
      await o.effacerLesMessages(); await t.remettre();
      await t.clic(`${CARTE} button[data-a="m1nomannuler"]`);
      const message = await t.page.evaluate(() => Messages.texte('refus.comptes.aucune_nomination_en_attente', {}));
      t.expect(await o.appels() === 'compte.annuler_nomination' && (await t.toast()).includes(message), 'A : refusé, avec le message du catalogue (' + await t.toast() + ')');
      t.expect(await o.empreinte() === avant, 'A : rien n’est écrit');
      await t.aller('shaddad', { v: 'acc' });
      t.expect(await o.carte() === null, 'A : la page relue n’a plus de carte');
    });

    await t.step('carte périmée : la nomination refaite autrement dans l’autre onglet (sur d’autres cases d’avant), « Garder » est refusé avec le message du catalogue, sans rien écrire ; la page relue montre la nouvelle nomination, que « Garder » garde', async () => {
      const benali = (await o.nomination()).uuid;
      const par = await t.page.evaluate(() => Lire.ici('etablissements').find(e => e.code === 'PAR').uuid);
      /* B : S. Haddad nomme de nouveau ? Non : L. Fontaine nomme ; d'abord, la nomination de départ refaite par elle, que la carte de A lit. */
      await allerB('lfontaine', { v: 'acc' });
      t.expect(await serveurB('compte.nommer_responsable', { compte: benali }) === 'ok', 'B : L. Fontaine nomme K. Benali responsable');
      t.expect(await attendreLaBase(async () => (await o.nomination()).attend), 'A : la base de A a rattrapé la nomination');
      await t.aller('shaddad', { v: 'acc' });
      const lue = await o.carte();
      t.expect(lue !== null && /^K\. Benali a été nommé responsable de Paris 11e · Oberkampf par L\. Fontaine le \d{2}\/\d{2}\/\d{4} : la nomination a pris effet\.$/.test(lue.phrase), 'A : la carte de la nouvelle nomination (' + (lue && lue.phrase) + ')');
      /* B : S. Haddad annule, coche une case de plus à K. Benali, vendeur, puis L. Fontaine le nomme de nouveau. */
      await allerB('shaddad', { v: 'acc' });
      t.expect(await serveurB('compte.annuler_nomination', { compte: benali }) === 'ok', 'B : S. Haddad annule');
      const cases = await b.evaluate(u => { const a = Lire.ici('affectations').find(x => x.user === u); return Lire.ici('autorisations_affectations').filter(x => x.affectation === a.uuid).map(x => x.autorisation); }, benali);
      t.expect(!cases.includes('client.archiver'), 'B : K. Benali, vendeur, n’a pas « client.archiver »');
      t.expect(await serveurB('autorisations.cocher', { compte: benali, etablissement: par, autorisations: [...cases, 'client.archiver'] }) === 'ok', 'B : S. Haddad lui coche une case de plus');
      await allerB('lfontaine', { v: 'acc' });
      t.expect(await serveurB('compte.nommer_responsable', { compte: benali }) === 'ok', 'B : L. Fontaine le nomme de nouveau');
      t.expect(await attendreLaBase(async () => { const n = await o.nomination(); return n.attend && n.avant.autorisations.includes('client.archiver'); }), 'A : la base de A a rattrapé les trois gestes de B');
      t.expect(await t.existe(CARTE), 'A : la carte lue avant est toujours là');
      const avant = await o.empreinte();
      await o.effacerLesMessages(); await t.remettre();
      await t.clic(`${CARTE} button[data-a="m1nomgarder"]`);
      const message = await t.page.evaluate(() => Messages.texte('refus.comptes.nomination_changee', {}));
      t.expect(message === 'Cette nomination a changé depuis l’affichage de la page. Rechargez la page pour voir son état.', 'le message du catalogue');
      t.expect(await o.appels() === 'compte.garder_nomination' && (await t.toast()).includes(message), 'A : « Garder » est refusé, avec le message du catalogue (' + await t.toast() + ')');
      t.expect(await o.empreinte() === avant && (await o.nomination()).attend, 'A : rien n’est écrit, la nomination attend toujours');
      await t.aller('shaddad', { v: 'acc' });
      const relue = await o.carte();
      t.expect(relue !== null && relue.precision === PRECISION, 'A : la page relue montre la nouvelle nomination');
      await t.remettre();
      await t.clic(`${CARTE} button[data-a="m1nomgarder"]`);
      const apres = await o.nomination();
      t.expect(await o.appels() === 'compte.garder_nomination' && await o.carte() === null && !apres.attend && apres.role === 'responsable', 'A : « Garder » relu est accepté, la carte disparaît');
      t.expect(JSON.stringify(apres.audits) === JSON.stringify([['nomination_annulee', true], ['nomination_annulee', true], ['nomination_gardee', true]]), 'le journal d’audit : les deux annulations de B et le maintien de A, au nom de S. Haddad (' + JSON.stringify(apres.audits) + ')');
    });
    t.bilan();
    erreurs.push(...t.erreurs);
    await t.fermer();
  }

  console.log(erreurs.length ? 'ERREURS\n' + erreurs.join('\n') : 'nomination : aucune erreur');
  process.exit(erreurs.length ? 1 : 0);
})();
