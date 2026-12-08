/* La construction publique (build.py --publique, plan 1.2) : la page se charge sans erreur, PUBLIQUE vaut vrai, aucun
   encadré « Écran proposé », aucun menu « Proposé · cahier des charges » ; la construction de travail (piliqi-demo.html)
   garde les deux. La page publique n'a jamais de mode test : ni window.__piliqi, ni ?horloge=, ni Horloge.avancer,
   même avec ?test=1 ; la page de travail ouvre les trois avec ?test=1 seulement. Dans les deux, « Qui regarde »
   (Demonstration.comptes) désigne chaque compte et sa société par leur uuid, jamais par un id (isolation-et-lectures.md),
   et ne donne de chaque compte que ce que le sélecteur affiche, jamais son identifiant ni l'état de son mot de passe
   (demonstration.md). Dans les deux, avec ou sans ?test=1, la base est fermée (build.py) : ses noms internes (__base,
   Moteur, FICTIF, Persistance, DECLENCHEURS…) ne sont ni des noms globaux ni des propriétés de la fenêtre, le
   catalogue des gestes est scellé (GESTES.declarer lève ; ni le catalogue ni la définition d'un geste ne se
   remplacent depuis la console, et compte.creer refuse encore à un membre), l'Horloge n'a que maintenant, jourUtc
   et avancer, et le serveur des écrans ne donne du compteur qu'une copie gelée, sans remise à zéro ni compteur global ;
   seul window.__piliqi.compteur.remettre, en mode test de la page de travail, le remet à zéro (troisième contrôle).
   Les écrans ne lisent de GESTES qu'une façade (D2) : la définition d'un geste n'y a que son nom et ses espaces, gelée,
   jamais avant, cible ni action ; Services.insee.etablissements() ne prend aucun argument (D3) : elle rend la liste du
   SIREN de la société de la session à qui crée un établissement, rien à un membre, et rien quand on lui passe un SIREN.
   Usage : node tests/publique.js piliqi-demo-publique.html piliqi-demo.html */
const { chromium } = require('playwright');
(async () => {
  const [, , publique, travail] = process.argv;
  const browser = await chromium.launch();
  let ok = 0, ko = 0;
  const verif = (nom, bien, detail) => { if (bien) ok++; else { ko++; console.log('ÉCHEC', nom, detail || ''); } };
  const erreurs = [];
  async function observer(fichier) {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    page.on('pageerror', e => erreurs.push(fichier + ' pageerror: ' + e.message));
    page.on('console', m => { if (m.type() === 'error') erreurs.push(fichier + ' console: ' + m.text()); });
    await page.goto('file://' + fichier + '?test=1');
    await page.waitForTimeout(400);
    const r = await page.evaluate(async () => {
      const vue = async (per, route) => { await Pont.regarder(per); S.route[per] = route; render(); const m = document.querySelector('#main'); const s = document.querySelector('.side'); return { prop: !!m.querySelector('.fi-prop'), menu: s ? s.textContent.includes('Proposé · cahier des charges') : false, texte: m.textContent.includes('Écran proposé') }; };
      const cab = Object.keys(AUTEURS).find(k => personne(k).sp === 'cab');
      const soc = Object.keys(AUTEURS).find(k => personne(k).sp === 'soc');
      return { publique: PUBLIQUE, cabMenu: await vue(cab, { v: 'home' }), cabPropose: await vue(cab, { v: 'msgs' }), socPropose: await vue(soc, { v: 'rights' }), titre: document.title };
    });
    await page.close();
    return r;
  }
  const HORLOGE_DEMANDEE = '2030-06-01T10:00:00.000Z';
  const ANCRE = '2027-12-03T08:12:00.000Z';
  async function accesDesTests(fichier, adresse) {
    const page = await browser.newPage();
    page.on('pageerror', e => erreurs.push(fichier + ' pageerror: ' + e.message));
    await page.goto('file://' + fichier + adresse);
    await page.waitForTimeout(300);
    const r = await page.evaluate(async () => {
      const etat = await Demonstration.prete();
      let avance = null;
      try { Horloge.avancer(0); avance = true; } catch (e) { avance = false; }
      const interdites = (objet) => Object.keys(objet).filter(cle => cle === 'id' || cle.endsWith('_id'));
      const comptes = Demonstration.comptes();
      const CHAMPS_DE_QUI_REGARDE = ['etablissements', 'nom', 'raison_sociale', 'role_etablissement', 'role_societe', 'societe', 'statut', 'type_societe', 'uuid'];
      const NOMS_FERMES = ['__base', 'Moteur', 'FICTIF', 'Persistance', 'DECLENCHEURS', 'SCHEMA', 'SqlPredicat', 'Empreinte', 'Numeros', 'REFERENTIELS', 'Onglets', 'MESSAGES_FR', 'TABLES_EN_SERVICE', 'NUMEROS_FICTIFS'];
      /* un nom global (const d'un script classique) se lit par une expression évaluée ; une propriété, par la fenêtre */
      const globaux = NOMS_FERMES.filter(nom => { try { return (0, eval)(`typeof ${nom}`) !== 'undefined'; } catch (e) { return true; } });
      const proprietes = NOMS_FERMES.filter(nom => nom in window);
      let scelle = false;
      try { GESTES.declarer('essai.apres_le_chargement', { espace: 'public', action: () => ({}) }); } catch (e) { scelle = e.detail !== undefined && e.detail.motif === 'gestes_scelles'; }
      /* la console ne défait pas le scellement : ni la cible d'un geste, ni la recherche du catalogue ne se remplacent */
      const definitionAvant = GESTES.definition('compte.creer');
      const cibleAvant = definitionAvant.cible;
      try { definitionAvant.cible = () => null; } catch (e) { /* objet gelé */ }
      try { GESTES.definition = () => null; } catch (e) { /* objet gelé */ }
      const inviolable = Object.isFrozen(GESTES) && Object.isFrozen(definitionAvant) && GESTES.definition('compte.creer') === definitionAvant && definitionAvant.cible === cibleAvant;
      /* D2 : la façade des écrans ne donne d'aucun geste que son nom et ses espaces, ni avant (la lecture du répertoire), ni cible, ni action. */
      const creer = GESTES.definition('etablissement.creer');
      const facade = {
        creer: Object.keys(creer).sort().join(','),
        sansAvant: !('avant' in creer) && typeof creer.avant === 'undefined',
        gelee: Object.isFrozen(creer) && GESTES.definition('etablissement.creer') === creer,
        toutes: GESTES.noms().filter(nom => Object.keys(GESTES.definition(nom)).sort().join(',') !== 'espaces,nom'),
      };
      /* D3 : la liste du répertoire se lit sans argument, pour la société de la session, par qui crée un établissement ; un SIREN passé ne rend rien. */
      const societeDeLArrivee = Demonstration.comptes().find(c => c.uuid === Session.courante().compte).raison_sociale;
      const insee = { proprietaire: Services.insee.etablissements().length, avecUnSiren: Services.insee.etablissements('007788995').length + Services.insee.etablissements('001122332').length, gelee: Object.isFrozen(Services.insee.etablissements()), societeDeLArrivee };
      const membre = comptes.find(c => c.role_societe === 'membre' && c.statut === 'actif' && c.type_societe === 'entreprise' && c.etablissements.length > 0);
      const connexion = await serveur('connexion.demonstration', { compte: membre.uuid });
      const ici = Session.courante();
      insee.membre = Services.insee.etablissements().length;
      const creation = await serveur('compte.creer', { role: 'responsable', etablissement: ici.etablissement, nom: 'Nina Essai' }, { jeton: '6f1c2a3b-4d5e-4f60-8a7b-9c0d1e2f3a4b' });
      /* le compteur du serveur : les écrans le lisent en copie gelée et ne le remettent pas ; seul l'accès des tests le remet */
      const vue = serveur.appels();
      try { vue.push({ geste: 'faux', origine: 'geste' }); } catch (e) { /* copie gelée */ }
      try { serveur.remettreLeCompteur = () => null; } catch (e) { /* façade gelée */ }
      const compteur = {
        lecture: Object.isFrozen(vue) && vue.length >= 2 && serveur.appels().length === vue.length && !serveur.appels().some(appel => appel.geste === 'faux'),
        sansRemise: typeof serveur.remettreLeCompteur === 'undefined' && Object.isFrozen(serveur),
        sansGlobal: typeof window.__appelsServeur === 'undefined' && !('__appelsServeur' in window),
        remiseDesTests: null,
      };
      if (typeof window.__piliqi === 'object') {
        window.__piliqi.compteur.remettre();
        compteur.remiseDesTests = serveur.appels().length === 0 && window.__piliqi.compteur.lire().length === 0;
      }
      return {
        compteur,
        inviolable,
        facade,
        insee,
        refusApres: connexion.ok === true && ici.espace === 'etablissement' && creation.ok === false ? creation.refus.cle_message : JSON.stringify([connexion, ici, creation]),
        globaux,
        proprietes,
        scelle,
        nonDeclare: GESTES.definition('essai.apres_le_chargement') === null,
        horloge: Object.keys(Horloge).sort(),
        services: { cles: Object.keys(Services).sort(), insee: Object.keys(Services.insee).sort(), gele: Object.isFrozen(Services) && Object.isFrozen(Services.insee) },
        champsDesComptes: [...new Set(comptes.map(c => Object.keys(c).sort().join(',')))],
        champsAttendus: CHAMPS_DE_QUI_REGARDE.join(','),
        piliqi: typeof window.__piliqi,
        horlogeDesTests: typeof window.__piliqi === 'object' && typeof window.__piliqi.horloge === 'object',
        modeTest: etat.mode_test,
        maintenant: Horloge.maintenant(),
        avance,
        comptes: comptes.length,
        clesInterdites: [...new Set(comptes.flatMap(interdites))],
        sansUuid: comptes.filter(c => !/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/.test(c.uuid) || !/^[0-9a-f-]{36}$/.test(c.societe)).length,
      };
    });
    await page.close();
    return r;
  }
  for (const [nom, fichier] of [['publique', publique], ['de travail', travail]]) {
    const sans = await accesDesTests(fichier, '');
    verif(`la page ${nom} n'ouvre pas window.__piliqi hors du mode test`, sans.piliqi === 'undefined');
    verif(`la page ${nom} n'avance pas l'horloge hors du mode test`, sans.avance === false && sans.modeTest === false);
    verif(`la page ${nom} n'ouvre pas window.__piliqi avec un autre paramètre que test=1`, (await accesDesTests(fichier, '?test=0')).piliqi === 'undefined');
    verif(`« Qui regarde » de la page ${nom} désigne chaque compte et sa société par leur uuid, sans id`, sans.comptes > 0 && sans.clesInterdites.length === 0 && sans.sansUuid === 0, JSON.stringify(sans));
    for (const [adresse, r] of [['', sans], ['?test=1', await accesDesTests(fichier, '?test=1')]]) {
      verif(`« Qui regarde » de la page ${nom}${adresse} ne lit de chaque compte que ce qu'il affiche, ni identifiant ni état du mot de passe`, r.champsDesComptes.length === 1 && r.champsDesComptes[0] === r.champsAttendus, JSON.stringify(r.champsDesComptes));
      verif(`la page ${nom}${adresse} ne rend globaux aucun des noms internes de la base`, r.globaux.length === 0 && r.proprietes.length === 0, JSON.stringify([r.globaux, r.proprietes]));
      verif(`la page ${nom}${adresse} a scellé le catalogue des gestes`, r.scelle === true && r.nonDeclare === true);
      verif(`la page ${nom}${adresse} : la console ne remplace ni la cible d'un geste ni le catalogue, et compte.creer refuse encore à un membre`, r.inviolable === true && r.refusApres === 'refus.autorisation', JSON.stringify([r.inviolable, r.refusApres]));
      verif(`la page ${nom}${adresse} n'ouvre des services simulés que la liste des établissements d'un SIREN au répertoire Sirene, gelée`, JSON.stringify(r.services) === JSON.stringify({ cles: ['insee'], insee: ['etablissements'], gele: true }), JSON.stringify(r.services));
      verif(`la page ${nom}${adresse} : la façade de GESTES ne donne d'aucun geste que son nom et ses espaces, gelée, sans avant (D2)`, r.facade.creer === 'espaces,nom' && r.facade.sansAvant === true && r.facade.gelee === true && r.facade.toutes.length === 0, JSON.stringify(r.facade));
      verif(`la page ${nom}${adresse} : Services.insee.etablissements() rend au propriétaire de MAISON FERRAND la liste de son SIREN, rien avec un SIREN passé, rien à un membre (D3)`, r.insee.societeDeLArrivee === 'MAISON FERRAND' && r.insee.proprietaire >= 2 && r.insee.avecUnSiren === 0 && r.insee.membre === 0 && r.insee.gelee === true, JSON.stringify(r.insee));
      verif(`la page ${nom}${adresse} n'ouvre de l'Horloge que maintenant, jourUtc et avancer`, JSON.stringify(r.horloge) === JSON.stringify(['avancer', 'jourUtc', 'maintenant']), JSON.stringify(r.horloge));
      verif(`la page ${nom}${adresse} : le serveur des écrans lit le compteur en copie gelée, sans le remettre ni l'ouvrir en global`, r.compteur.lecture === true && r.compteur.sansRemise === true && r.compteur.sansGlobal === true, JSON.stringify(r.compteur));
      verif(`la page ${nom}${adresse} : seul l'accès des tests remet le compteur, en mode test de la page de travail`, r.compteur.remiseDesTests === (nom === 'de travail' && adresse === '?test=1' ? true : null), JSON.stringify(r.compteur));
    }
  }
  const publiqueEnTest = await accesDesTests(publique, `?test=1&horloge=${HORLOGE_DEMANDEE}`);
  verif('la page publique n\'ouvre pas window.__piliqi, même avec ?test=1', publiqueEnTest.piliqi === 'undefined', JSON.stringify(publiqueEnTest));
  verif('la page publique n\'a pas de mode test, même avec ?test=1', publiqueEnTest.modeTest === false);
  verif('la page publique ignore ?horloge=, même avec ?test=1', publiqueEnTest.maintenant === ANCRE, publiqueEnTest.maintenant);
  verif('la page publique n\'avance pas l\'horloge, même avec ?test=1', publiqueEnTest.avance === false);
  const travailEnTest = await accesDesTests(travail, `?test=1&horloge=${HORLOGE_DEMANDEE}`);
  verif('la page de travail ouvre window.__piliqi (et son horloge) en mode test', travailEnTest.horlogeDesTests === true && travailEnTest.modeTest === true, JSON.stringify(travailEnTest));
  verif('la page de travail remet le compteur par window.__piliqi.compteur.remettre en mode test', travailEnTest.compteur.remiseDesTests === true, JSON.stringify(travailEnTest.compteur));
  verif('la page de travail suit ?horloge= en mode test', travailEnTest.maintenant === HORLOGE_DEMANDEE, travailEnTest.maintenant);
  verif('la page de travail avance l\'horloge en mode test', travailEnTest.avance === true);
  const p = await observer(publique);
  verif('la page publique a PUBLIQUE = vrai', p.publique === true);
  verif('le menu du cabinet n\'a pas « Proposé · cahier des charges »', !p.cabMenu.menu);
  verif('aucun encadré « Écran proposé » dans l\'espace cabinet', !p.cabPropose.prop && !p.cabPropose.texte);
  verif('aucun encadré « Écran proposé » dans l\'espace de la société', !p.socPropose.prop && !p.socPropose.texte);
  const w = await observer(travail);
  verif('la page de travail a PUBLIQUE = faux', w.publique === false);
  verif('le menu du cabinet a « Proposé · cahier des charges »', w.cabMenu.menu);
  verif('la page de travail montre l\'encadré « Écran proposé »', w.cabPropose.prop || w.socPropose.prop || w.cabPropose.texte || w.socPropose.texte, JSON.stringify(w));
  verif('aucune erreur', erreurs.length === 0, erreurs.join(' | '));
  console.log(`publique : ${ok} OK, ${ko} échecs`);
  console.log(erreurs.length ? erreurs.join('\n') : 'aucune erreur');
  await browser.close();
  process.exit(ko || erreurs.length ? 1 : 0);
})();
