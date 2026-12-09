// Les établissements de la société (module 1), cliqués comme une personne : liste, création en quatre étapes, fiche,
// activités, retrait d'une activité, fermeture et réouverture, refus C2, C4 et C5 ; un établissement en diffusion
// partielle se crée par son NIC saisi, avec sa voie, son complément et son code postal tapés, et ces trois champs se
// modifient sur sa fiche par qui la garde « etablissement.modifier.adresse » le permet, et par personne d'autre ; les
// gestes qui ne changent que l'affichage ne laissent aucun appel au serveur. Usage : node tests/etablissements.js piliqi-demo.html
const { ouvrir, MOT_DE_PASSE } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t, LISTE = { v: 'soc', t: 'etabs' };

  await t.step('liste : cinq cartes lues à la base, chiffres de LP-01, uuid et jamais d’id', async () => {
    await t.aller('cferrand', LISTE);
    t.expect(await t.compter('.carte-etab') === 5, 'liste : cinq établissements');
    const txt = await t.texte();
    t.expect(/Ouverts\s*4\s*sur 5 établissements/.test(txt) && /Fermés\s*1/.test(txt) && /Territoires\s*5\s*dont 3 sans TVA/.test(txt), 'liste : les quatre chiffres du haut');
    t.expect(/2 membres de l’équipe/.test(txt) && /0 membre de l’équipe/.test(txt), 'liste : « N membres de l’équipe »');
    t.expect(await page.evaluate(() => [...document.querySelectorAll('.carte-etab')].every(c => /^[0-9a-f-]{36}$/.test(c.dataset.uuid) && !/\bid=|data-id=/.test(c.outerHTML))), 'liste : chaque carte se désigne par son uuid');
    t.expect(await page.evaluate(() => document.querySelector('.carte-etab').dataset.statut === 'ouvert' && document.querySelector('.carte-etab .code-etab').textContent === 'LYO'), 'liste : l’établissement principal d’abord');
  });

  await t.step('liste : la carte de Gustavia, fermée, dit « Fermé le JJ/MM/AAAA », la fin de sa dernière période au calendrier de Saint-Barthélemy ; en clair et en sombre, à 1 280 et à 390 px', async () => {
    for (const [largeur, schema] of [[1280, 'light'], [1280, 'dark'], [390, 'light'], [390, 'dark']]) {
      const u = largeur === 1280 && schema === 'light' ? t : await ouvrir(process.argv[2], largeur, schema);
      await u.aller('cferrand', LISTE);
      const vu = await u.page.evaluate(() => {
        /* L'attente se calcule ici, à part de la page : la dernière fin des périodes de GUS dans les tables de la base, son jour à Gustavia. */
        const gus = __piliqi.lire('etablissements').find(e => e.code === 'GUS');
        const fin = __piliqi.lire('periodes_activite').filter(p => p.etablissement_id === gus.id && p.fin !== null).map(p => p.fin).sort().pop();
        const parties = Object.fromEntries(new Intl.DateTimeFormat('fr-FR', { timeZone: 'America/St_Barthelemy', day: '2-digit', month: '2-digit', year: 'numeric' }).formatToParts(new Date(fin)).map(p => [p.type, p.value]));
        const carte = document.querySelector(`.carte-etab[data-uuid="${gus.uuid}"]`), ligne = carte ? carte.querySelector('[data-ferme-le]') : null;
        const boite = ligne ? ligne.getBoundingClientRect() : null, boiteCarte = carte ? carte.getBoundingClientRect() : null;
        let fond = carte ? getComputedStyle(carte).backgroundColor : '';
        for (let el = carte; el && /rgba\(0, 0, 0, 0\)|transparent/.test(fond); el = el.parentElement) fond = getComputedStyle(el).backgroundColor;
        return {
          attendu: `Fermé le ${parties.day}/${parties.month}/${parties.year}`, fin, statut: gus.statut,
          texte: ligne ? ligne.textContent.trim() : null, icone: !!(ligne && ligne.querySelector('svg')),
          marque: carte ? [...carte.querySelectorAll('.pastille')].map(p => p.textContent.trim()) : [],
          visible: !!boite && boite.width > 0 && boite.height > 0 && getComputedStyle(ligne).visibility !== 'hidden',
          dansLaCarte: !!boite && boite.left >= boiteCarte.left - 0.5 && boite.right <= boiteCarte.right + 0.5,
          couleur: ligne ? getComputedStyle(ligne).color : '', fond,
          deborde: document.documentElement.scrollWidth > document.documentElement.clientWidth,
          ouvertesSansLigne: [...document.querySelectorAll('.carte-etab[data-statut="ouvert"]')].every(c => !c.querySelector('[data-ferme-le]')),
        };
      });
      const lieu = largeur + ' px, ' + (schema === 'light' ? 'clair' : 'sombre');
      t.expect(vu.statut === 'ferme' && vu.fin !== undefined && vu.attendu === 'Fermé le 24/10/2027', lieu + ' : GUS est fermé, sa dernière période finit le 24/10/2027 à Gustavia (' + vu.fin + ')');
      t.expect(vu.texte === vu.attendu && vu.icone, lieu + ' : la carte de Gustavia dit « ' + vu.attendu + ' », avec son icône (' + vu.texte + ')');
      t.expect(vu.marque.includes('Fermé temporairement'), lieu + ' : la marque suit le motif, « Fermé temporairement » (' + vu.marque.join(', ') + ')');
      t.expect(vu.visible && vu.dansLaCarte && !vu.deborde && vu.couleur !== vu.fond, lieu + ' : la ligne se lit, dans sa carte, sans débordement (' + JSON.stringify({ couleur: vu.couleur, fond: vu.fond, deborde: vu.deborde }) + ')');
      t.expect(vu.ouvertesSansLigne, lieu + ' : aucune carte d’un établissement ouvert ne dit « Fermé »');
      if (u !== t) {
        t.erreurs.push(...u.erreurs.map(e => lieu + ' : ' + e));
        await u.fermer();
      }
    }
    /* Un établissement fermé dont LP-01 ne donne pas le jour (fermé sans période d'activité) : la carte dit « Fermé » seul. */
    const sansJour = await page.evaluate(() => {
      const e = etablissementsDeLaPorteeM1().find(x => x.code === 'GUS');
      const lu = document.createElement('template');
      lu.innerHTML = carteEtablissement(Object.assign({}, e, { ferme_le: null }));
      const ligne = lu.content.querySelector('[data-ferme-le]');
      return { lp: e.ferme_le, texte: ligne ? ligne.textContent.trim() : null };
    });
    t.expect(sansJour.lp === '2027-10-24' && sansJour.texte === 'Fermé', 'sans jour de fermeture : « Fermé » seul (' + sansJour.texte + ' ; LP-01 donne ' + sansJour.lp + ')');
  });

  await t.step('liste : filtres, recherche, menu « ⋯ » et bulle « i » sans appel au serveur', async () => {
    await t.aller('cferrand', LISTE);
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-f="statut"][data-v="ferme"]'); }), 'filtre « Fermés » : zéro appel au serveur');
    t.expect(await t.visibles('.carte-etab') === 1, 'filtre « Fermés » : une carte');
    t.expect(await t.sansAppel(async () => { await t.clic('.filtre[data-f="statut"][data-v=""]'); }), 'filtre « Tout » : zéro appel au serveur');
    t.expect(await t.sansAppel(async () => { await page.fill('.champ-recherche input', 'Gustavia'); await page.waitForTimeout(100); }), 'recherche : zéro appel au serveur');
    t.expect(await t.visibles('.carte-etab') === 1, 'recherche « Gustavia » : une carte');
    await page.fill('.champ-recherche input', '');
    t.expect(await t.sansAppel(async () => { await t.clic('.carte-etab .menu-gestes__bouton'); }), 'menu « ⋯ » : zéro appel au serveur');
  });

  await t.step('création : étapes sans appel, puis geste unique, avertissement de Guyane', async () => {
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]');
    t.expect(await t.compter('.tuile-sirene:not(.tuile-sirene--saisie)') === 2 && await t.compter('.tuile-sirene--saisie') === 1, 'création : deux établissements du répertoire Sirene disponibles, et la tuile « Saisir un NIC »');
    t.expect(JSON.stringify(await page.evaluate(() => [...document.querySelectorAll('.tuile-sirene input[name="sirene"]')].map(i => i.value))) === JSON.stringify(['00038', '00053', 'saisie']), 'création : les tuiles sont les établissements actifs et diffusés du répertoire qui ne sont pas encore dans la société, ni pris, ni fermé, ni en diffusion partielle');
    t.expect(await t.sansAppel(async () => { await t.clic('label.tuile-sirene:has(input[value="00053"])'); }), 'choisir dans le répertoire : zéro appel');
    t.expect(/Guyane/.test(await t.texte()) && /octroi de mer/.test(await t.texte()), 'création : territoire Guyane et avertissement de l’octroi de mer');
    t.expect(/Cayenne/.test(await t.texte('.carte-territoire')) && /97302/.test(await t.texte('.carte-territoire')) && /47\.29Z · NAF rév\. 2/.test(await t.texte('.carte-territoire')), 'création : la commune, son code et le code d’activité avec sa nomenclature, lus au répertoire Sirene');
    t.expect(await page.inputValue('#champ-code') === 'CAY', 'création : code proposé CAY');
    t.expect(await t.sansAppel(async () => { await t.clic('.bulle-i__bouton'); }), 'bulle « i » : zéro appel au serveur');
    t.expect(await t.sansAppel(async () => { for (const v of [2, 3, 4]) await t.clic(`[data-a="m1etape"][data-vers="${v}"]`); }), 'les trois étapes suivantes : zéro appel');
    t.expect(/Récapitulatif/.test(await t.texte()) && /007 788 995 00053/.test(await t.texte()), 'récapitulatif : le SIRET');
    await t.remettre();
    await t.clic('[data-a="m1creer"]');
    const appels = await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste));
    t.expect(appels.length === 1 && appels[0] === 'etablissement.creer', 'création : un seul appel, etablissement.creer (' + appels + ')');
    t.expect(/Établissement Cayenne/.test(await t.texte()) && /Guyane/.test(await t.texte()) && /Lecture seule|Répertoire Sirene/.test(await t.texte()), 'fiche de l’établissement créé');
    t.expect(await t.lire('etablissements', { code: 'CAY' }) === 1, 'création : la ligne est dans la base');
    t.expect(/47\.29Z/.test(await t.texte()) && /Vérifié le/.test(await t.texte()), 'fiche : code d’activité et date de vérification lus au répertoire');
  });

  await t.step('création : refus d’un code déjà pris, dans l’alerte de l’étape', async () => {
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]');
    await t.clic('label.tuile-sirene:has(input[value="00038"])');
    await page.fill('#champ-code', 'LYO');
    for (const v of [2, 3, 4]) await t.clic(`[data-a="m1etape"][data-vers="${v}"]`);
    await t.clic('[data-a="m1creer"]');
    t.expect(/Un établissement de la société a déjà ce code/.test(await t.texte('#alerte-assistant')), 'code pris : l’alerte du catalogue');
    t.expect(await t.lire('etablissements', { code: 'LYO' }) === 1, 'code pris : rien n’est écrit');
  });

  await t.step('création : « Saisir un NIC », champs sans appel, NIC lu au répertoire Sirene par le serveur, puis établissement en diffusion partielle', async () => {
    /* Le répertoire simulé de MAISON FERRAND (numeros-fictifs.json) : 00087 y est fermé, 00095 y est en diffusion partielle
       (Villeurbanne, 69266, 47.11G de la NAF 2025, sans voie, ni complément, ni code postal) ; un NIC valide hors du
       répertoire y est inconnu. La liste des établissements du répertoire se lit par Services.insee.etablissements(),
       sans argument, comme l'écran : la façade lit la société de la session. */
    const NIC_FERME = '00087', NIC_PARTIEL = '00095';
    const nics = await page.evaluate(([ferme]) => {
      const siren = String(Lire.parUuid('societes', qui().societe).siren);
      const luhn = siret => [...siret].reverse().reduce((somme, c, i) => { let n = +c; if (i % 2 === 1) { n *= 2; if (n > 9) n -= 9; } return somme + n; }, 0) % 10 === 0;
      const pris = new Set(Lire.ici('etablissements').map(e => e.siret)), auRepertoire = new Set([...Services.insee.etablissements().map(x => x.siret), siren + ferme]);
      const inconnus = [], invalides = [];
      for (let n = 1; n < 99999 && (!inconnus.length || !invalides.length); n++) { const nic = String(n).padStart(5, '0'); if (pris.has(siren + nic) || auRepertoire.has(siren + nic)) continue; (luhn(siren + nic) ? inconnus : invalides).push(nic); }
      return { inconnu: inconnus[0], invalide: invalides[0], lyo: Lire.ici('etablissements').find(e => e.code === 'LYO').siret.slice(9) };
    }, [NIC_FERME]);
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]');
    t.expect(await t.sansAppel(async () => { await t.clic('label.tuile-sirene--saisie'); }), 'Saisir un NIC : zéro appel');
    t.expect(await t.existe('#champ-nic') && await t.existe('#champ-adr') && await t.existe('#champ-cpl') && await t.existe('#champ-cp') && await t.existe('#champ-code'), 'Saisir un NIC : NIC, voie, complément et code postal de l’adresse, nom et code à saisir');
    t.expect(!(await t.existe('#champ-ville')) && !(await t.existe('#champ-commune')), 'Saisir un NIC : ni ville ni commune à saisir, le serveur les lit au répertoire');
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1etape"][data-vers="2"]'); }), 'Continuer sans NIC : zéro appel');
    t.expect(/Saisissez le NIC à cinq chiffres/.test(await t.texte('#alerte-assistant')), 'Continuer sans NIC : alerte claire');
    const remplir = async (nic, code, complement = '', codePostal = '') => {
      await page.fill('#champ-nic', nic); await page.fill('#champ-adr', '8 rue des Capucins');
      await page.fill('#champ-cpl', complement); await page.fill('#champ-cp', codePostal);
      await page.fill('#champ-nom', 'Cave des Capucins'); await page.fill('#champ-code', code);
    };
    const jusqueAuRecapitulatif = async () => { for (const v of [2, 3, 4]) await t.clic(`[data-a="m1etape"][data-vers="${v}"]`); };
    await remplir('00038', 'CAP');
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1etape"][data-vers="2"]'); }), 'NIC d’un établissement de la liste : zéro appel');
    t.expect(/choisissez-le dans la liste/.test(await t.texte('#alerte-assistant')) && await t.existe('#champ-nic'), 'NIC d’un établissement de la liste : l’alerte renvoie à sa tuile, l’étape reste la première');
    await remplir(nics.invalide, 'CAP');
    await page.fill('#champ-adr', '');
    await t.clic('[data-a="m1etape"][data-vers="2"]');
    t.expect(/^NIC inconnu du répertoire Sirene/.test(await t.texte('.rappel-choix__ligne')), 'étape Activités : sans voie tapée, la ligne dit que le NIC est inconnu du répertoire, sans virgule seule');
    t.expect(await t.compter('.rappel-choix__marques .pastille--contour') === 0 && !/Proposées d’après le code d’activité/.test(await t.texte()), 'étape Activités : sans code d’activité du répertoire, ni pastille vide ni phrase sans suite');
    t.expect(/Inconnu du répertoire Sirene/.test(await t.texte('.rappel-choix')) && !/Métropole/.test(await t.texte('.rappel-choix')), 'étape Activités : le territoire d’un NIC inconnu du répertoire est dit inconnu, jamais la métropole par défaut');
    await t.clic('[data-a="m1etape"][data-vers="1"]');
    t.expect(await page.inputValue('#champ-nic') === nics.invalide && await page.inputValue('#champ-adr') === '', 'retour à l’étape 1 : les saisies sont gardées');
    await page.fill('#champ-adr', '8 rue des Capucins');
    t.expect(await t.sansAppel(jusqueAuRecapitulatif), 'Saisir un NIC : les trois étapes suivantes sans appel');
    const recapitulatif = await t.texte();
    t.expect(/Cave des Capucins/.test(recapitulatif) && /8 rue des Capucins, NIC inconnu du répertoire Sirene/.test(recapitulatif) && /Inconnu du répertoire Sirene/.test(recapitulatif) && !/Métropole|France métropolitaine/i.test(recapitulatif), 'récapitulatif : le nom, la voie tapée, et le territoire dit inconnu du répertoire, sans métropole par défaut');
    await t.remettre();
    await t.clic('[data-a="m1creer"]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.creer', 'NIC invalide : un appel etablissement.creer');
    t.expect(/Ce SIRET n’est pas valide\./.test(await t.texte('#alerte-assistant')), 'NIC invalide : l’alerte du catalogue');
    t.expect(await t.lire('etablissements', { code: 'CAP' }) === 0, 'NIC invalide : rien n’est écrit');
    const creerParLeNic = async (nic, complement = '', codePostal = '') => {
      await t.aller('cferrand', LISTE);
      await t.clic('[data-a="m1nouveau"]'); await t.clic('label.tuile-sirene--saisie');
      await remplir(nic, 'CAP', complement, codePostal); await jusqueAuRecapitulatif();
      await t.remettre();
      await t.clic('[data-a="m1creer"]');
      return (await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join();
    };
    t.expect(await creerParLeNic(nics.lyo) === 'etablissement.creer' && /déjà ce SIRET/.test(await t.texte('#alerte-assistant')), 'NIC déjà pris : l’alerte du catalogue');
    t.expect(await creerParLeNic(nics.inconnu) === 'etablissement.creer' && /inconnu au répertoire Sirene/.test(await t.texte('#alerte-assistant')), 'NIC inconnu au répertoire Sirene : un appel, l’alerte du catalogue');
    t.expect(await t.lire('etablissements', { code: 'CAP' }) === 0, 'NIC inconnu au répertoire Sirene : rien n’est écrit');
    t.expect(await creerParLeNic(NIC_FERME) === 'etablissement.creer' && /fermé au répertoire Sirene/.test(await t.texte('#alerte-assistant')), 'NIC fermé au répertoire Sirene : un appel, l’alerte du catalogue');
    t.expect(await t.lire('etablissements', { code: 'CAP' }) === 0, 'NIC fermé au répertoire Sirene : rien n’est écrit');
    t.expect(await creerParLeNic(NIC_FERME, 'Bâtiment B', '69004') === 'etablissement.creer' && /fermé au répertoire Sirene/.test(await t.texte('#alerte-assistant')), 'NIC fermé au répertoire Sirene, adresse tapée : le même refus, l’adresse n’y change rien');
    t.expect(await creerParLeNic(NIC_PARTIEL, 'Bâtiment B', '97200') === 'etablissement.creer' && /pas dans le même territoire que la commune/.test(await t.texte('#alerte-assistant')), 'NIC en diffusion partielle, code postal de la Martinique pour une commune de la métropole : l’alerte du catalogue');
    t.expect(await t.lire('etablissements', { code: 'CAP' }) === 0, 'code postal hors du territoire de la commune : rien n’est écrit');
    t.expect(await creerParLeNic(NIC_PARTIEL, 'Bâtiment B', '20000') === 'etablissement.creer' && /pas dans le même territoire que la commune/.test(await t.texte('#alerte-assistant')), 'NIC en diffusion partielle, code postal de la Corse pour une commune de la métropole : l’alerte du catalogue');
    t.expect(await t.lire('etablissements', { code: 'CAP' }) === 0, 'code postal de la Corse : rien n’est écrit');
    const OBLIGATOIRES = /La voie et le code postal de cet établissement sont obligatoires : en diffusion partielle, le répertoire Sirene ne les donne pas\./;
    const sansLaVoie = async () => {
      await t.aller('cferrand', LISTE);
      await t.clic('[data-a="m1nouveau"]'); await t.clic('label.tuile-sirene--saisie');
      await remplir(NIC_PARTIEL, 'CAP', 'Bâtiment B', '69100'); await page.fill('#champ-adr', ''); await jusqueAuRecapitulatif();
      await t.remettre();
      await t.clic('[data-a="m1creer"]');
      return (await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join();
    };
    t.expect(await sansLaVoie() === 'etablissement.creer' && OBLIGATOIRES.test(await t.texte('#alerte-assistant')), 'NIC en diffusion partielle sans voie : un appel, l’alerte du catalogue dit la voie et le code postal obligatoires');
    t.expect(await t.lire('etablissements', { code: 'CAP' }) === 0, 'NIC en diffusion partielle sans voie : rien n’est écrit');
    t.expect(await creerParLeNic(NIC_PARTIEL, 'Bâtiment B', '') === 'etablissement.creer' && OBLIGATOIRES.test(await t.texte('#alerte-assistant')), 'NIC en diffusion partielle sans code postal : un appel, l’alerte du catalogue dit la voie et le code postal obligatoires');
    t.expect(await t.lire('etablissements', { code: 'CAP' }) === 0, 'NIC en diffusion partielle sans code postal : rien n’est écrit');
    t.expect(await creerParLeNic(NIC_PARTIEL, 'Bâtiment B', '69100') === 'etablissement.creer', 'NIC en diffusion partielle : un seul appel, etablissement.creer');
    t.expect(await t.lire('etablissements', {
      code: 'CAP', adresse: '8 rue des Capucins', complement_adresse: 'Bâtiment B', code_postal: '69100', code_commune: '69266', ville: 'Villeurbanne',
      diffusion_partielle: true, territoire: 'metropole', code_activite: '47.11G', nomenclature_activite: 'naf_2025',
    }) === 1, 'NIC en diffusion partielle : la voie, le complément et le code postal tapés ; la commune, la ville, le territoire et le code d’activité du répertoire');
    t.expect(await page.evaluate(() => { const e = __piliqi.lire('etablissements', { code: 'CAP' })[0]; return e.etablissement_verifie_le === Horloge.maintenant(); }), 'NIC en diffusion partielle : vérifié au répertoire à l’instant de la création');
    t.expect(/Cave des Capucins/.test(await t.texte()) && /47\.11G/.test(await t.texte()) && /NAF 2025/.test(await t.texte()), 'NIC en diffusion partielle : la fiche de l’établissement créé, son code d’activité et sa nomenclature');
  });

  await t.step('« Saisir un NIC » : l’adresse d’un NIC tapé vient de la liste du répertoire lue à l’ouverture, sans aucune requête ; un NIC inconnu est dit à l’écran, et le serveur le refuse', async () => {
    const NIC_PARTIEL = '00095';
    const inconnu = await page.evaluate(() => {
      const siren = String(Lire.parUuid('societes', qui().societe).siren), luhn = siret => [...siret].reverse().reduce((somme, c, i) => { let n = +c; if (i % 2 === 1) { n *= 2; if (n > 9) n -= 9; } return somme + n; }, 0) % 10 === 0;
      const connus = new Set(Services.insee.etablissements().map(x => x.siret.slice(9))), pris = new Set(Lire.ici('etablissements').map(e => e.siret.slice(9)));
      for (let n = 1; n < 99999; n++) { const nic = String(n).padStart(5, '0'); if (!connus.has(nic) && !pris.has(nic) && luhn(siren + nic) && nic !== '00087') return nic; }
      return null;
    });
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]'); await t.clic('label.tuile-sirene--saisie');
    const requetes = [];
    const compter = r => requetes.push(r.url());
    page.on('request', compter);
    await t.remettre();
    await page.fill('#champ-nic', NIC_PARTIEL);
    t.expect(/Trouvé au répertoire Sirene : Villeurbanne \(69266\), en diffusion partielle\./.test(await t.texte('#etat-nic')), 'NIC en diffusion partielle tapé : l’écran dit sa commune, lue dans la liste (' + await t.texte('#etat-nic') + ')');
    await page.fill('#champ-adr', '8 rue des Capucins'); await page.fill('#champ-cp', '69100'); await page.fill('#champ-nom', 'Cave des Capucins'); await page.fill('#champ-code', 'CAP');
    await t.clic('[data-a="m1etape"][data-vers="2"]');
    t.expect(/^8 rue des Capucins, 69100 Villeurbanne/.test(await t.texte('.rappel-choix__ligne')) && /Métropole/.test(await t.texte('.rappel-choix')), 'étape Activités : l’adresse tapée et la commune de la liste, le territoire de sa commune (' + await t.texte('.rappel-choix__ligne') + ')');
    await t.clic('[data-a="m1etape"][data-vers="1"]');
    await page.fill('#champ-nic', inconnu);
    t.expect(/n’est pas parmi les établissements actifs du répertoire Sirene de votre SIREN : la création sera refusée/.test(await t.texte('#etat-nic')), 'NIC inconnu tapé : l’écran le dit (' + await t.texte('#etat-nic') + ')');
    await page.fill('#champ-nic', '12');
    t.expect(await t.texte('#etat-nic') === '', 'moins de cinq chiffres : rien à dire');
    page.off('request', compter);
    t.expect(requetes.filter(u => !u.startsWith('data:') && !u.startsWith('blob:')).length === 0 && (await page.evaluate(() => __piliqi.compteur.lire().length)) === 0, 'saisie, adresse et étapes : aucune requête réseau, aucun appel au serveur (' + requetes.join(' | ').slice(0, 120) + ')');
    await page.fill('#champ-nic', inconnu); await page.fill('#champ-code', 'ZQ1');
    await page.fill('#champ-adr', ''); await page.fill('#champ-cp', '');
    for (const v of [2, 3, 4]) await t.clic(`[data-a="m1etape"][data-vers="${v}"]`);
    await t.remettre(); await t.clic('[data-a="m1creer"]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.creer' && /inconnu au répertoire Sirene/.test(await t.texte('#alerte-assistant')) && await t.lire('etablissements', { code: 'ZQ1' }) === 0, 'le NIC inconnu : le serveur le refuse, rien n’est écrit');
  });

  await t.step('fiche en diffusion partielle : la voie, le complément et le code postal se modifient, la commune jamais', async () => {
    const cap = await t.uuidDe('CAP'), lyo = await t.uuidDe('LYO');
    const FICHE = { v: 'soc', t: 'etabs', x: cap };
    await t.aller('cferrand', FICHE);
    const garde = () => page.evaluate(u => Autorisations.gestesSurLEtablissement(u).includes('etablissement.modifier.adresse'), cap);
    t.expect(await garde() && await t.existe('#f-m1adresse'), 'propriétaire : la garde permet l’adresse tapée, et le formulaire est sur la fiche');
    t.expect(JSON.stringify(await page.evaluate(() => [...document.querySelectorAll('#f-m1adresse input:not([type=hidden])')].map(i => i.name))) === JSON.stringify(['adresse', 'complement_adresse', 'code_postal']), 'le formulaire : la voie, le complément et le code postal, ni commune ni ville');
    t.expect(await page.inputValue('#champ-voie') === '8 rue des Capucins' && await page.inputValue('#champ-complement') === 'Bâtiment B' && await page.inputValue('#champ-code-postal') === '69100', 'le formulaire : les valeurs tapées à la création');
    t.expect(/Villeurbanne/.test(await t.texte('section[aria-labelledby="titre-sirene"] .liste-donnees')) && /69266/.test(await t.texte('section[aria-labelledby="titre-sirene"] .liste-donnees')), 'la commune et son code, lus au répertoire, en lecture');
    t.expect(await t.sansAppel(async () => { await page.fill('#champ-voie', '10 rue des Capucins'); await page.fill('#champ-complement', ''); await page.fill('#champ-code-postal', '69120'); }), 'taper dans les trois champs : zéro appel');
    await t.remettre();
    await t.clic('#f-m1adresse button[type=submit]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.modifier', 'enregistrer l’adresse : un appel etablissement.modifier');
    t.expect(await t.lire('etablissements', { code: 'CAP', adresse: '10 rue des Capucins', complement_adresse: null, code_postal: '69120', code_commune: '69266', ville: 'Villeurbanne', territoire: 'metropole' }) === 1, 'enregistrer l’adresse : la voie, le complément effacé et le code postal changés, la commune, la ville et le territoire inchangés');
    await t.aller('cferrand', FICHE);
    await page.fill('#champ-code-postal', '97200');
    await t.remettre();
    await t.clic('#f-m1adresse button[type=submit]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.modifier' && /pas dans le même territoire que la commune/.test(await t.texte('#alerte-adresse')), 'code postal de la Martinique pour une commune de la métropole : un appel, l’alerte du catalogue dans la carte');
    t.expect(await t.lire('etablissements', { code: 'CAP', code_postal: '69120' }) === 1, 'code postal refusé : rien n’est écrit');
    const cle = await page.evaluate(async u => { const r = await serveur('etablissement.modifier', { etablissement: u, code_postal: '97200' }); return r.ok ? 'ok' : r.refus.cle_message; }, cap);
    t.expect(cle === 'refus.etablissements.commune_et_code_postal' && await page.evaluate(k => document.getElementById('alerte-adresse').innerText.replace(/\s+/g, ' ').trim().includes(Messages.texte(k, {})), cle), 'code postal de la Martinique : la clé exacte du refus du serveur est refus.etablissements.commune_et_code_postal, et l’alerte de la carte dit son texte (' + cle + ')');
    const OBLIGATOIRES = /La voie et le code postal de cet établissement sont obligatoires : en diffusion partielle, le répertoire Sirene ne les donne pas\./;
    await page.fill('#champ-code-postal', '');
    await t.remettre();
    await t.clic('#f-m1adresse button[type=submit]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.modifier' && OBLIGATOIRES.test(await t.texte('#alerte-adresse')) && await t.lire('etablissements', { code: 'CAP', code_postal: '69120' }) === 1, 'code postal effacé : un appel, l’alerte du catalogue dit la voie et le code postal obligatoires, rien n’est écrit');
    await t.aller('cferrand', FICHE);
    await page.fill('#champ-voie', '');
    await t.remettre();
    await t.clic('#f-m1adresse button[type=submit]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.modifier' && OBLIGATOIRES.test(await t.texte('#alerte-adresse')) && await t.lire('etablissements', { code: 'CAP', adresse: '10 rue des Capucins' }) === 1, 'voie effacée : un appel, l’alerte du catalogue dit la voie et le code postal obligatoires, rien n’est écrit');
    t.expect(!/facultatif/.test(await t.texte('label[for="champ-voie"]')) && /facultatif/.test(await t.texte('label[for="champ-complement"]')), 'la voie n’est plus dite facultative ; le complément l’est');
    const commune = await page.evaluate(async u => { const r = await serveur('etablissement.modifier', { etablissement: u, ville: 'Lyon', code_commune: '69381' }); return r.ok ? 'ok' : r.refus.cle_message; }, cap);
    t.expect(commune === 'refus.etablissements.commune_du_repertoire' && await t.lire('etablissements', { code: 'CAP', ville: 'Villeurbanne', code_commune: '69266' }) === 1, 'la commune et la ville envoyées sans l’écran : refusées, la commune ne change qu’avec le SIRET (' + commune + ')');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    t.expect(!(await t.existe('#f-m1adresse')) && !(await page.evaluate(u => Autorisations.gestesSurLEtablissement(u).includes('etablissement.modifier.adresse'), lyo)) && /Lecture seule/.test(await t.texte('section[aria-labelledby="titre-sirene"]')), 'un établissement diffusé : ni garde ni formulaire, l’adresse du répertoire en lecture seule');
  });

  await t.step('fiche en diffusion partielle : personne d’autre que qui la garde permet ne modifie l’adresse', async () => {
    const cap = await t.uuidDe('CAP');
    const FICHE = { v: 'soc', t: 'etabs', x: cap };
    /* Un administrateur qui a l'accès à tous les établissements, sans aucune case : il lit la fiche, sans formulaire. */
    await t.aller('cferrand', { v: 'soc', t: 'roles' });
    const essai = await page.evaluate(async () => { const r = await serveur('administrateur.creer', { nom: 'N. Essai', tous: true, autorisations: [], autorisations_societe: [] }, { jeton: '00000000-0000-4000-8000-00000000c301' }); return r.ok ? Lire.ici('users').find(u => u.name === 'N. Essai').uuid : 'refus ' + r.refus.cle_message; });
    t.expect(/^[0-9a-f-]{36}$/.test(essai), 'C. Ferrand crée N. Essai, administrateur de tous les établissements sans case (' + essai + ')');
    const lu = await page.evaluate(async ([u, cap]) => { const r = await serveur('connexion.demonstration', { compte: u }); if (!r.ok) return null; S.route[qui().cle] = { v: 'soc', t: 'etabs', x: cap }; S.tourOpen = false; closeModal(); render(); return { garde: Autorisations.gestesSurLEtablissement(cap).includes('etablissement.modifier.adresse'), voit: Lire.ici('etablissements').some(e => e.uuid === cap) }; }, [essai, cap]);
    await t.attendre();
    t.expect(lu !== null && lu.voit && !lu.garde, 'N. Essai lit l’établissement, la garde ne lui permet pas l’adresse (' + JSON.stringify(lu) + ')');
    t.expect(!(await t.existe('#f-m1adresse')) && /Lecture seule/.test(await t.texte('section[aria-labelledby="titre-sirene"]')) && /10 rue des Capucins/.test(await t.texte('section[aria-labelledby="titre-sirene"]')), 'N. Essai : l’adresse tapée en lecture seule, sans formulaire');
    const refus = await page.evaluate(async u => { const r = await serveur('etablissement.modifier', { etablissement: u, adresse: '1 rue forgée' }); return r.ok ? 'ok' : r.refus.cle_message; }, cap);
    t.expect(refus !== 'ok' && await t.lire('etablissements', { code: 'CAP', adresse: '10 rue des Capucins' }) === 1, 'N. Essai : le serveur refuse aussi, rien n’est écrit (' + refus + ')');
    /* Un compte d'établissement et L. Ferrand (une sélection sans Villeurbanne) n'ouvrent pas la fiche. */
    for (const cle of ['lferrand', 'mjoseph']) {
      await t.aller(cle, FICHE);
      t.expect(!(await t.existe('#f-m1adresse')) && !/Capucins|Villeurbanne/.test(await t.texte('#app')), cle + ' : ni la fiche ni son adresse');
    }
    /* Fermé, l'établissement ne se modifie plus : la garde et le formulaire s'en vont, pour le propriétaire aussi. */
    await t.aller('cferrand', FICHE);
    await t.clic('.menu-gestes__bouton'); await t.clic('[data-a="m1fermer"]');
    await t.clic('#modal label:has(input[value=temporaire])');
    await t.remplir('#modal [name=mdp]', MOT_DE_PASSE); await t.clic('#modal button[type=submit]');
    t.expect(await t.lire('etablissements', { code: 'CAP', statut: 'actif' }) === 0, 'C. Ferrand ferme l’établissement en diffusion partielle');
    t.expect(!(await t.existe('#f-m1adresse')) && !(await page.evaluate(u => Autorisations.gestesSurLEtablissement(u).includes('etablissement.modifier.adresse'), cap)), 'fermé : ni garde ni formulaire, pour le propriétaire aussi');
  });

  await t.step('création : le territoire montré avant la création se lit comme le serveur le relira, jamais la métropole par défaut', async () => {
    await t.aller('cferrand', LISTE);
    const lus = await page.evaluate(() => [
      { commune: '98735', cp: '98714' }, { commune: '', cp: '98000' }, { commune: '', cp: '98800' }, { commune: '98611', cp: '98600' }, { commune: '', cp: '00100' }, { commune: '', cp: '' },
      { commune: '2C001', cp: '' }, { commune: '97801', cp: '97150' }, { commune: '', cp: '97150' }, { commune: '2a004', cp: '20000' }, { commune: '', cp: '20200' },
      { commune: '69381', cp: '69001' }, { commune: '97302', cp: '97300' }, { commune: '97502', cp: '97500' }, { saisie: true }, { saisie: true, connu: true, commune: '69266' },
    ].map(e => [e.saisie ? null : territoireDeLEntreeM1(e), libelleDuTerritoireM1(e)]));
    const HORS = 'Hors des territoires de PILIQI';
    t.expect(JSON.stringify(lus) === JSON.stringify([
      [null, HORS], [null, HORS], [null, HORS], [null, HORS], [null, HORS], [null, HORS],
      [null, HORS], ['saint_martin', 'Saint-Martin'], ['saint_martin', 'Saint-Martin'], ['corse', 'Corse'], ['corse', 'Corse'],
      ['metropole', 'Métropole'], ['guyane', 'Guyane'], ['saint_pierre_et_miquelon', 'Saint-Pierre-et-Miquelon'], [null, 'Inconnu du répertoire Sirene'], [null, 'Métropole'],
    ]), 'territoire montré : Polynésie, Monaco, Nouvelle-Calédonie, Wallis-et-Futuna, codes illisibles hors de PILIQI ; Saint-Martin, Corse, métropole, Guyane et Saint-Pierre-et-Miquelon lus en entier ; un NIC tapé absent de la liste du répertoire dit inconnu, un NIC tapé de la liste a le territoire de sa commune (' + JSON.stringify(lus) + ')');
  });

  await t.step('création : « Continuer » sans choix dit pourquoi, sans appel', async () => {
    await t.aller('cferrand', LISTE);
    await t.clic('[data-a="m1nouveau"]');
    t.expect(await t.sansAppel(async () => { await t.clic('[data-a="m1etape"][data-vers="2"]'); }), 'Continuer sans choix : zéro appel');
    t.expect(/Choisissez l’établissement/.test(await t.texte('#alerte-assistant')), 'Continuer sans choix : alerte claire');
  });

  await t.step('fiche : activités, compteur sans appel, enregistrement par le serveur', async () => {
    const lyo = await t.uuidDe('LYO');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    t.expect(await t.sansAppel(async () => { await t.clic('label.tuile-activite:has(input[value="location"])'); }), 'cocher une activité : zéro appel');
    t.expect(/2 cochées/.test(await t.texte()), 'cocher une activité : le compteur passe à 2');
    await t.remettre();
    await t.clic('#f-m1activites button[type=submit]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.activites', 'enregistrer : un appel etablissement.activites');
    t.expect(await t.lire('etablissements', { code: 'LYO', location: true }) === 1, 'enregistrer : « Location » cochée dans la base');
    t.expect(/activités de l’établissement sont enregistrées/i.test(await t.toast()), 'enregistrer : confirmation du catalogue');
  });

  await t.step('retrait d’une activité : fenêtre des autorisations retirées, annuler sans appel, confirmer par le serveur', async () => {
    const lyo = await t.uuidDe('LYO');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    await t.clic('label.tuile-activite:has(input[value="revente_articles"])');
    await t.remettre();
    await t.clic('#f-m1activites button[type=submit]');
    t.expect(await t.existe('#modal .fenetre--retrait') && /Autorisations qui seront retirées/.test(await t.texte('#modal')), 'retrait : la fenêtre liste les comptes et leurs autorisations');
    t.expect(await t.texte('#modal [data-a="m1activitesok"]') === 'Décocher et retirer ces autorisations', 'retrait : le bouton de confirmation dit exactement « Décocher et retirer ces autorisations »');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire())).length === 0, 'retrait : la fenêtre s’ouvre sans appel au serveur');
    t.expect(await t.sansAppel(async () => { await t.clic('#modal [data-a="m1fermerfenetre"]'); }), 'retrait : Annuler, zéro appel');
    t.expect(await t.lire('etablissements', { code: 'LYO', revente_articles: true }) === 1, 'retrait annulé : la base est inchangée');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    await t.clic('label.tuile-activite:has(input[value="revente_articles"])');
    await t.clic('#f-m1activites button[type=submit]');
    await t.remettre();
    await t.clic('#modal [data-a="m1activitesok"]');
    t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.activites', 'retrait confirmé : un appel etablissement.activites');
    t.expect(await t.lire('etablissements', { code: 'LYO', revente_articles: false }) === 1, 'retrait confirmé : « Revente d’articles » décochée');
    const cases = await page.evaluate(() => { const lyo = __piliqi.lire('etablissements', { code: 'LYO' })[0].id, a = __piliqi.lire('affectations').filter(x => x.etablissement_id === lyo); const articles = __piliqi.lire('referentiel_autorisations_etablissement', { famille: 'articles' }).map(l => l.cle); return __piliqi.lire('autorisations_affectations').filter(c => a.some(x => x.id === c.affectation_id) && articles.includes(c.autorisation)).length; });
    t.expect(cases === 0, 'retrait confirmé : les autorisations de la famille « articles » sont retirées avec l’activité');
  });

  await t.step('C4 : « Objets d’occasion » sans « Revente d’articles » est refusé, dans l’alerte de l’activité', async () => {
    const lyo = await t.uuidDe('LYO');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: lyo });
    await t.clic('label.tuile-activite:has(input[value="objets_occasion"])');
    await t.clic('#f-m1activites button[type=submit]');
    t.expect(/« Objets d’occasion » demande aussi « Revente d’articles »/.test(await t.texte('#alerte-activites')), 'C4 : le refus du catalogue');
    t.expect(await t.lire('etablissements', { code: 'LYO', objets_occasion: true }) === 0, 'C4 : rien n’est écrit');
  });

  await t.step('fermer et rouvrir : mot de passe redemandé, refus C2, puis réussite', async () => {
    const gus = await t.uuidDe('GUS'), fdf = await t.uuidDe('FDF');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: fdf });
    t.expect(await t.sansAppel(async () => { await t.clic('.menu-gestes__bouton'); await t.clic('[data-a="m1fermer"]'); }), 'fermer : la fenêtre s’ouvre sans appel');
    await t.clic('#modal label:has(input[value=temporaire])');
    await t.remplir('#modal [name=mdp]', 'mauvais'); await t.clic('#modal button[type=submit]');
    t.expect(/mot de passe est incorrect/.test(await t.texte('#alerte-fenetre')), 'C2 : mot de passe faux, alerte claire dans la fenêtre');
    t.expect(await t.lire('etablissements', { code: 'FDF', statut: 'actif' }) === 1, 'C2 : l’établissement reste ouvert');
    await t.remplir('#modal [name=mdp]', MOT_DE_PASSE); await t.clic('#modal button[type=submit]');
    t.expect(await t.lire('etablissements', { code: 'FDF', statut: 'actif' }) === 0 && /Fermé temporairement/.test(await t.texte()), 'fermer : fermé temporairement');
    await t.clic('.menu-gestes__bouton'); await t.clic('[data-a="m1rouvrir"]');
    await t.remplir('#modal [name=mdp]', MOT_DE_PASSE); await t.clic('#modal button[type=submit]');
    t.expect(await t.lire('etablissements', { code: 'FDF', statut: 'actif' }) === 1 && /Ouvert/.test(await t.texte()), 'rouvrir : rouvert');
    t.expect(await page.evaluate(() => __piliqi.lire('etablissements', { code: 'FDF' })[0].etablissement_verifie_le === Horloge.maintenant()), 'rouvrir : l’établissement relu au répertoire Sirene, vérifié à l’instant de la réouverture');
    await t.aller('cferrand', { v: 'soc', t: 'etabs', x: gus });
    t.expect(/Fermé temporairement/.test(await t.texte()), 'un établissement fermé au départ le dit');
  });

  await t.step('répertoire Sirene muet : la création et la réouverture refusées, le message du catalogue dans l’alerte, rien d’écrit ; la panne finie, la réouverture passe', async () => {
    const MUET = /Le répertoire Sirene ne répond pas pour le moment\. Rien n’a été modifié ; réessayez dans quelques minutes\./;
    const gus = await t.uuidDe('GUS');
    const etablissements = await page.evaluate(() => __piliqi.lire('etablissements').length);
    await page.evaluate(() => __piliqi.repertoire.panne(true));
    try {
      await t.aller('cferrand', LISTE);
      await t.clic('[data-a="m1nouveau"]');
      t.expect(await t.compter('.tuile-sirene:not(.tuile-sirene--saisie)') === 0 && await t.compter('.tuile-sirene--saisie') === 1, 'répertoire muet : aucune tuile du répertoire, seulement « Saisir un NIC »');
      await t.clic('label.tuile-sirene--saisie');
      await page.fill('#champ-nic', '00038'); await page.fill('#champ-nom', 'Cave de la Saône'); await page.fill('#champ-code', 'SAO');
      for (const v of [2, 3, 4]) await t.clic(`[data-a="m1etape"][data-vers="${v}"]`);
      await t.remettre();
      await t.clic('[data-a="m1creer"]');
      t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.creer', 'répertoire muet : la création fait un seul appel, etablissement.creer');
      t.expect(MUET.test(await t.texte('#alerte-assistant')), 'répertoire muet : la création dit la panne, par le message du catalogue, dans l’alerte de l’assistant');
      t.expect(await t.lire('etablissements', { code: 'SAO' }) === 0 && await page.evaluate(() => __piliqi.lire('etablissements').length) === etablissements, 'répertoire muet : rien n’est créé');
      await t.aller('cferrand', { v: 'soc', t: 'etabs', x: gus });
      await t.clic('.menu-gestes__bouton'); await t.clic('[data-a="m1rouvrir"]');
      await t.remplir('#modal [name=mdp]', MOT_DE_PASSE);
      await t.remettre();
      await t.clic('#modal button[type=submit]');
      t.expect((await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste))).join() === 'etablissement.rouvrir', 'répertoire muet : la réouverture fait un seul appel, etablissement.rouvrir');
      t.expect(MUET.test(await t.texte('#alerte-fenetre')), 'répertoire muet : la réouverture dit la panne, par le message du catalogue, dans l’alerte de la fenêtre');
      t.expect(await t.lire('etablissements', { code: 'GUS', statut: 'ferme' }) === 1, 'répertoire muet : Gustavia reste fermé');
    } finally {
      await page.evaluate(() => __piliqi.repertoire.panne(false));
    }
    await t.remplir('#modal [name=mdp]', MOT_DE_PASSE);
    await t.clic('#modal button[type=submit]');
    t.expect(await t.lire('etablissements', { code: 'GUS', statut: 'actif' }) === 1, 'la panne finie, la même fenêtre rouvre Gustavia');
  });

  await t.step('C5 : un administrateur n’a ni création ni cases d’activités', async () => {
    await t.aller('lferrand', LISTE);
    t.expect(!(await t.existe('[data-a="m1nouveau"]')), 'C5 : pas de « Créer un établissement »');
    t.expect(await t.compter('.carte-etab') >= 1, 'C5 : ses établissements de portée sont lus');
    const code = await page.evaluate(() => Lire.ici('etablissements')[0].uuid);
    await t.aller('lferrand', { v: 'soc', t: 'etabs', x: code });
    t.expect(await page.evaluate(() => [...document.querySelectorAll('#f-m1activites input[name=activites]')].every(i => i.disabled)), 'C5 : les cases d’activités sont verrouillées');
    const r = await page.evaluate(async uuid => { const x = await serveur('etablissement.activites', { etablissement: uuid, activites: { revente_articles: true } }); return x.ok ? 'ok' : x.refus.cle_message; }, code);
    t.expect(r !== 'ok', 'C5 : le serveur refuse aussi (' + r + ')');
  });

  await t.step('isolation : un compte d’établissement ne voit ni la liste ni les autres établissements', async () => {
    await t.aller('mjoseph', LISTE);
    t.expect(await t.compter('.carte-etab') === 0 && !(await t.existe('[data-a="m1nouveau"]')), 'M. Joseph : pas la liste de la société');
    t.expect(!/Gustavia|Marigot|Fort-de-France/.test(await t.texte('#app')), 'M. Joseph : aucun autre établissement dans la page');
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
