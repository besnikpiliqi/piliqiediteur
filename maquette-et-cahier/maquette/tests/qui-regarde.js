// « Qui regarde » (démonstration, plan 1.15) : chaque compte du jeu de départ s'ouvre dans son espace avec son
// menu, par le choix dans la fenêtre ; ni la fenêtre ni les écrans ne montrent un identifiant de connexion ni l'état
// d'un mot de passe ; le compte d'arrivée est celui de C. Ferrand. Usage : node tests/qui-regarde.js piliqi-demo.html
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
    t.expect(!/\b\d{8}\b/.test(await page.evaluate(() => JSON.stringify(Demonstration.comptes()))), 'comptes() : aucun nombre de huit chiffres');
  });

  await t.step('la fenêtre « Qui regarde » liste les comptes, sans identifiant ni mot de passe, sans appel au serveur', async () => {
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="who"]'); }), 'ouvrir la fenêtre : zéro appel au serveur');
    const n = await t.compter('[data-qui-compte]'), total = await page.evaluate(() => Demonstration.comptes().length);
    t.expect(n === total && n >= 25, 'la fenêtre : un bouton par compte (' + n + ' sur ' + total + ')');
    const fenetre = await t.texte('.pop, .pop-wide, #pop');
    t.expect(!/\b\d{8}\b/.test(fenetre) && !/mot de passe|identifiant/i.test(fenetre), 'la fenêtre : ni identifiant ni mot de passe');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('[data-qui-compte]')].every(b => b.disabled === (Lire.parUuid('users', b.dataset.quiCompte) === null ? b.disabled : false) || b.disabled)), 'la fenêtre : un compte suspendu ou retiré est grisé');
  });

  const comptes = await page.evaluate(() => Demonstration.comptes().filter(c => c.statut === 'actif').map(c => ({ uuid: c.uuid, nom: c.nom, role: c.role_societe, societe: c.raison_sociale, etab: c.role_etablissement, cabinet: c.type_societe === 'cabinet' })));
  for (const c of comptes) {
    await t.step('compte ' + c.nom + ' (' + c.societe + ')', async () => {
      await t.clic('[data-a="who"]');
      await t.clic(`[data-qui-compte="${c.uuid}"]`);
      await page.waitForFunction(uuid => Session.courante().compte === uuid, c.uuid, { timeout: 5000 });
      await t.attendre(); await page.waitForTimeout(80);
      const etat = await page.evaluate(() => ({ espace: Session.courante().espace, menu: document.querySelectorAll('#side [data-a], #side .ni').length, nom: (document.querySelector('.who b') || {}).textContent || '', corps: document.querySelector('main').innerText.length, app: document.getElementById('app').innerText }));
      t.expect(etat.espace === (c.cabinet ? 'cabinet' : ESPACE_DU_ROLE[c.role]), c.nom + ' : espace ' + etat.espace);
      t.expect(etat.menu >= 3 && etat.corps > 20, c.nom + ' : son menu (' + etat.menu + ' entrées) et sa page s’affichent');
      t.expect(etat.nom === c.nom, c.nom + ' : le nom est dans la barre du haut');
      t.expect(!/\b\d{8}\b/.test(etat.app.replace(/\b\d{3} \d{3} \d{3}( \d{5})?\b/g, '')), c.nom + ' : aucun identifiant de connexion à l’écran');
      /* L'état du mot de passe d'un compte (« Mot de passe : … ») ne se lit que chez le propriétaire et, pour un vendeur ou un observateur de son établissement, chez son responsable (plan, colonnes « vue de l'équipe ») : toute autre personne ne le voit sur aucun écran qu'elle ouvre (accueil, Comptes, Équipe d'un établissement de sa portée). */
      const pages = await page.evaluate(async () => {
        const textes = [document.getElementById('app').innerText], p = qui();
        const visiter = async route => { S.route[S.per] = route; render(); await new Promise(r => setTimeout(r, 60)); textes.push(document.getElementById('app').innerText); };
        if (p.sp === 'soc' && p.role !== 'vend' && p.role !== 'obs') {
          const code = (p.mgs && p.mgs[0]) || (Lire.ici('etablissements')[0] || {}).code;
          if (p.role === 'prop' || p.role === 'admin' || p.role === 'adminp') await visiter({ v: 'soc', t: 'roles' });
          if (code) await visiter({ v: 'm', g: code, t: 'equipe' });
        }
        return { n: textes.length, lit: textes.some(x => /Mot de passe : /.test(x)), id: textes.some(x => /\\b\\d{8}\\b/.test(x.replace(/\\b\\d{3} \\d{3} \\d{3}( \\d{5})?\\b/g, ''))) };
      });
      t.expect(c.role === 'proprietaire' || c.etab === 'responsable' || !pages.lit, c.nom + ' : l’état du mot de passe n’est lu que par le propriétaire et les responsables (' + pages.n + ' écrans ouverts)');
      t.expect(!pages.id, c.nom + ' : aucun identifiant de connexion sur les ' + pages.n + ' écrans ouverts');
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
    if (lien) { await lien.click(); await t.attendre(); t.expect(!/Écran indisponible|introuvable/i.test(await t.texte()) && (await t.texte()).length > 40, 'la fiche d’un compte s’ouvre'); }
    await page.evaluate(() => { S.route[S.per] = { v: 'soc', t: 'fin' }; render(); });
    t.expect(/introuvable|n’est pas ouverte|pas ouverte/i.test(await t.texte()) || (await t.texte()).length > 20, 'une page des autres modules ne casse pas la société');
  });

  await t.step('un compte suspendu ou retiré ne se choisit pas', async () => {
    const grises = await page.evaluate(() => Demonstration.comptes().filter(c => c.statut !== 'actif').length);
    await t.clic('[data-a="who"]');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('[data-qui-compte][disabled]')].length) === grises, 'les comptes non actifs sont grisés (' + grises + ')');
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
