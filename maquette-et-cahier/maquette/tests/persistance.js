// La base vit dans le navigateur (IndexedDB) : ce qu'un geste a écrit survit au rechargement de la page, « Réinitialiser »
// remet les données fictives et reconnecte le compte d'arrivée, une version du schéma qui change remet tout à zéro et le dit
// dans le bandeau, et sans IndexedDB (navigation privée, données bloquées) la maquette marche en mémoire seule et le dit.
// Usage : node tests/persistance.js piliqi-demo.html
const fs = require('fs');
const path = require('path');
const { ouvrir } = require('./m1-outils');
(async () => {
  const fichier = process.argv[2];
  const EQUIPE = code => ({ v: 'm', g: code, t: 'equipe' });
  const carte = '.carte-membre[aria-label="A. Vidal"]';
  /** Nomme A. Vidal responsable de Lyon, par l'écran (compte.nommer_responsable). */
  const nommer = async t => { await t.aller('cferrand', EQUIPE('LYO')); await t.clic(carte + ' .menu-gestes__bouton'); await t.clic(carte + ' [data-a="m1nommer"]'); await t.clic('#modal button[type=submit]'); };
  /** Recharge la page et attend la base. Rien n'y remet la session de l'onglet : le navigateur la garde, ou le test échoue. */
  const recharger = async t => { await t.page.reload(); await t.page.evaluate(() => Demonstration.prete()); await t.attendre(); };
  const bandeau = t => t.page.evaluate(() => { const b = document.getElementById('bandeau-demonstration'); return b ? b.textContent : null; });
  const responsable = async t => { await t.aller('cferrand', EQUIPE('LYO')); return /Responsable/.test(await t.texte(carte)); };

  const t = await ouvrir(fichier);
  const { page } = t;

  await t.step('un geste survit au rechargement de la page ; le compte connecté aussi (session de l’onglet)', async () => {
    t.expect(!(await responsable(t)), 'départ : A. Vidal n’est pas responsable');
    t.expect(await bandeau(t) === null, 'départ : aucun bandeau d’état (IndexedDB disponible, rien à dire)');
    await nommer(t);
    t.expect(/Responsable/.test(await t.texte(carte)), 'A. Vidal est nommée responsable');
    const compte = await page.evaluate(() => Session.courante().compte), lignes = await page.evaluate(() => __piliqi.lire('journal_audit').length);
    await recharger(t);
    t.expect(await page.evaluate(() => Session.courante().compte) === compte, 'après le rechargement : le même compte est connecté');
    t.expect(await page.evaluate(() => JSON.stringify(route())) === JSON.stringify(EQUIPE('LYO')), 'après le rechargement : le même écran, l’équipe de Lyon');
    t.expect(await page.evaluate(() => __piliqi.lire('journal_audit').length) === lignes, 'après le rechargement : le journal d’audit a les mêmes lignes (' + lignes + ')');
    t.expect(await responsable(t), 'après le rechargement : A. Vidal est toujours responsable');
    t.expect(await bandeau(t) === null, 'après le rechargement : toujours aucun bandeau');
  });

  await t.step('l’écran choisi juste avant un rechargement revient, avec le compte : l’état d’affichage s’écrit à la fin du geste, jamais pendant la fermeture de la page', async () => {
    const DASH = { v: 'm', g: 'LYO', t: 'dash' };
    for (let essai = 1; essai <= 3; essai += 1) {
      await t.aller('cferrand', EQUIPE('LYO'));
      const compte = await page.evaluate(() => Session.courante().compte), lignes = await page.evaluate(() => __piliqi.lire('journal_audit').length);
      await page.evaluate(d => { const l = [...document.querySelectorAll('#side [data-a="go"][data-r]')].find(b => b.dataset.r === JSON.stringify(d)); l.setAttribute('data-essai-persistance', '1'); }, DASH);
      await page.click('[data-essai-persistance]');
      await recharger(t);
      const apres = await page.evaluate(() => ({ compte: Session.courante().compte, route: JSON.stringify(route()), lignes: __piliqi.lire('journal_audit').length }));
      t.expect(apres.compte === compte && apres.route === JSON.stringify(DASH) && apres.lignes === lignes, 'essai ' + essai + ' : clic sur « Tableau de bord », rechargement aussitôt : le même compte, le tableau de bord de Lyon, aucune ligne de plus au journal (' + JSON.stringify(apres) + ')');
    }
  });

  await t.step('« Réinitialiser » : une confirmation, puis les données fictives et le compte d’arrivée', async () => {
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="reset"]'); }) && await t.existe('#modal [data-a="resetok"]'), '« Réinitialiser » ouvre la confirmation sans appel au serveur');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal [data-a="mclose"]'); }) && !(await t.existe('#modal [data-a="resetok"]')), '« Annuler » ferme la confirmation sans appel, rien n’est effacé');
    t.expect(await responsable(t), 'après « Annuler » : A. Vidal est toujours responsable');
    await t.clic('[data-a="reset"]');
    await t.remettre();
    await t.clic('#modal [data-a="resetok"]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).includes('connexion.demonstration'), '« Réinitialiser » reconnecte le compte d’arrivée par connexion.demonstration');
    t.expect(!(await responsable(t)), 'après « Réinitialiser » : A. Vidal n’est plus responsable (données fictives remises)');
    await recharger(t);
    t.expect(!(await responsable(t)), 'après « Réinitialiser » et un rechargement : toujours remise à zéro (l’effacement est écrit dans IndexedDB)');
  });

  await t.step('une version du schéma qui change remet tout à zéro et le dit dans le bandeau', async () => {
    await nommer(t);
    t.expect(await responsable(t), 'départ : A. Vidal est responsable');
    await page.evaluate(() => new Promise((resolve, reject) => {
      const ouverture = indexedDB.open('piliqi-demonstration');
      ouverture.onerror = () => reject(new Error('IndexedDB ne s’ouvre pas'));
      ouverture.onsuccess = () => {
        const base = ouverture.result, tx = base.transaction('meta', 'readwrite'), magasin = tx.objectStore('meta');
        magasin.get('etat').onsuccess = e => { const etat = e.target.result; etat.version_schema = '0-ancienne'; magasin.put(etat, 'etat'); };
        tx.oncomplete = () => { base.close(); resolve(); };
        tx.onerror = () => reject(new Error('écriture de meta'));
      };
    }));
    await recharger(t);
    const dit = await bandeau(t);
    t.expect(dit !== null && dit.length > 20, 'après une version du schéma différente : le bandeau dit la remise à zéro (' + dit + ')');
    t.expect(!(await responsable(t)), 'après une version du schéma différente : les données sont remises à zéro (A. Vidal n’est plus responsable)');
    await recharger(t);
    t.expect(await bandeau(t) === null, 'au rechargement suivant : plus de bandeau, la base est à la nouvelle version');
  });

  /* Chaque geste d'écriture du module 1 (les gestes réels du serveur ; les transition.* de la maquette ne sont pas dans la base) :
     la base entière, lue table par table, est la même avant et après un rechargement, et le geste a bien changé la base. */
  await t.step('chaque geste d’écriture du module 1 : son effet survit au rechargement, table par table', async () => {
    const tables = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'demo', 'base', 'tables-en-service.json'), 'utf8'));
    const empreinte = () => page.evaluate(ts => JSON.stringify(ts.map(nom => [nom, __piliqi.lire(nom).map(l => JSON.stringify(l)).sort()])), Array.isArray(tables) ? tables : Object.keys(tables));
    const serveurDirect = (geste, donnees, jeton) => page.evaluate(async ([g, d, j]) => { const r = await serveur(g, d, j ? { jeton: j } : {}); return r.ok ? 'ok' : Messages.texte(r.refus.cle_message, r.refus.parametres); }, [geste, donnees, jeton || null]);
    const lyo = await t.uuidDe('LYO'), fdf = await t.uuidDe('FDF');
    const uuidDuNom = nom => page.evaluate(n => { const l = __piliqi.lire('users').filter(u => u.name === n); if (l.length !== 1) throw new Error(l.length + ' comptes nommés ' + n); return l[0].uuid; }, nom);
    const vidal = await uuidDuNom('A. Vidal'), roux = await uuidDuNom('D. Roux'), fontaine = await uuidDuNom('L. Fontaine'), perrin = await uuidDuNom('H. Perrin');
    const MDP = t.MOT_DE_PASSE;
    const aller = { societe: () => t.aller('cferrand', { v: 'soc', t: 'roles' }), etablissement: () => t.aller('cferrand', EQUIPE('LYO')) };
    const morin = await uuidDuNom('A. Morin');
    /* L. Fontaine et H. Perrin sont de la société de S. Haddad : c'est lui qui les gère. */
    const etabDeHaddad = await page.evaluate(u => { const c = __piliqi.lire('users').find(x => x.uuid === u); return __piliqi.lire('etablissements', { societe_id: c.societe_id }).map(e => e.uuid); }, fontaine);
    /* [geste, données, jeton, où le propriétaire se place d'abord (ou la personne qui le fait)] */
    const gestes = [
      ['compte.nommer_responsable', { compte: vidal }, null, 'etablissement'],
      ['compte.redonner_acces', { compte: roux, present: true, mot_de_passe: 'Essai-persistance-1' }, null, 'etablissement'],
      ['compte.suspendre', { compte: roux }, null, 'etablissement'],
      ['compte.reactiver', { compte: roux }, null, 'etablissement'],
      ['compte.retirer', { compte: roux }, null, 'etablissement'],
      ['compte.reintegrer', { compte: roux }, null, 'etablissement'],
      ['compte.creer', { role: 'vendeur', etablissement: lyo, nom: 'N. Persistant' }, '00000000-0000-4000-8000-00000000d001', 'etablissement'],
      ['administrateur.creer', { nom: 'A. Persistant', tous: false, etablissements: [fdf] }, '00000000-0000-4000-8000-00000000d002', 'societe'],
      ['administrateur.portee', { compte: fontaine, tous: false, etablissements: [etabDeHaddad[0]] }, null, 'shaddad'],
      ['autorisations.cocher', { compte: roux, etablissement: lyo, autorisations: ['client.archiver'] }, null, 'etablissement'],
      ['compte.modifier', { compte: perrin, role: 'administrateur', tous: true, etablissements: [] }, null, 'shaddad'],
      ['etablissement.modifier', { etablissement: lyo, nom: 'Les Halles (persistance)' }, null, 'societe'],
      ['etablissement.proprietaire_vend', { etablissement: fdf, coche: true, mot_de_passe: MDP }, null, 'societe'],
      ['etablissement.fermer', { etablissement: fdf, motif: 'temporaire', mot_de_passe: MDP }, null, 'societe'],
      ['etablissement.rouvrir', { etablissement: fdf, mot_de_passe: MDP }, null, 'societe'],
      ['compte.afficher_identifiant', { compte: morin }, null, 'lfontaine'],
    ];
    let acceptes = 0;
    for (const [geste, donnees, jeton, ou] of gestes) {
      if (ou === 'lfontaine' || ou === 'shaddad') await t.aller(ou, { v: 'soc', t: 'roles' }); else await aller[ou]();
      const avant = await empreinte();
      const reponse = await serveurDirect(geste, donnees, jeton);
      if (reponse !== 'ok') { t.erreurs.push(geste + ' : le serveur refuse le geste d’essai (' + reponse + ')'); continue; }
      const apres = await empreinte();
      t.expect(apres !== avant, geste + ' : le geste change la base');
      const compte = await page.evaluate(() => Session.courante().compte);
      await recharger(t);
      t.expect(await page.evaluate(() => Session.courante().compte) === compte, geste + ' : après le rechargement, le même compte est connecté, sans connexion de plus');
      const relue = await empreinte();
      const ecart = relue === apres ? '' : JSON.parse(apres).map(([nom, lignes], i) => { const autres = JSON.parse(relue)[i][1]; const perdues = lignes.filter(l => !autres.includes(l)), gagnees = autres.filter(l => !lignes.includes(l)); return perdues.length || gagnees.length ? nom + ' : avant ' + perdues.join(' ; ').slice(0, 300) + ' / après ' + gagnees.join(' ; ').slice(0, 300) : ''; }).filter(x => x).join(' || ');
      t.expect(relue === apres, geste + ' : après un rechargement, chaque table est exactement celle d’avant' + (ecart ? ' (' + ecart + ')' : ''));
      acceptes += 1;
    }
    t.expect(acceptes === gestes.length, acceptes + ' gestes d’écriture essayés sur ' + gestes.length);
    await t.aller('cferrand', { v: 'soc', t: 'etabs' });
    t.expect(/Les Halles \(persistance\)/.test(await t.texte('#app, #side')), 'à l’écran, après tous les rechargements : le nom changé de l’établissement');
  });

  t.bilan();
  await t.fermer();
  const erreurs = [...t.erreurs];

  // Sans IndexedDB : la maquette marche en mémoire seule et le dit ; rien ne survit au rechargement.
  const m = await ouvrir(fichier, 1280, 'light', p => p.addInitScript(() => { Object.defineProperty(window, 'indexedDB', { get: () => undefined, configurable: true }); }));
  await m.step('sans IndexedDB : mémoire seule, dite dans le bandeau ; les gestes marchent, rien ne survit au rechargement', async () => {
    const dit = await bandeau(m);
    const attendu = await m.page.evaluate(() => Messages.texte('demonstration.memoire_seule', {}));
    m.expect(dit !== null && dit === attendu, 'le bandeau dit « ' + attendu.slice(0, 60) + '… » (' + dit + ')');
    m.expect(!(await responsable(m)), 'départ : A. Vidal n’est pas responsable');
    await nommer(m);
    m.expect(await responsable(m), 'le geste marche en mémoire : A. Vidal est responsable');
    await recharger(m);
    m.expect(!(await responsable(m)), 'après le rechargement : la mémoire est perdue, A. Vidal n’est plus responsable');
    m.expect(await bandeau(m) === attendu, 'après le rechargement : le bandeau le dit encore');
  });
  m.bilan();
  await m.fermer();
  process.exit(erreurs.length || m.erreurs.length ? 1 : 0);
})();
