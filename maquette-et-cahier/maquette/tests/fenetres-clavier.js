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
  /**
   * Les arrêts de Tab attendus, calculés ici dans le DOM de la fenêtre, sans la fonction de la page (arretsDeLaFenetre) :
   * chaque lien, bouton, champ, liste ou zone de texte, le résumé de chaque « details » (le premier de ses enfants
   * « summary », que le navigateur rend focalisable : la bulle « i »), et chaque élément à tabindex positif ou nul, qui
   * est rendu (une boîte, ni display: none, ni visibility: hidden, ni sous [hidden]) et actif (ni disabled, ni tabindex « -1 ») ;
   * un groupe de ronds (même nom, même formulaire) n'en compte qu'un : le coché, sinon le premier. Chacun reçoit son rang
   * dans data-essai-arret (un attribut du test, qui ne change que l'affichage) ; rend leur nombre.
   */
  const arrets = () => page.evaluate(() => {
    const fenetre = document.getElementById('modal');
    fenetre.querySelectorAll('[data-essai-arret]').forEach(e => e.removeAttribute('data-essai-arret'));
    const resume = e => e.parentElement !== null && e.parentElement.tagName === 'DETAILS' && [...e.parentElement.children].find(x => x.tagName === 'SUMMARY') === e;
    const candidats = [...fenetre.querySelectorAll('a[href], button, input, select, textarea, summary, [tabindex]')].filter(e => e.tagName !== 'SUMMARY' || resume(e));
    const rendu = e => e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden' && !e.closest('[hidden]');
    const actif = e => !e.disabled && e.getAttribute('tabindex') !== '-1' && !(e.tagName === 'INPUT' && e.type === 'hidden');
    const retenus = candidats.filter(e => rendu(e) && actif(e)).filter(e => {
      if (e.tagName !== 'INPUT' || e.type !== 'radio') return true;
      const groupe = candidats.filter(r => r.tagName === 'INPUT' && r.type === 'radio' && r.name === e.name && r.form === e.form && rendu(r) && actif(r));
      const coche = groupe.find(r => r.checked);
      return coche ? coche === e : groupe[0] === e;
    });
    retenus.forEach((e, i) => e.setAttribute('data-essai-arret', String(i)));
    return retenus.length;
  });
  /** Le rang (data-essai-arret) de l'élément qui a le focus, ou « HORS » s'il n'est pas un arrêt attendu de la fenêtre. */
  const rangDuFocus = () => page.evaluate(() => { const a = document.activeElement; return a && a.closest('#modal') && a.hasAttribute('data-essai-arret') ? Number(a.getAttribute('data-essai-arret')) : 'HORS:' + (a ? a.tagName + ':' + (a.getAttribute('name') || a.dataset.a || a.id || '') : ''); });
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
    // Depuis le premier arrêt attendu, Tab passe par chaque arrêt attendu dans l'ordre, puis revient au premier ; Maj+Tab fait le chemin inverse.
    await page.evaluate(() => document.querySelector('#modal [data-essai-arret="0"]').focus());
    const suite = [];
    for (let i = 0; i < n; i++) { await page.keyboard.press('Tab'); suite.push(await rangDuFocus()); }
    const attendue = [...Array(n).keys()].map(i => (i + 1) % n);
    t.expect(JSON.stringify(suite) === JSON.stringify(attendue), nom + ' : Tab passe par chacun des ' + n + ' arrêts attendus, dans l’ordre, puis revient au premier (' + suite.join(' > ') + ')');
    const inverse = [];
    for (let i = 0; i < n; i++) { await page.keyboard.press('Shift+Tab'); inverse.push(await rangDuFocus()); }
    const attendueInverse = [...Array(n).keys()].map(i => (n - 1 - i + n) % n);
    t.expect(JSON.stringify(inverse) === JSON.stringify(attendueInverse), nom + ' : Maj+Tab passe par chacun des arrêts dans l’ordre inverse, du premier au dernier (' + inverse.join(' > ') + ')');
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

  await t.step('« Rôle et autorisations » : la bulle « i » du rôle est un arrêt de Tab ; Entrée l’ouvre puis la ferme, sans fermer la fenêtre ni appeler le serveur', async () => {
    await t.aller('cferrand', { v: 'm', g: 'LYO', t: 'equipe' });
    await t.clic('.carte-membre[aria-label="D. Roux"] [data-a="m1droits"]');
    await t.remettre();
    const n = await arrets();
    const rang = await page.evaluate(() => { const s = document.querySelector('#modal details.bulle-i > summary'); return s && s.hasAttribute('data-essai-arret') ? Number(s.getAttribute('data-essai-arret')) : null; });
    t.expect(rang !== null, 'la bulle « i » du rôle est un des ' + n + ' arrêts attendus de la fenêtre (rang ' + rang + ')');
    t.expect(await page.evaluate(() => { const s = document.querySelector('#modal details.bulle-i > summary'); return arretsDeLaFenetre().includes(s); }), 'la bulle « i » est aussi un arrêt de la fenêtre pour la page (arretsDeLaFenetre)');
    await page.evaluate(() => document.querySelector('#modal [data-essai-arret="0"]').focus());
    const suite = [];
    for (let i = 0; i < n && (await rangDuFocus()) !== rang; i++) { await page.keyboard.press('Tab'); suite.push(await rangDuFocus()); }
    const surLaBulle = await page.evaluate(() => document.activeElement === document.querySelector('#modal details.bulle-i > summary'));
    t.expect(surLaBulle, 'Tab, depuis le premier arrêt, atteint la bulle « i » (' + suite.join(' > ') + ')');
    const ouverte = () => page.evaluate(() => { const d = document.querySelector('#modal details.bulle-i'); const texte = d.querySelector('.bulle-i__texte'); return { ouverte: d.open, texte: texte.getClientRects().length > 0 && texte.innerText.trim().length > 0 }; });
    await page.keyboard.press('Enter');
    await page.waitForTimeout(60);
    const apresEntree = await ouverte();
    t.expect(apresEntree.ouverte && apresEntree.texte && await fenetreOuverte(), 'Entrée ouvre la bulle « i » : son texte se lit, la fenêtre reste ouverte (' + JSON.stringify(apresEntree) + ')');
    t.expect((await focus()).dansLaFenetre && await page.evaluate(() => document.activeElement === document.querySelector('#modal details.bulle-i > summary')), 'le focus reste sur la bulle « i »');
    await page.keyboard.press('Enter');
    await page.waitForTimeout(60);
    const apresSeconde = await ouverte();
    t.expect(!apresSeconde.ouverte && !apresSeconde.texte && await fenetreOuverte(), 'Entrée de nouveau la ferme, la fenêtre reste ouverte (' + JSON.stringify(apresSeconde) + ')');
    await page.keyboard.press('Tab');
    t.expect((await rangDuFocus()) === (rang + 1) % n, 'Tab, après la bulle, passe à l’arrêt suivant (' + (await rangDuFocus()) + ')');
    t.expect((await appelsDepuis()) === 0, 'la bulle « i » s’ouvre et se ferme au clavier sans appel au serveur');
    await page.keyboard.press('Escape');
    await page.waitForTimeout(60);
    t.expect(!(await fenetreOuverte()), 'Échap ferme la fenêtre');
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
