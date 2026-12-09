// Les fenêtres au clavier (correction 2, point 17) : une seule règle pour toute fenêtre de #modal, quel que soit l'écran qui
// l'écrit. À l'ouverture, le focus va au premier champ (sinon au premier bouton) ; Tab et Maj+Tab tournent dans la fenêtre
// sans en sortir ; Échap la ferme comme son bouton « Annuler » / « Fermer », sauf pendant l'envoi d'un geste ; à la
// fermeture, le focus revient au bouton qui l'a ouverte, ou au titre de la page quand ce bouton n'existe plus.
// Ouvrir et fermer une fenêtre n'appellent jamais le serveur. Usage : node tests/fenetres-clavier.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t;
  /** Où est le focus : dans la fenêtre ou non, et l'élément (balise, nom, data-a). */
  const focus = () => page.evaluate(() => { const a = document.activeElement; return { dansLaFenetre: !!a && !!a.closest('#modal'), balise: a ? a.tagName : '', nom: a ? (a.getAttribute('name') || a.id || '') : '', action: a ? (a.dataset.a || '') : '', uuid: a ? (a.closest('[data-uuid]') || { dataset: {} }).dataset.uuid || '' : '' }; });
  const fenetreOuverte = () => page.evaluate(() => document.getElementById('modal').childElementCount > 0);
  const appelsDepuis = () => page.evaluate(() => __piliqi.compteur.lire().length);
  /** Tab (ou Maj+Tab) `fois` fois : le focus reste-t-il dans la fenêtre à chaque pas, et la liste des éléments visités. */
  const tourner = async (fois, retour = false) => {
    const vus = [];
    for (let i = 0; i < fois; i++) {
      await page.keyboard.press(retour ? 'Shift+Tab' : 'Tab');
      const f = await focus();
      vus.push(f.dansLaFenetre ? f.balise + ':' + (f.nom || f.action) : 'HORS');
    }
    return vus;
  };
  /** Le nombre d'arrêts de Tab de la fenêtre (un groupe de boutons radio n'en compte qu'un). */
  const arrets = () => page.evaluate(() => arretsDeLaFenetre().length);
  /** Les règles communes d'une fenêtre ouverte : focus dedans, Tab et Maj+Tab sans en sortir, Échap la ferme. */
  const verifierLaFenetre = async (nom, ouvreurAttendu) => {
    t.expect(await fenetreOuverte(), nom + ' : la fenêtre est ouverte');
    t.expect((await focus()).dansLaFenetre, nom + ' : le focus est dans la fenêtre à son ouverture (' + JSON.stringify(await focus()) + ')');
    const n = await arrets();
    t.expect(n >= 2, nom + ' : au moins deux arrêts de Tab (' + n + ')');
    const avant = await tourner(n + 3);
    t.expect(!avant.includes('HORS'), nom + ' : Tab tourne dans la fenêtre sans en sortir (' + avant.join(' > ') + ')');
    const arriere = await tourner(n + 3, true);
    t.expect(!arriere.includes('HORS'), nom + ' : Maj+Tab tourne dans la fenêtre sans en sortir (' + arriere.join(' > ') + ')');
    t.expect(new Set(avant.slice(0, n)).size === Math.min(n, new Set(avant).size) && new Set(avant).size >= Math.min(n, 2), nom + ' : Tab visite chaque arrêt (' + new Set(avant).size + ' éléments pour ' + n + ' arrêts)');
    // Tab depuis le dernier arrêt revient au premier, Maj+Tab depuis le premier va au dernier.
    await page.evaluate(() => { const a = arretsDeLaFenetre(); a[a.length - 1].focus(); });
    await page.keyboard.press('Tab');
    t.expect(await page.evaluate(() => document.activeElement === arretsDeLaFenetre()[0]), nom + ' : Tab depuis le dernier arrêt revient au premier');
    await page.keyboard.press('Shift+Tab');
    t.expect(await page.evaluate(() => { const a = arretsDeLaFenetre(); return document.activeElement === a[a.length - 1]; }), nom + ' : Maj+Tab depuis le premier arrêt va au dernier');
    // Échap pendant l'envoi d'un geste : la fenêtre reste ; l'envoi fini, elle se ferme.
    await page.evaluate(() => occuper(1));
    await page.keyboard.press('Escape');
    t.expect(await fenetreOuverte(), nom + ' : Échap pendant l’envoi d’un geste ne ferme pas la fenêtre');
    await page.evaluate(() => occuper(-1));
    await page.keyboard.press('Escape');
    await page.waitForTimeout(60);
    t.expect(!(await fenetreOuverte()), nom + ' : Échap ferme la fenêtre une fois l’envoi fini');
    if (ouvreurAttendu === 'titre') t.expect(await page.evaluate(() => document.activeElement === document.querySelector('main h1')), nom + ' : le bouton qui l’avait ouverte n’existe plus, le focus revient au titre de la page');
    else t.expect(await page.evaluate(s => document.activeElement === document.querySelector(s), ouvreurAttendu), nom + ' : le focus revient au bouton qui l’avait ouverte (' + JSON.stringify(await focus()) + ')');
  };

  await t.step('« Rôle et autorisations » : focus, Tab, Échap, retour au bouton, zéro appel', async () => {
    await t.aller('cferrand', { v: 'm', g: 'LYO', t: 'equipe' });
    await t.remettre();
    const ouvreur = '.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]';
    await t.clic(ouvreur);
    await verifierLaFenetre('« Rôle et autorisations »', ouvreur);
    t.expect((await appelsDepuis()) === 0, '« Rôle et autorisations » : ouvrir et fermer au clavier n’appellent pas le serveur');
  });

  await t.step('« Créer un administrateur » : le focus va au premier champ, Tab, Échap, retour au bouton', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    await t.remettre();
    const ouvreur = '[data-a="m1adminnew"]';
    await t.clic(ouvreur);
    t.expect((await focus()).nom === 'nom', '« Créer un administrateur » : le focus est sur le champ « nom » (' + JSON.stringify(await focus()) + ')');
    await verifierLaFenetre('« Créer un administrateur »', ouvreur);
    t.expect((await appelsDepuis()) === 0, '« Créer un administrateur » : ouvrir et fermer au clavier n’appellent pas le serveur');
  });

  await t.step('fenêtre de mot de passe (fermer un établissement) : focus sur le mot de passe, retour à l’entrée du menu', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'etabs' });
    await t.remettre();
    const fdf = await t.uuidDe('FDF');
    const ouvreur = `.carte-etab[data-uuid="${fdf}"] [data-a="m1fermer"]`;
    await t.clic(`.carte-etab[data-uuid="${fdf}"] .menu-gestes__bouton`);
    await t.clic(ouvreur);
    t.expect((await focus()).nom === 'mdp', 'fenêtre de mot de passe : le focus est sur « Votre mot de passe » (' + JSON.stringify(await focus()) + ')');
    await verifierLaFenetre('fenêtre de mot de passe', ouvreur);
    t.expect((await appelsDepuis()) === 0, 'fenêtre de mot de passe : ouvrir et fermer au clavier n’appellent pas le serveur');
    t.expect(await t.existe(`.carte-etab[data-uuid="${fdf}"]`) && !(await t.toast()), 'fenêtre de mot de passe : Échap n’a rien fermé ni dit à l’écran');
  });

  await t.step('une fenêtre du reste de la maquette (openModal / fiModal) suit la même règle', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    await page.evaluate(() => { document.getElementById('app').insertAdjacentHTML('beforeend', '<button id="ouvreur-test" type="button">ouvrir</button>'); document.getElementById('ouvreur-test').focus(); fiModal({ h: 'Fenêtre d’essai', f: 'f-essai', body: '<form id="f-essai"><input name="un" type="text"><input name="deux" type="text"></form>' }); });
    await page.waitForTimeout(60);
    t.expect((await focus()).nom === 'un', 'fenêtre de la maquette : le focus est sur le premier champ (' + JSON.stringify(await focus()) + ')');
    await verifierLaFenetre('fenêtre de la maquette', '#ouvreur-test');
    await page.evaluate(() => document.getElementById('ouvreur-test').remove());
  });

  await t.step('le bouton qui a ouvert la fenêtre a disparu (la page s’est affichée de nouveau) : le focus revient au titre de la page', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    await page.evaluate(() => { document.getElementById('app').insertAdjacentHTML('beforeend', '<button id="ouvreur-test" type="button">ouvrir</button>'); document.getElementById('ouvreur-test').focus(); fiModal({ h: 'Ouvreur disparu', f: 'f-essai', body: '<form id="f-essai"><input name="un" type="text"></form>' }); document.getElementById('ouvreur-test').remove(); });
    await page.waitForTimeout(60);
    await verifierLaFenetre('ouvreur disparu', 'titre');
  });

  await t.step('une fenêtre sans champ : le focus va au premier bouton', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    await page.evaluate(() => { fiModal({ h: 'Sans champ', f: '', body: '<p>Un simple texte.</p>' }); });
    await page.waitForTimeout(60);
    const f = await focus();
    t.expect(f.dansLaFenetre && f.balise === 'BUTTON', 'fenêtre sans champ : le focus est sur un bouton de la fenêtre (' + JSON.stringify(f) + ')');
    await page.keyboard.press('Escape');
    t.expect(!(await fenetreOuverte()), 'fenêtre sans champ : Échap la ferme');
  });

  await t.step('Échap sans fenêtre : ne fait rien d’autre que fermer le menu ouvert', async () => {
    await t.aller('cferrand', { v: 'm', g: 'LYO', t: 'equipe' });
    await t.remettre();
    const erreursAvant = t.erreurs.length;
    await page.keyboard.press('Escape');
    t.expect(!(await fenetreOuverte()) && (await appelsDepuis()) === 0 && t.erreurs.length === erreursAvant, 'Échap sans fenêtre : rien ne s’ouvre, aucun appel');
  });

  t.bilan();
  await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
