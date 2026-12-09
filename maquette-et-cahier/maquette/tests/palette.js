// La palette (Ctrl K) dans le panneau d'un établissement (ecrans.md : « Ctrl K ouvre une palette des écrans permis au
// compte, sans appel au serveur ; elle ne cherche pas de fiches » ; « Dans le panneau d'un établissement, sur toute
// route, le menu est celui de l'établissement de la session, jamais celui de la société » ; correction 6).
// Pour chaque panneau essayé — le propriétaire et une administratrice par espace.ouvrir, un responsable et une vendeuse
// à leur connexion, le propriétaire d'une autre société, la société dont les écrans de l'établissement ne sont pas
// encore rebranchés (aucun menu) — et sur la route de l'établissement comme sur celle d'une page de la société :
// - la palette propose exactement les écrans du menu du panneau, dans son ordre, plus les trois entrées de la
//   démonstration (« Qui regarde », le parcours guidé, « Réinitialiser ») ; aucun écran de la société ;
// - chaque écran proposé mène à une route de l'établissement de la session, qui s'affiche (ni « Page introuvable. » ni
//   « pas ouverte ») ;
// - aucun texte de la palette ne nomme un autre établissement, de la société ou d'une autre société ;
// - la vendeuse a moins d'écrans que le responsable de son établissement ;
// - un établissement qui n'a pas coché « Revente d'articles » (Saint-Pierre, « Hébergement » seul) n'a ni au menu ni à la
//   palette les écrans de cette activité (fournisseurs, factures d'achat, avoirs fournisseur, inventaire d'ouverture),
//   qu'un établissement qui l'a cochée (Fort-de-France) a ;
// - Ctrl K, la saisie, les flèches, Entrée, le clic sur un résultat et Échap n'appellent jamais le serveur.
// Usage : node tests/palette.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t;
  const DEMONSTRATION = ['Qui regarde : choisir un compte', 'Ouvrir le parcours guidé', 'Réinitialiser la démo'];
  const appels = () => page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste).join());
  /** Affiche une route sans reconnecter le compte (t.aller rouvrirait l'espace du compte). */
  const afficher = route => page.evaluate(r => { S.route[qui().cle] = r; S.tourOpen = false; closeModal(); closePop(); render(); }, route).then(() => t.attendre());
  /** Connecte `cle` ; pour un compte de la société, ouvre le panneau de l'établissement `code` par espace.ouvrir. */
  const panneau = async (cle, code, parEspaceOuvrir) => {
    await t.aller(cle, { v: 'acc' });
    if (parEspaceOuvrir) {
      const ouvert = await page.evaluate(async c => { const e = Lire.ici('etablissements').find(x => x.code === c); const r = await serveur('espace.ouvrir', { espace: 'etablissement', etablissement: e.uuid }); return r.ok ? Session.courante().espace : r.refus.cle_message; }, code);
      t.expect(ouvert === 'etablissement', cle + ' : espace.ouvrir ouvre le panneau de ' + code + ' (' + ouvert + ')');
    }
    await afficher({ v: 'm', g: code, t: 'dash' });
    t.expect(await page.evaluate(() => dansLePanneauDUnEtablissement() && Session.courante().espace === 'etablissement'), cle + ' : la session est dans le panneau de ' + code);
  };
  /** La palette entière (paletteItems), le menu du panneau tel qu'il s'affiche, et les autres établissements, à ne jamais nommer. */
  const lire = () => page.evaluate(() => {
    const menu = [...document.querySelectorAll('#side button.ni[data-r]')].map(b => ({ l: b.querySelector('.nl').textContent.trim(), r: JSON.parse(b.dataset.r) }));
    const ici = qui().etabCode;
    const autres = __piliqi.lire('etablissements').filter(e => e.code !== ici).flatMap(e => [e.nom, e.code]);
    return { items: paletteItems().map(x => ({ l: x.l, s: x.s })), menu, code: ici, autres };
  });
  const nomme = (textes, texte) => textes.filter(x => new RegExp('(^|[^\\p{L}\\d])' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^\\p{L}\\d])', 'u').test(texte));

  /** Vérifie la palette d'un panneau, sur sa route et sur une page de la société ; rend le nombre d'écrans proposés. */
  const verifier = async (cle, code, attendAucunEcran = false) => {
    let ecrans = 0;
    for (const route of [{ v: 'm', g: code, t: 'dash' }, { v: 'acc' }, { v: 'soc', t: 'roles' }]) {
      await afficher(route);
      await t.remettre();
      const lu = await lire();
      const proposes = lu.items.filter(x => !DEMONSTRATION.includes(x.l));
      const demo = lu.items.filter(x => DEMONSTRATION.includes(x.l)).map(x => x.l);
      const menu = lu.menu.filter(x => x.r.v === 'm' && x.r.g === code);
      t.expect(JSON.stringify(demo) === JSON.stringify(DEMONSTRATION), cle + ', ' + JSON.stringify(route) + ' : les trois entrées de la démonstration (' + demo + ')');
      t.expect(lu.menu.every(x => x.r.v === 'm' && x.r.g === code), cle + ', ' + JSON.stringify(route) + ' : le menu est celui de ' + code + ' (' + lu.menu.map(x => JSON.stringify(x.r)).filter(x => !x.includes('"g":"' + code + '"')).join(' ') + ')');
      const libellesDuMenu = menu.map(x => x.l);
      t.expect(JSON.stringify(proposes.map(x => x.l)) === JSON.stringify(libellesDuMenu), cle + ', ' + JSON.stringify(route) + ' : la palette propose exactement les écrans du menu, dans son ordre (palette : ' + proposes.map(x => x.l).join(', ') + ' ; menu : ' + libellesDuMenu.join(', ') + ')');
      t.expect(!attendAucunEcran || proposes.length === 0, cle + ' : sans menu, aucun écran proposé (' + proposes.length + ')');
      const texte = lu.items.map(x => x.l + ' ' + x.s).join(' | ');
      t.expect(nomme(lu.autres, texte).length === 0 && !/établissements/i.test(texte), cle + ', ' + JSON.stringify(route) + ' : la palette ne nomme aucun autre établissement (' + nomme(lu.autres, texte).join(', ') + ')');
      t.expect(!/Comptes|Vérification|Cabinet comptable|Trésorerie|Impôts|Mon cabinet|Identité de la société|Journal d’audit/.test(proposes.map(x => x.l).join(' | ')), cle + ', ' + JSON.stringify(route) + ' : aucun écran de la société (' + proposes.map(x => x.l).join(', ') + ')');
      t.expect(await appels() === '', cle + ', ' + JSON.stringify(route) + ' : lire la palette n’appelle pas le serveur (' + await appels() + ')');
      ecrans = proposes.length;
    }
    /* Chaque écran proposé, lancé comme le fait la palette (A.palrun : fermer la fenêtre, puis l'entrée) : une route de l'établissement de la session, qui s'affiche, sans appel. */
    const nombre = await page.evaluate(() => paletteItems().length);
    for (let i = 0; i < nombre; i += 1) {
      await afficher({ v: 'acc' });
      const libelle = await page.evaluate(n => paletteItems()[n].l, i);
      if (DEMONSTRATION.includes(libelle)) continue;
      await t.remettre();
      await page.evaluate(n => { const x = paletteItems()[n]; closeModal(); x.run(); }, i);
      await t.attendre();
      const apres = await page.evaluate(() => ({ r: route(), introuvable: !!document.querySelector('main [data-page="introuvable"]'), pasOuverte: !!document.querySelector('main [data-page="pas-ouverte"]'), espace: Session.courante().espace }));
      t.expect(apres.r.v === 'm' && apres.r.g === code && !apres.introuvable && !apres.pasOuverte && apres.espace === 'etablissement' && await appels() === '', cle + ', « ' + libelle + ' » : la route ' + JSON.stringify(apres.r) + ' de ' + code + ' s’affiche, sans appel (' + await appels() + ')');
    }
    return ecrans;
  };

  await t.step('les panneaux : la palette propose les écrans du menu de l’établissement de la session, jamais ceux de la société ni un autre établissement', async () => {
    await panneau('cferrand', 'FDF', true);
    const proprietaire = await verifier('cferrand', 'FDF');
    /* Les écrans de « Revente d'articles » : à Fort-de-France, qui l'a cochée ; jamais à Saint-Pierre (« Hébergement » seul). */
    const ECRANS_DE_LA_REVENTE = ['Fournisseurs', 'Factures d’achat', 'Avoirs fournisseur', 'Inventaire d’ouverture'];
    const activites = code => page.evaluate(c => { const e = Lire.ici('etablissements').find(x => x.code === c); return e ? { revente: e.revente_articles, hebergement: e.hebergement } : null; }, code);
    const deLaRevente = () => page.evaluate(liste => ({
      palette: paletteItems().map(x => x.l).filter(l => liste.includes(l)),
      menu: [...document.querySelectorAll('#side button.ni[data-r] .nl')].map(b => b.textContent.trim()).filter(l => liste.includes(l)),
    }), ECRANS_DE_LA_REVENTE);
    const fdf = await activites('FDF');
    await afficher({ v: 'm', g: 'FDF', t: 'dash' });
    const aFortDeFrance = await deLaRevente();
    t.expect(fdf && fdf.revente === true && JSON.stringify(aFortDeFrance.palette) === JSON.stringify(ECRANS_DE_LA_REVENTE) && JSON.stringify(aFortDeFrance.menu) === JSON.stringify(ECRANS_DE_LA_REVENTE), 'cferrand, FDF (« Revente d’articles » cochée) : le menu et la palette ont ses quatre écrans (' + JSON.stringify({ fdf, aFortDeFrance }) + ')');
    await panneau('cferrand', 'SPM', true);
    await verifier('cferrand', 'SPM');
    const spm = await activites('SPM');
    for (const route of [{ v: 'm', g: 'SPM', t: 'dash' }, { v: 'acc' }]) {
      await afficher(route);
      const aSaintPierre = await deLaRevente();
      t.expect(spm && spm.revente === false && spm.hebergement === true && aSaintPierre.palette.length === 0 && aSaintPierre.menu.length === 0, 'cferrand, SPM (« Hébergement » seul), ' + JSON.stringify(route) + ' : ni le menu ni la palette n’ont un écran de « Revente d’articles » (' + JSON.stringify({ spm, aSaintPierre }) + ')');
    }
    t.expect(await appels() === '', 'lire les écrans des activités n’appelle pas le serveur (' + await appels() + ')');
    await panneau('lferrand', 'FDF', true);
    await verifier('lferrand', 'FDF');
    await panneau('shaddad', 'PAR', true);
    await verifier('shaddad', 'PAR');
    await panneau('plucien', 'FDF', false);
    const responsable = await verifier('plucien', 'FDF');
    await panneau('jmarierose', 'FDF', false);
    const vendeuse = await verifier('jmarierose', 'FDF');
    t.expect(proprietaire > 0 && responsable > 0 && vendeuse > 0 && vendeuse < responsable, 'la vendeuse a moins d’écrans que le responsable de Fort-de-France (' + vendeuse + ' < ' + responsable + ' ; propriétaire : ' + proprietaire + ')');
    const sansCloture = await page.evaluate(() => !paletteItems().some(x => x.l === 'Clôtures de caisse') && paletteItems().some(x => x.l === 'Ma caisse'));
    t.expect(sansCloture, 'J. Marie-Rose (vendeuse) : « Ma caisse », sans « Clôtures de caisse »');
    /* La société dont les écrans de l'établissement ne sont pas encore rebranchés : son panneau n'a pas de menu, la palette aucun écran. */
    await t.aller('lmarchand', { v: 'acc' });
    const bou = await page.evaluate(async () => { const e = Lire.ici('etablissements')[0]; const r = await serveur('espace.ouvrir', { espace: 'etablissement', etablissement: e.uuid }); return r.ok ? e.code : r.refus.cle_message; });
    t.expect(/^[A-Z0-9]+$/.test(bou), 'lmarchand : espace.ouvrir ouvre le panneau de son établissement (' + bou + ')');
    for (const route of [{ v: 'm', g: bou, t: 'equipe' }, { v: 'acc' }]) {
      await afficher(route);
      const lu = await lire();
      t.expect(JSON.stringify(lu.items.map(x => x.l)) === JSON.stringify(DEMONSTRATION) && lu.menu.length === 0, 'lmarchand, ' + JSON.stringify(route) + ' : ni menu, ni écran dans la palette, seulement la démonstration (' + lu.items.map(x => x.l).join(', ') + ')');
    }
  });

  await t.step('les gestes de la palette, au clavier et à la souris, dans le panneau de Fort-de-France : Ctrl K, la saisie, les flèches, Entrée, le clic, Échap ; aucun appel au serveur', async () => {
    await panneau('plucien', 'FDF', false);
    await afficher({ v: 'acc' });
    await t.remettre();
    await page.keyboard.press('Control+k');
    t.expect(await t.existe('#palq') && await page.evaluate(() => document.activeElement && document.activeElement.id === 'palq'), 'Ctrl K ouvre la palette, la saisie a le focus');
    const premiers = await page.evaluate(() => [...document.querySelectorAll('#palres .pr b')].map(b => b.textContent));
    t.expect(premiers.length > 0 && premiers[0] === 'Qui regarde : choisir un compte' && premiers.slice(1).every(l => DEMONSTRATION.includes(l) || !/Comptes|Vérification|Cabinet comptable/.test(l)), 'la liste affichée commence par « Qui regarde », sans écran de la société (' + premiers.join(', ') + ')');
    await page.keyboard.type('equipe');
    await page.waitForTimeout(60);
    const trouves = await page.evaluate(() => [...document.querySelectorAll('#palres .pr')].map(b => b.querySelector('b').textContent + ' · ' + b.querySelector('small').textContent));
    t.expect(trouves.length === 1 && /^Équipe de l’établissement · Paramètres · /.test(trouves[0]), 'la saisie « equipe » (sans accent ni majuscule) trouve « Équipe de l’établissement », de son groupe et de l’établissement (' + trouves.join(' | ') + ')');
    await page.keyboard.press('Enter');
    await t.attendre();
    const apresEntree = await page.evaluate(() => ({ r: route(), modal: !!document.querySelector('#palq'), pasOuverte: !!document.querySelector('main [data-page="pas-ouverte"]') }));
    t.expect(apresEntree.r.v === 'm' && apresEntree.r.g === 'FDF' && apresEntree.r.t === 'equipe' && !apresEntree.modal && !apresEntree.pasOuverte, 'Entrée mène à l’équipe de Fort-de-France et ferme la palette (' + JSON.stringify(apresEntree.r) + ')');
    await afficher({ v: 'acc' });
    await page.keyboard.press('Control+k');
    await page.keyboard.type('caisse');
    await page.waitForTimeout(60);
    const avant = await page.evaluate(() => [...document.querySelectorAll('#palres .pr')].map(b => b.querySelector('b').textContent));
    await page.keyboard.press('ArrowDown');
    const choisi = await page.evaluate(() => { const on = document.querySelector('#palres .pr.on'); return on ? on.querySelector('b').textContent : null; });
    t.expect(avant.length > 1 && choisi === avant[1], 'la flèche vers le bas choisit le deuxième résultat (' + avant.join(', ') + ' ; choisi : ' + choisi + ')');
    await page.keyboard.press('ArrowUp');
    const remonte = await page.evaluate(() => { const on = document.querySelector('#palres .pr.on'); return on ? on.querySelector('b').textContent : null; });
    t.expect(remonte === avant[0], 'la flèche vers le haut revient au premier (' + remonte + ')');
    await page.click('#palres .pr:nth-child(2)');
    await t.attendre();
    const apresClic = await page.evaluate(() => ({ r: route(), modal: !!document.querySelector('#palq') }));
    t.expect(apresClic.r.v === 'm' && apresClic.r.g === 'FDF' && !apresClic.modal, 'un clic sur un résultat mène à son écran de Fort-de-France et ferme la palette (' + JSON.stringify(apresClic.r) + ')');
    await page.keyboard.press('Control+k');
    await page.keyboard.type('comptes');
    await page.waitForTimeout(60);
    t.expect(await page.evaluate(() => document.querySelectorAll('#palres .pr').length === 0 && /Aucun résultat/.test(document.querySelector('#palres').innerText)), 'la saisie « comptes » (une page de la société) : aucun résultat');
    await page.keyboard.press('Escape');
    t.expect(!(await t.existe('#palq')), 'Échap ferme la palette');
    t.expect(await appels() === '', 'aucun geste de la palette n’a appelé le serveur (' + await appels() + ')');
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
