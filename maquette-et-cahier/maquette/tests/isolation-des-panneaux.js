// Le panneau d'un établissement que la session ne lit pas (CLAUDE.md, « Produit » ; ecrans.md ; revue du rebranchement,
// F1) et la clé d'une personne, tirée de son uuid et jamais de son nom :
// 1. pour chaque compte actif d'une entreprise du jeu de départ et chaque établissement de toutes les sociétés que sa
//    portée ne lui montre pas (Lire.ici), le panneau de cet établissement (tableau de bord, équipe, factures) dit
//    « Page introuvable. » et la page entière (textes et attributs, barre latérale comprise) ne contient ni son nom, ni
//    son code, ni son SIRET, ni son uuid ; un compte d'un cabinet n'ouvre jamais le panneau d'un établissement : la même
//    route le laisse dans l'espace du cabinet (module 13) ;
// 2. un compte créé sous le nom d'un compte du jeu de départ (« M. Joseph », vendeur à Fort-de-France) a sa propre clé,
//    ne voit rien de Lyon, et Demonstration.compteDe refuse le nom ambigu ;
// 3. la clé du compte d'arrivée reste « cferrand » après un rechargement, après « Réinitialiser » et dans une page sans
//    IndexedDB (mémoire seule).
// Usage : node tests/isolation-des-panneaux.js piliqi-demo.html
const { chromium } = require('playwright');
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t;

  /** Connecte un compte par son uuid (geste de « Qui regarde ») et affiche une route ; rend la clé de la session. */
  const voir = (uuid, route) => page.evaluate(async ([u, r]) => {
    const reponse = await serveur('connexion.demonstration', { compte: u });
    if (!reponse.ok) throw new Error('connexion refusée : ' + reponse.refus.cle_message);
    S.tourOpen = false; closeModal(); closePop();
    S.route[qui().cle] = r; render();
    return qui().cle;
  }, [uuid, route]);

  await t.step('chaque compte, chaque établissement hors de sa portée : « Page introuvable. », rien de l’établissement dans la page ni dans la barre latérale', async () => {
    const tout = await page.evaluate(() => ({
      etabs: __piliqi.lire('etablissements').map(e => ({ uuid: e.uuid, nom: e.nom, code: e.code, siret: e.siret })),
      comptes: Demonstration.comptes().filter(c => c.statut === 'actif').map(c => ({ uuid: c.uuid, nom: c.nom, cabinet: c.type_societe === 'cabinet' })),
      introuvable: Messages.texte('page.introuvable', {}),
    }));
    let essais = 0;
    const fuites = [];
    for (const c of tout.comptes) {
      await voir(c.uuid, { v: 'acc' });
      const lus = await page.evaluate(() => Lire.ici('etablissements').map(e => e.uuid));
      const codesLus = new Set(tout.etabs.filter(e => lus.includes(e.uuid)).map(e => e.code));
      for (const e of tout.etabs.filter(x => !lus.includes(x.uuid))) {
        for (const ecran of ['dash', 'equipe', 'factures']) {
          await voir(c.uuid, { v: 'm', g: e.code, t: ecran });
          essais += 1;
          if (c.cabinet) {
            const espace = await page.evaluate(() => document.body.dataset.sp);
            if (espace !== 'cab') fuites.push(c.nom + ' sur ' + e.code + ' (' + ecran + ') : un compte du cabinet ouvre le panneau d’un établissement (' + espace + ')');
            continue;
          }
          const vu = await page.evaluate(() => ({ html: document.getElementById('app').innerHTML + document.getElementById('side').innerHTML, texte: document.getElementById('app').innerText + ' ' + document.getElementById('side').innerText, alerte: (document.querySelector('main [role="alert"]') || { innerText: '' }).innerText.trim() }));
          const trouve = [];
          if (vu.alerte !== tout.introuvable) trouve.push('pas d’alerte « ' + tout.introuvable + ' » (' + vu.alerte.slice(0, 60) + ')');
          if (vu.html.includes(e.nom) || vu.texte.includes(e.nom)) trouve.push('son nom');
          if (vu.html.includes(e.siret) || vu.html.includes(e.siret.replace(/^(\d{3})(\d{3})(\d{3})(\d{5})$/, '$1 $2 $3 $4'))) trouve.push('son SIRET');
          if (vu.html.includes(e.uuid)) trouve.push('son uuid');
          if (!codesLus.has(e.code) && (new RegExp('\\b' + e.code + '\\b').test(vu.texte) || vu.html.includes('&quot;g&quot;:&quot;' + e.code + '&quot;') || vu.html.includes('"g":"' + e.code + '"'))) trouve.push('son code');
          if (trouve.length) fuites.push(c.nom + ' sur ' + e.code + ' (' + ecran + ') : ' + trouve.join(', '));
        }
      }
    }
    fuites.forEach(f => console.log('  fuite : ' + f));
    t.expect(essais > 300, 'panneaux hors de la portée essayés : ' + essais);
    t.expect(fuites.length === 0, 'aucun panneau hors de la portée, barre latérale comprise, ne montre l’établissement' + (fuites.length ? ' : ' + fuites.slice(0, 12).join(' | ') + (fuites.length > 12 ? ' … (' + fuites.length + ')' : '') : ''));
  });

  await t.step('M. Joseph à Lyon, L. Ferrand à Fort-de-France : la barre latérale et la page ne disent rien de l’autre établissement de la société', async () => {
    const cas = [['mjoseph', { v: 'm', g: 'FDF', t: 'equipe' }, /Fort-de-France|Martinique|\bFDF\b/], ['lferrand', { v: 'm', g: 'LYO', t: 'equipe' }, /Lyon · Les Halles|\bLYO\b/], ['lferrand', { v: 'm', g: 'LYO', t: 'dash' }, /Lyon · Les Halles|\bLYO\b/]];
    for (const [cle, route, interdit] of cas) {
      await t.aller(cle, route);
      const vu = await page.evaluate(() => ({ barre: document.getElementById('side').innerText, page: document.getElementById('app').innerText, alerte: (document.querySelector('main [role="alert"]') || { innerText: '' }).innerText.trim() }));
      t.expect(!interdit.test(vu.barre), cle + ' sur ' + route.g + ' (' + route.t + ') : la barre latérale ne nomme pas l’établissement');
      t.expect(!interdit.test(vu.page), cle + ' sur ' + route.g + ' (' + route.t + ') : la page ne nomme pas l’établissement');
      t.expect(vu.alerte === 'Page introuvable.', cle + ' sur ' + route.g + ' (' + route.t + ') : « Page introuvable. »');
    }
    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'equipe' });
    t.expect(/Lyon · Les Halles/.test(await page.evaluate(() => document.getElementById('side').innerText)), 'M. Joseph sur son établissement : la barre latérale le nomme');
  });

  await t.step('un homonyme créé à Fort-de-France a sa propre clé et ne voit rien de Lyon', async () => {
    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'factures' });
    await t.aller('cferrand', { v: 'acc' });
    const cree = await page.evaluate(async () => {
      const fdf = Lire.ici('etablissements').find(e => e.code === 'FDF').uuid;
      const r = await serveur('compte.creer', { role: 'vendeur', etablissement: fdf, nom: 'M. Joseph' }, { jeton: '00000000-0000-4000-8000-00000000f101' });
      return r.ok ? r.resultat.uuid : r.refus.cle_message;
    });
    t.expect(/^[0-9a-f-]{36}$/.test(cree), 'C. Ferrand crée un vendeur « M. Joseph » à Fort-de-France (' + cree + ')');
    const cle = await voir(cree, { v: 'acc' });
    await page.evaluate(() => { S.route[qui().cle] = home(S.per); render(); });
    await t.attendre();
    const vu = await page.evaluate(() => ({ cle: qui().cle, route: JSON.stringify(route()), texte: document.getElementById('app').innerText, html: document.getElementById('app').innerHTML, lus: Lire.ici('etablissements').map(e => e.code) }));
    t.expect(cle === 'u:' + cree && vu.cle === cle, 'l’homonyme a pour clé « u: » et son uuid (' + vu.cle + ')');
    t.expect(vu.lus.join() === 'FDF', 'l’homonyme ne lit que Fort-de-France (' + vu.lus.join() + ')');
    t.expect(!/Lyon|\bLYO\b/.test(vu.texte) && !/&quot;g&quot;:&quot;LYO&quot;|"g":"LYO"/.test(vu.html), 'l’homonyme ne voit rien de Lyon, ni la route de M. Joseph de Lyon (' + vu.route + ')');
    const ambigu = await page.evaluate(() => { try { Demonstration.compteDe('M. Joseph'); return 'rendu'; } catch (e) { return e instanceof ErreurTechnique ? 'levé' : e.message; } });
    t.expect(ambigu === 'levé', 'Demonstration.compteDe(« M. Joseph ») lève : deux comptes portent ce nom (' + ambigu + ')');
    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'equipe' });
    const original = await page.evaluate(() => ({ cle: qui().cle, lus: Lire.ici('etablissements').map(e => e.code).join() }));
    t.expect(original.cle === 'mjoseph' && original.lus === 'LYO', '« Voir comme » M. Joseph (sa clé) connecte toujours le responsable de Lyon (' + JSON.stringify(original) + ')');
  });

  await t.step('la clé du compte d’arrivée tient après un rechargement et après « Réinitialiser »', async () => {
    await t.aller('cferrand', { v: 'acc' });
    await page.reload(); await page.evaluate(() => Demonstration.prete()); await t.attendre();
    t.expect(await page.evaluate(() => qui() !== null && qui().cle === 'cferrand'), 'après un rechargement : la clé « cferrand »');
    await page.evaluate(async () => { await Demonstration.reinitialiser(); await serveur('connexion.demonstration', { compte: Pont.compteDe('cferrand') }); render(); });
    t.expect(await page.evaluate(() => qui().cle === 'cferrand' && qui().n === 'C. Ferrand'), 'après « Réinitialiser » : la clé « cferrand »');
    t.expect(await page.evaluate(() => Demonstration.comptes().filter(c => c.nom === 'M. Joseph').length) === 1, 'après « Réinitialiser » : l’homonyme a disparu avec la base');
  });

  await t.step('sans IndexedDB (mémoire seule), la clé du compte d’arrivée est « cferrand »', async () => {
    const navigateur = await chromium.launch();
    const autre = await navigateur.newPage();
    const erreurs = [];
    autre.on('pageerror', e => erreurs.push(e.message));
    await autre.addInitScript(() => { Object.defineProperty(window, 'indexedDB', { value: undefined, configurable: true }); });
    await autre.goto('file://' + process.argv[2] + '?test=1');
    const etat = await autre.evaluate(async () => { const e = await Demonstration.prete(); return { memoire: e.ouverture !== null && e.ouverture.mode === 'memoire', cle: qui() === null ? null : qui().cle, bandeau: Demonstration.bandeau() }; });
    t.expect(etat.memoire && etat.cle === 'cferrand', 'mémoire seule : la base s’ouvre en mémoire et la clé est « cferrand » (' + JSON.stringify(etat) + ')');
    t.expect(erreurs.length === 0, 'mémoire seule : aucune erreur de page (' + erreurs.join(' | ') + ')');
    await navigateur.close();
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
