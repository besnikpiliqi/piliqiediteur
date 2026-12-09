// « Qui regarde » (démonstration, plan 1.15) : chaque compte du jeu de départ s'ouvre dans son espace avec son
// menu, par le choix dans la fenêtre ; la fenêtre ne montre ni identifiant de connexion ni état d'un mot de passe ; les
// écrans montrent exactement les identifiants que la règle donne à la personne (comptes-et-equipe.md, « Identifiant de
// connexion » : le sien ; le propriétaire, tous ; le responsable, ceux des vendeurs et des observateurs de son
// établissement ; un administrateur, aucun autre), calculés d'après les tables de la base, jamais d'après ce que lisent
// les écrans ; l'état du mot de passe d'un autre compte ne se lit que par le propriétaire et, sur les seules cartes de
// ses vendeurs et observateurs, par un responsable (un second responsable est créé à Lyon pour le vérifier) ; le compte
// d'arrivée est celui de C. Ferrand ; après chaque changement de compte, #toasts ne contient que sa confirmation, aucun
// message du compte d'avant (D8), par « Qui regarde » comme par une étape du parcours guidé, « Réinitialiser » ou une
// connexion suivie d'un rendu. Usage : node tests/qui-regarde.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t;
  const ESPACE_DU_ROLE = { proprietaire: 'societe', administrateur: 'societe', membre: 'etablissement', membre_cabinet: 'cabinet', expert_comptable: 'cabinet' };

  await t.step('le compte d’arrivée est connecté sans geste de l’utilisateur', async () => {
    const s = await page.evaluate(() => ({ nom: Lire.parUuid('users', Session.courante().compte).name, espace: Session.courante().espace }));
    t.expect(s.nom === 'C. Ferrand' && s.espace === 'societe', 'arrivée : C. Ferrand dans l’espace de sa société');
  });

  await t.step('Demonstration.comptes() ne donne ni identifiant ni état du mot de passe', async () => {
    const champs = await page.evaluate(() => [...new Set(Demonstration.comptes().map(c => Object.keys(c).sort().join(',')))]);
    t.expect(champs.length === 1 && champs[0] === 'etablissements,nom,raison_sociale,role_etablissement,role_societe,societe,statut,type_societe,uuid', 'comptes() : neuf champs, ni identifiant ni mot de passe (' + champs.join(' | ') + ')');
    t.expect(!/(?<![0-9])[0-9]{8}(?![0-9])/u.test(await page.evaluate(() => JSON.stringify(Demonstration.comptes()).replace(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/giu, ''))), 'comptes() : aucun nombre de huit chiffres, uuid ôtés');
  });

  await t.step('la fenêtre « Qui regarde » liste les comptes, sans identifiant ni mot de passe, sans appel au serveur', async () => {
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="who"]'); }), 'ouvrir la fenêtre : zéro appel au serveur');
    const n = await t.compter('[data-qui-compte]'), total = await page.evaluate(() => Demonstration.comptes().length);
    t.expect(n === total && n >= 25, 'la fenêtre : un bouton par compte (' + n + ' sur ' + total + ')');
    const fenetre = await t.texte('.pop, .pop-wide, #pop');
    const html = await page.evaluate(() => (document.querySelector('#pop') || document.body).outerHTML.replace(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/giu, ''));
    t.expect(!/\b\d{8}\b/.test(fenetre) && !/(?<![0-9])[0-9]{8}(?![0-9])/u.test(html) && !/mot de passe|identifiant/i.test(fenetre), 'la fenêtre : ni identifiant ni mot de passe, ni dans le texte ni dans le code de la page');
    const grisage = await page.evaluate(() => { const statut = new Map(Demonstration.comptes().map(c => [c.uuid, c.statut])); return [...document.querySelectorAll('[data-qui-compte]')].filter(b => b.disabled !== (statut.get(b.dataset.quiCompte) !== 'actif')).map(b => b.dataset.quiNom); });
    t.expect(grisage.length === 0, 'la fenêtre : un compte est grisé si et seulement s’il est suspendu ou retiré (' + grisage.join(', ') + ')');
  });

  const comptes = await page.evaluate(() => Demonstration.comptes().filter(c => c.statut === 'actif').map(c => ({ uuid: c.uuid, nom: c.nom, role: c.role_societe, societe: c.raison_sociale, etab: c.role_etablissement, cabinet: c.type_societe === 'cabinet' })));
  for (const c of comptes) {
    await t.step('compte ' + c.nom + ' (' + c.societe + ')', async () => {
      /* Des messages du compte d'avant sont à l'écran (un toast et un avertissement) quand on change de compte. */
      await page.evaluate(() => { toast('Message du compte d’avant : FDF', 'ok'); fiNotify('Avertissement du compte d’avant : FDF', 'warning'); });
      await t.clic('[data-a="who"]');
      const role = await page.$eval(`[data-qui-compte="${c.uuid}"]`, b => b.dataset.quiRole);
      await t.clic(`[data-qui-compte="${c.uuid}"]`);
      await page.waitForFunction(uuid => Session.courante().compte === uuid, c.uuid, { timeout: 5000 });
      await t.attendre(); await page.waitForTimeout(80);
      const toasts = await page.evaluate(([nom, role]) => ({ lus: [...document.querySelectorAll('#toasts > *')].map(x => x.innerText.replace(/\s+/g, ' ').trim()), attendu: Messages.texte('demonstration.qui_regarde.maintenant', { nom }) + ' · ' + role }), [c.nom, role]);
      t.expect(toasts.lus.length === 1 && toasts.lus[0] === toasts.attendu, c.nom + ' : après le changement de compte, #toasts ne contient que sa confirmation (' + JSON.stringify(toasts.lus) + ')');
      const etat = await page.evaluate(() => ({ espace: Session.courante().espace, menu: document.querySelectorAll('#side [data-a], #side .ni').length, nom: (document.querySelector('.who b') || {}).textContent || '', corps: document.querySelector('main').innerText.length }));
      t.expect(etat.espace === (c.cabinet ? 'cabinet' : ESPACE_DU_ROLE[c.role]), c.nom + ' : espace ' + etat.espace);
      t.expect(etat.menu >= 3 && etat.corps > 20, c.nom + ' : son menu (' + etat.menu + ' entrées) et sa page s’affichent');
      t.expect(etat.nom === c.nom, c.nom + ' : le nom est dans la barre du haut');
      /* L'état du mot de passe d'un compte (« Mot de passe : … ») ne se lit que par le compte lui-même, chez le propriétaire et, pour un vendeur ou un observateur de son établissement, chez son responsable (cahier/2 et plan, colonnes « vue de l'équipe ») : toute autre personne ne le voit sur aucun écran qu'elle ouvre (accueil, Comptes, la fiche de chaque compte, l'Équipe de chaque établissement de sa portée). */
      const pages = await page.evaluate(async () => {
        const textes = [], cartes = [], p = qui(), ecarts = [], montres = new Set();
        /* Les identifiants que la règle donne à la personne, d'après les tables de la base (__piliqi.lire), par uuid de compte. */
        const brut = (table, filtre = {}) => __piliqi.lire(table, filtre), s = Session.courante(), moi = brut('users').find(u => u.uuid === s.compte);
        const numeros = new Map(brut('identifiants').map(i => [i.user_id, i.identifiant])), lisibles = new Set([moi.id]);
        if (moi.role_societe === 'proprietaire') brut('users', { societe_id: moi.societe_id }).forEach(u => lisibles.add(u.id));
        if (s.espace === 'etablissement') {
          const ici = brut('etablissements').find(e => e.uuid === s.etablissement), role = brut('affectations', { user_id: moi.id }).filter(a => a.etablissement_id === ici.id && a.role).map(a => a.role)[0];
          if (role === 'responsable') brut('affectations').filter(a => a.etablissement_id === ici.id && ['vendeur', 'observateur'].includes(a.role)).forEach(a => { if (brut('users', { id: a.user_id })[0].role_societe === 'membre') lisibles.add(a.user_id); });
        }
        const attendus = new Map([...lisibles].filter(id => numeros.has(id)).map(id => [brut('users', { id })[0].uuid, numeros.get(id)]));
        const valeurs = new Set(attendus.values());
        const lire = (fiche = null) => {
          const app = document.getElementById('app'), dansLesCartes = [...app.querySelectorAll('.carte-membre')];
          dansLesCartes.filter(c => /Mot de passe : /.test(c.innerText) && c.dataset.uuid !== p.uuid).forEach(c => cartes.push(c.dataset.role));
          const copie = app.cloneNode(true); copie.querySelectorAll('.carte-membre').forEach(c => c.remove());
          textes.push({ tout: app.innerText, horsDesCartes: copie.textContent });
          /* Tout nombre de huit chiffres du code de la page (texte, attributs, recherche), uuid et SIREN ou SIRET écrits ôtés, est un identifiant que la personne lit. */
          const html = app.outerHTML.replace(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/giu, '').replace(/\b\d{3} \d{3} \d{3}( \d{5})?\b/gu, '');
          (html.match(/(?<![0-9])[0-9]{8}(?![0-9])/gu) || []).filter(n => !valeurs.has(n)).forEach(n => ecarts.push('nombre de huit chiffres qui n’est pas un identifiant lisible : ' + n));
          /* Chaque identifiant montré l'est sur la carte ou la fiche de son compte ; chaque carte et chaque fiche d'un compte lisible le montre. */
          app.querySelectorAll('[aria-label="Identifiant"]').forEach(el => {
            const carte = el.closest('.carte-membre, #liste-des-comptes tbody tr'), proprietaire = el.closest('.carte-proprietaire'), compte = carte ? carte.dataset.uuid : proprietaire ? s.compte : fiche;
            if (compte === null || attendus.get(compte) !== el.textContent) ecarts.push('identifiant ' + el.textContent + ' montré pour ' + compte); else montres.add(compte);
          });
          const dansLesLignes = [...app.querySelectorAll('#liste-des-comptes tbody tr')];
          dansLesLignes.filter(l => attendus.has(l.dataset.uuid)).forEach(l => { const el = l.querySelector('[aria-label="Identifiant"]'); if (!el || el.textContent !== attendus.get(l.dataset.uuid)) ecarts.push('la ligne de ' + l.cells[0].textContent + ' ne montre pas son identifiant'); });
          dansLesCartes.filter(c => attendus.has(c.dataset.uuid)).forEach(c => { const el = c.querySelector('[aria-label="Identifiant"]'); if (!el || el.textContent !== attendus.get(c.dataset.uuid)) ecarts.push('la carte de ' + c.getAttribute('aria-label') + ' ne montre pas son identifiant'); });
          if (fiche !== null && attendus.has(fiche) && !app.querySelector('[aria-label="Identifiant"]')) ecarts.push('la fiche ' + fiche + ' ne montre pas son identifiant');
        };
        const visiter = async route => { S.route[S.per] = route; render(); await new Promise(r => setTimeout(r, 60)); lire(route.v === 'soc' && route.t === 'roles' && route.x ? route.x : null); };
        lire();
        if (p.sp === 'soc' && ['prop', 'admin', 'adminp'].includes(p.role)) {
          await visiter({ v: 'soc', t: 'roles' });
          for (const u of Lire.ici('users')) await visiter({ v: 'soc', t: 'roles', x: u.uuid });
        }
        for (const e of Lire.ici('etablissements')) await visiter({ v: 'm', g: e.code, t: 'equipe' });
        return { n: textes.length, cartes, horsDesCartes: textes.some(x => /Mot de passe : /.test(x.horsDesCartes)), ecarts, montres: montres.size, attendus: attendus.size, tous: moi.role_societe === 'proprietaire' && s.espace === 'societe' };
      });
      const permis = c.role === 'proprietaire' ? null : c.etab === 'responsable' ? ['vendeur', 'observateur'] : [];
      t.expect(permis === null || (!pages.horsDesCartes && pages.cartes.every(role => permis.includes(role))), c.nom + ' : l’état du mot de passe d’un autre compte n’est lu que par le propriétaire, et par un responsable sur les seules cartes de ses vendeurs et observateurs (' + pages.n + ' écrans ouverts, cartes : ' + (pages.cartes.join(', ') || 'aucune') + ')');
      t.expect(pages.ecarts.length === 0, c.nom + ' : les ' + pages.n + ' écrans ouverts montrent exactement les identifiants que la personne lit (' + pages.montres + ' montrés ; ' + pages.ecarts.slice(0, 3).join(' | ') + ')');
      if (pages.tous) t.expect(pages.montres === pages.attendus && pages.attendus >= 1, c.nom + ' : le propriétaire voit, dans l’espace de sa société, l’identifiant de chaque compte (' + pages.montres + ' sur ' + pages.attendus + ')');
    });
  }

  await t.step('société sans dossier d’aujourd’hui (L. Marchand) : chaque entrée du menu, une fiche d’établissement, une fiche de compte, sans erreur', async () => {
    const uuid = await page.evaluate(() => Demonstration.comptes().find(c => c.nom === 'L. Marchand').uuid);
    await t.clic('[data-a="who"]'); await t.clic(`[data-qui-compte="${uuid}"]`);
    await page.waitForFunction(u => Session.courante().compte === u, uuid, { timeout: 5000 }); await t.attendre();
    const entrees = await page.evaluate(() => [...document.querySelectorAll('#side [data-a="go"][data-r]')].map(b => b.dataset.r));
    t.expect(entrees.length === 5, 'le menu : tableau de bord, comptes, établissements, journal d’audit (et l’en-tête de la société) : ' + entrees.length + ' entrées');
    for (const r of entrees) {
      await page.evaluate(route => { S.route[S.per] = JSON.parse(route); render(); }, r);
      const texte = await t.texte();
      t.expect(texte.length > 40 && !/Écran indisponible|introuvable/i.test(texte), 'entrée ' + r + ' : la page s’affiche (' + texte.slice(0, 40) + ')');
    }
    await page.evaluate(() => { S.route[S.per] = { v: 'soc', t: 'etabs' }; render(); });
    await t.clic('main [data-a="go"][data-r*=\'"x"\']');
    t.expect(/Répertoire Sirene/.test(await t.texte()), 'la fiche d’un établissement s’ouvre');
    await page.evaluate(() => { S.route[S.per] = { v: 'soc', t: 'roles' }; render(); });
    const lien = await page.$('main [data-a="go"][data-r*=\'"x"\']');
    t.expect(lien !== null, 'Comptes : chaque ligne mène à la fiche de son compte');
    if (lien !== null) {
      const nom = await page.evaluate(l => l.closest('tr').cells[0].textContent, lien);
      await lien.click(); await t.attendre();
      t.expect(await page.evaluate(n => document.querySelector('main h1') !== null && document.querySelector('main h1').textContent === n, nom), 'la fiche du compte « ' + nom + ' » s’ouvre sur son nom');
    }
    await page.evaluate(() => { S.route[S.per] = { v: 'soc', t: 'fin' }; render(); });
    const autre = await page.evaluate(() => ({ alerte: (document.querySelector('main [role="alert"]') || { innerText: '' }).innerText.trim(), attendu: Messages.texte('page.introuvable', {}), menu: document.querySelectorAll('#side [data-a="go"][data-r]').length }));
    t.expect(autre.alerte === autre.attendu && autre.menu === 5, 'une page des autres modules : l’alerte « ' + autre.attendu + ' » du catalogue, et le menu de la société reste (' + autre.alerte + ', ' + autre.menu + ' entrées)');
  });

  await t.step('un compte suspendu ou retiré ne se choisit pas', async () => {
    const grises = await page.evaluate(() => Demonstration.comptes().filter(c => c.statut !== 'actif').length);
    await t.clic('[data-a="who"]');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('[data-qui-compte][disabled]')].length) === grises, 'les comptes non actifs sont grisés (' + grises + ')');
  });

  /* Les données de départ n'ont, dans aucun établissement, un second responsable dont le mot de passe est encore
     l'identifiant : C. Ferrand en crée un à Lyon, pour que la règle se vérifie carte par carte (revue du rebranchement, I3.3). */
  await t.step('un responsable ne lit pas l’état du mot de passe d’un autre responsable de son établissement', async () => {
    const EQUIPE_DE_LYON = { v: 'm', g: 'LYO', t: 'equipe' };
    await t.aller('cferrand', EQUIPE_DE_LYON);
    const creation = await page.evaluate(async () => { const lyon = Lire.ici('etablissements').find(e => e.code === 'LYO').uuid; const r = await serveur('compte.creer', { role: 'responsable', etablissement: lyon, nom: 'R. Second' }, { jeton: '00000000-0000-4000-8000-00000000a301' }); return r.ok === true; });
    t.expect(creation, 'C. Ferrand crée R. Second, responsable à Lyon, son mot de passe encore son identifiant');
    await t.aller('cferrand', EQUIPE_DE_LYON);
    t.expect(/Mot de passe : /.test(await t.texte('.carte-membre[aria-label="R. Second"]')), 'le propriétaire lit l’état de son mot de passe sur sa carte');
    await t.aller('mjoseph', EQUIPE_DE_LYON);
    const carte = await page.evaluate(() => { const c = document.querySelector('.carte-membre[aria-label="R. Second"]'); return c === null ? null : { role: c.dataset.role, texte: c.innerText }; });
    t.expect(carte !== null && carte.role === 'responsable' && !/Mot de passe : /.test(carte.texte), 'M. Joseph, responsable à Lyon, voit la carte de R. Second sans l’état de son mot de passe (' + JSON.stringify(carte) + ')');
  });

  /* D8, par les autres chemins qui changent de compte : une étape du parcours guidé, « Réinitialiser », et la connexion
     suivie d'un rendu (le chemin de la sonde f1-fenetres.js du second contrôle). Les messages du compte d'avant
     s'effacent ; seule la confirmation du chemin reste. Ce pas se fait en dernier : « Réinitialiser » remet la base. */
  await t.step('le parcours guidé, « Réinitialiser » et une connexion suivie d’un rendu : #toasts ne garde aucun message du compte d’avant (D8)', async () => {
    const lus = () => page.evaluate(() => [...document.querySelectorAll('#toasts > *')].map(x => x.innerText.replace(/\s+/g, ' ').trim()));
    const messagesDAvant = () => page.evaluate(() => { toast('Message du compte d’avant : FDF', 'ok'); fiNotify('Avertissement du compte d’avant : FDF', 'warning'); });

    await t.aller('cferrand', { v: 'acc' });
    await messagesDAvant();
    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'dash' });
    const apresLeRendu = await lus();
    t.expect(apresLeRendu.length === 0, 'connexion de M. Joseph puis rendu : #toasts est vide (' + JSON.stringify(apresLeRendu) + ')');

    await t.aller('cferrand', { v: 'acc' });
    await t.clic('[data-a="tour"]');
    const etape = await page.evaluate(() => {
      const ici = Session.courante().compte;
      const bouton = [...document.querySelectorAll('#tour [data-a="tourgo"]')].find(b => { const compte = Pont.compteDe(TOUR[+b.dataset.s].steps[+b.dataset.i].p); return compte !== null && compte !== undefined && compte !== ici; });
      if (bouton === undefined) return null;
      bouton.setAttribute('data-essai-tour', '1');
      return { compte: Pont.compteDe(TOUR[+bouton.dataset.s].steps[+bouton.dataset.i].p) };
    });
    t.expect(etape !== null, 'le parcours guidé a une étape « Y aller » qui connecte un autre compte que C. Ferrand');
    if (etape !== null) {
      await messagesDAvant();
      await t.clic('[data-essai-tour="1"]');
      await page.waitForFunction(compte => Session.courante().compte === compte, etape.compte, { timeout: 5000 });
      await t.attendre(); await page.waitForTimeout(80);
      const nom = await page.evaluate(() => qui().n), parLeParcours = await lus();
      t.expect(parLeParcours.length === 1 && parLeParcours[0].startsWith('Vous êtes maintenant ' + nom + '.'), 'étape du parcours guidé vers ' + nom + ' : #toasts ne contient que sa confirmation (' + JSON.stringify(parLeParcours) + ')');
    }

    await page.evaluate(() => { S.tourOpen = false; render(); });
    await t.clic('[data-a="reset"]');
    await messagesDAvant();
    await t.clic('[data-a="resetok"]');
    await page.waitForFunction(() => { const p = qui(); return p !== null && p.n === 'C. Ferrand'; }, null, { timeout: 10000 });
    await t.attendre(); await page.waitForTimeout(80);
    const apresLaReinitialisation = await lus(), attendu = await page.evaluate(() => Messages.texte('demonstration.reinitialisee', {}));
    t.expect(apresLaReinitialisation.length === 1 && apresLaReinitialisation[0] === attendu, '« Réinitialiser » : #toasts ne contient que sa confirmation (' + JSON.stringify(apresLaReinitialisation) + ')');
  });

  await t.step('« Qui regarde » passe par le même gardien que les gestes : la page est occupée pendant la demande, et une erreur du code dit la phrase générique du catalogue, le détail va à la console, la page est libérée', async () => {
    await t.aller('cferrand', { v: 'acc' });
    const uuid = await page.evaluate(() => Demonstration.comptes().find(c => c.nom === 'L. Marchand').uuid);
    await t.clic('[data-a="who"]');
    const occupee = await page.evaluate(u => new Promise(resolve => { document.querySelector(`[data-qui-compte="${u}"]`).click(); resolve(document.body.hasAttribute('data-occupe')); }), uuid);
    await t.attendre();
    t.expect(occupee && await page.evaluate(u => Session.courante().compte === u, uuid) && !(await t.existe('body[data-occupe]')), '« Qui regarde » : la page est occupée pendant la demande, puis libérée, et le compte est connecté');
    await t.aller('cferrand', { v: 'acc' });
    const avant = t.erreurs.length;
    await page.evaluate(() => { window.__renduDAvant = render; document.querySelectorAll('#toasts .toast').forEach(x => x.remove()); render = () => { throw new Error('panne du rendu'); }; });
    await t.clic('[data-a="who"]');
    await page.evaluate(u => document.querySelector(`[data-qui-compte="${u}"]`).click(), uuid);
    await page.waitForFunction(() => !document.body.hasAttribute('data-occupe') && document.querySelectorAll('#toasts .toast').length > 0, null, { timeout: 5000 });
    const phrase = await page.evaluate(() => Messages.texte('refus.base.structure', {})), toast = await t.toast(), consignes = t.erreurs.splice(avant);
    await page.evaluate(() => { render = window.__renduDAvant; });
    t.expect(toast.includes(phrase) && !/panne/.test(toast), 'une erreur du rendu : l’écran dit « ' + toast.slice(0, 80) + ' »');
    t.expect(consignes.length >= 1 && consignes.some(c => /erreur d’un geste/.test(c)), 'le détail va à la console (' + consignes.join(' | ').slice(0, 140) + ')');
    t.expect(!(await t.existe('body[data-occupe]')), 'la page n’est plus occupée après l’échec');
  });

  /** Les messages de #toasts, en texte. */
  const messagesAffiches = () => page.evaluate(() => [...document.querySelectorAll('#toasts > *')].map(x => x.innerText.replace(/\s+/g, ' ').trim()));
  /** Choisit un compte dans « Qui regarde », par des clics, et attend sa connexion. */
  const choisirDansQuiRegarde = async nom => {
    const uuid = await page.evaluate(n => Demonstration.comptes().find(c => c.nom === n).uuid, nom);
    await t.clic('[data-a="who"]');
    await t.clic(`[data-qui-compte="${uuid}"]`);
    await page.waitForFunction(u => Session.courante().compte === u, uuid, { timeout: 5000 });
    await t.attendre(); await page.waitForTimeout(80);
  };
  /** Paul R. sur la TVA de novembre d'un dossier prête à télétransmettre (accord du client reçu) : le dossier, ou null. */
  const tvaPreteChezPaul = async () => {
    await t.aller('paul', { v: 'acc' });
    for (const dossier of await page.evaluate(() => Object.keys(S.tva || {}))) {
      await t.aller('paul', { v: 'dos', d: dossier, t: 'tva' });
      const pret = await page.evaluate(x => { const p = curPer(x); S.tva[x][p] = { st: 'okc', snap: ca3(x, p), at: stamp(), by: S.per }; render(); return document.querySelector('[data-a="tvaedi"]') !== null; }, dossier);
      if (pret) return dossier;
    }
    return null;
  };

  await t.step('« Réinitialiser » alors que C. Ferrand, le compte de départ, regarde déjà : son message d’avant la remise s’efface, seule la confirmation reste (défaut 2)', async () => {
    await t.aller('cferrand', { v: 'acc' });
    await choisirDansQuiRegarde('C. Ferrand');
    const avant = await messagesAffiches(), confirmation = await page.evaluate(() => Messages.texte('demonstration.qui_regarde.maintenant', { nom: 'C. Ferrand' }));
    t.expect(avant.length === 1 && avant[0].startsWith(confirmation), 'C. Ferrand se reconnecte par « Qui regarde » : un message de C. Ferrand avant la remise (' + JSON.stringify(avant) + ')');
    await t.clic('[data-a="reset"]');
    await t.clic('[data-a="resetok"]');
    await page.waitForFunction(() => { const p = qui(); return p !== null && p.n === 'C. Ferrand'; }, null, { timeout: 10000 });
    await t.attendre(); await page.waitForTimeout(80);
    const apres = await messagesAffiches(), attendu = await page.evaluate(() => Messages.texte('demonstration.reinitialisee', {}));
    t.expect(apres.length === 1 && apres[0] === attendu, '« Réinitialiser » depuis C. Ferrand : #toasts ne contient que la confirmation (' + JSON.stringify(apres) + ')');
  });

  await t.step('l’accusé de réception différé de « Télétransmettre » : il s’affiche à Paul R. qui regarde encore, jamais au compte choisi entre-temps dans « Qui regarde » ; la déclaration est déposée dans les deux cas (défaut 2)', async () => {
    for (const changer of [false, true]) {
      const d = await tvaPreteChezPaul();
      t.expect(d !== null, 'Paul R. : une TVA prête à télétransmettre, bouton « Télétransmettre » montré');
      if (d === null) return;
      await page.evaluate(() => document.querySelector('#toasts').replaceChildren());
      await t.clic('[data-a="tvaedi"]');
      if (changer) await choisirDansQuiRegarde('C. Ferrand');
      const juste = await messagesAffiches();
      await page.waitForTimeout(1800);
      const ensuite = await messagesAffiches(), etat = await page.evaluate(x => ({ qui: qui().n, st: S.tva[x][curPer(x)].st }), d);
      const accuse = ensuite.filter(m => /Accusé de réception de la DGFiP reçu/.test(m));
      if (changer) {
        t.expect(etat.qui === 'C. Ferrand' && accuse.length === 0 && !juste.some(m => /Télétransmi|DGFiP/.test(m)), 'Paul R. télétransmet, puis C. Ferrand regarde : 1,8 s après, aucun message de Paul R. chez C. Ferrand (' + JSON.stringify(ensuite) + ')');
      } else {
        t.expect(etat.qui === 'Paul R.' && accuse.length === 1, 'Paul R. télétransmet et regarde encore : l’accusé de réception s’affiche (' + JSON.stringify(ensuite) + ')');
      }
      t.expect(etat.st === 'acc', (changer ? 'C. Ferrand regarde' : 'Paul R. regarde') + ' : la déclaration du dossier ' + d + ' est déposée (' + etat.st + ')');
    }
  });

  await t.step('une télétransmission interrompue par un rechargement : son accusé s’affiche à Paul R. qui regarde encore, jamais au compte choisi avant la fin du minuteur (défaut 2, app-init.js)', async () => {
    for (const changer of [false, true]) {
      const d = await tvaPreteChezPaul();
      t.expect(d !== null, 'Paul R. : une TVA prête à télétransmettre');
      if (d === null) return;
      await page.evaluate(x => { const T = S.tva[x][curPer(x)]; T.st = 'edi'; T.ediAt = stamp(); T.ediBy = S.per; save(); }, d);
      await page.reload(); await page.evaluate(() => Demonstration.prete()); await t.attendre();
      const recharge = await page.evaluate(x => ({ qui: qui() === null ? null : qui().n, st: S.tva[x][curPer(x)].st }), d);
      t.expect(recharge.qui === 'Paul R.' && recharge.st === 'edi', 'après le rechargement : Paul R. regarde, la télétransmission attend son accusé (' + JSON.stringify(recharge) + ')');
      if (changer) {
        await t.aller('cferrand', { v: 'acc' });
        const auChangement = await page.evaluate(x => S.tva[x][curPer(x)].st, d);
        t.expect(auChangement === 'edi', 'C. Ferrand regarde avant la fin du minuteur du rechargement (' + auChangement + ')');
      }
      await page.waitForTimeout(1300);
      const ensuite = await messagesAffiches(), etat = await page.evaluate(x => ({ qui: qui().n, st: S.tva[x][curPer(x)].st }), d);
      const accuse = ensuite.filter(m => /Accusé de réception de la DGFiP reçu/.test(m));
      if (changer) t.expect(etat.qui === 'C. Ferrand' && accuse.length === 0, 'rechargement chez Paul R., puis C. Ferrand regarde : aucun accusé de Paul R. chez C. Ferrand (' + JSON.stringify(ensuite) + ')');
      else t.expect(etat.qui === 'Paul R.' && accuse.length === 1, 'rechargement chez Paul R., qui regarde encore : l’accusé s’affiche (' + JSON.stringify(ensuite) + ')');
      t.expect(etat.st === 'acc', 'la déclaration du dossier ' + d + ' est déposée après le rechargement (' + etat.st + ')');
    }
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
